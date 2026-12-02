"""What this machine can compute with, and what to do about it.

One place that answers the questions the pipeline keeps asking: how many
cores are really usable, whether a GPU is present *and reachable by the
library that would have to use it*, and what thread counts to hand to
TensorFlow, PyTorch and the subprocess tools.

Four decisions shape this module.

**It adds no dependency.** psutil would answer the CPU questions in one line
and is not installed here; the requirements file is already long and a
hardware probe is a poor reason to extend it. Topology comes from the
standard library plus one platform-specific call.

**It never raises.** Every probe is wrapped: no `nvidia-smi` on PATH, a
refused WMI call, a kernel without the sysfs node, a GPU driver that reports
nonsense. Each failure leaves that one field unknown and the rest of the
profile intact, because not knowing the core count must never stop a run.

**It does not import TensorFlow or PyTorch.** Importing either costs seconds
and tens of megabytes, which is unacceptable in `check_setup.py` or in a
process that only needs the core count. The library-specific functions import
lazily, so they are only ever called from a module that has already paid for
the import.

**It does not assume more threads are faster.** On the machine this was
written for -- an Intel i7-1255U, 2 performance cores plus 8 efficiency cores,
reported as 10 physical and 12 logical -- that assumption is false, measured
rather than guessed:

* Ollama generating with `qwen2.5-coder:3b`: 7.16 tok/s at its own default,
  7.26 at 6 threads (+1.4%, inside the noise), and **5.71 at 12 threads, 20%
  worse than the default**. Ollama's own detection is already right, so this
  module recommends nothing for it and says why.
* Issuing generation requests concurrently, with the work held fixed at four
  requests of 192 tokens: 48.3 s sequential, 48.6 s at concurrency 2, 48.8 s
  at concurrency 4. One request already saturates the memory bandwidth, so
  concurrency buys nothing and the requests simply queue.
* The BiLSTM detector over 40 real samples, TensorFlow's own default against
  2 threads, interleaved A/B/A/B with 4 repeats: medians of 39.52 s and
  39.47 s, a difference of 0.1%. **No gain.**

That last figure is a correction. A first sweep of seven thread counts, run
once each in ascending order, appeared to show the default at 47.8 s against
41.0 s at 2 threads -- a 14.3% win, and wrong. Interleaving the two toolsets put
the default at 39.5 s, so between the two sessions the machine itself got
about 17% faster on *both* toolsets and the sweep's first data point had simply
been measured under heavier load. Single-shot benchmarks in a fixed order
cannot separate a setting from the state of the machine when it was measured.

So nothing here overrides a library that has already chosen for itself. Both
TensorFlow and Ollama keep their own defaults unless config asks otherwise,
for the same reason in each case: it was measured, and there was nothing to
win. What this module is for is the part that does matter -- reporting the
topology, and telling a GPU that is present apart from one the installed
library can actually address.

Figures and method are in docs/decisions.md.
"""

from __future__ import annotations

import ctypes
import os
import platform
import re
import shutil
import subprocess
from dataclasses import asdict, dataclass, field
from functools import lru_cache

import config

# Probes that shell out get a short leash: a hung driver query must not hold
# up a run, and every one of them has a usable fallback.
PROBE_TIMEOUT = 8


@dataclass(frozen=True)
class Cpu:
    """The processor's topology, as far as it could be determined."""

    logical: int
    physical: int
    performance: int
    brand: str = ""
    hybrid: bool = False
    smt: bool = False
    source: str = "unknown"


@dataclass(frozen=True)
class Gpu:
    """One graphics device, and whether anything here can compute on it."""

    vendor: str                  # nvidia | amd | intel | apple | unknown
    name: str
    memory_mb: int | None = None
    discrete: bool = True
    source: str = ""             # the probe that found it


@dataclass(frozen=True)
class Machine:
    """Everything detected about this machine's compute."""

    cpu: Cpu
    gpus: tuple[Gpu, ...] = field(default_factory=tuple)
    system: str = ""
    machine_type: str = ""

    @property
    def accelerators(self) -> tuple[Gpu, ...]:
        """The GPUs worth offloading to.

        Integrated graphics are excluded: an Iris Xe sharing system memory
        with the CPU is not a reason to move a model off it, and treating one
        as an accelerator would make every recommendation below wrong.
        """
        return tuple(gpu for gpu in self.gpus if gpu.discrete)


# --- CPU topology -----------------------------------------------------------

def _windows_cpu() -> tuple[int, int, bool, bool] | None:
    """Physical cores, performance cores, hybrid and SMT flags, via Win32.

    `GetLogicalProcessorInformationEx` is used rather than a WMI query
    because it costs no subprocess and, unlike WMI, reports each core's
    efficiency class -- which is the number that matters on a hybrid chip.

    The variable-length records are walked by the `Size` field at offset 4,
    so the union that follows never has to be decoded. Only two of its bytes
    are read, both at fixed offsets inside PROCESSOR_RELATIONSHIP: `Flags` at
    8, whose low bit means this core has SMT, and `EfficiencyClass` at 9,
    which is higher for performance cores.
    """
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    except (AttributeError, OSError):
        return None

    relation_processor_core = 0
    length = ctypes.c_ulong(0)

    # First call fails with ERROR_INSUFFICIENT_BUFFER (122) and fills in the
    # size it needs; anything else means the call is unusable here.
    kernel32.GetLogicalProcessorInformationEx(
        relation_processor_core, None, ctypes.byref(length)
    )
    if length.value == 0:
        return None

    buffer = (ctypes.c_byte * length.value)()
    if not kernel32.GetLogicalProcessorInformationEx(
        relation_processor_core, buffer, ctypes.byref(length)
    ):
        return None

    raw = bytes(buffer)
    offset = 0
    efficiency_classes: list[int] = []
    smt_cores = 0

    while offset + 8 <= len(raw):
        size = int.from_bytes(raw[offset + 4:offset + 8], "little")
        if size <= 0 or offset + size > len(raw):
            break
        flags = raw[offset + 8]
        efficiency_classes.append(raw[offset + 9])
        if flags & 0x1:
            smt_cores += 1
        offset += size

    if not efficiency_classes:
        return None

    physical = len(efficiency_classes)
    top = max(efficiency_classes)
    performance = sum(1 for value in efficiency_classes if value == top)
    hybrid = len(set(efficiency_classes)) > 1
    return physical, performance, hybrid, smt_cores > 0


def _linux_cpu() -> tuple[int, int, bool, bool] | None:
    """Physical and performance cores from procfs and sysfs."""
    try:
        with open("/proc/cpuinfo", encoding="utf-8", errors="replace") as handle:
            text = handle.read()
    except OSError:
        return None

    # (physical id, core id) identifies a core; without those fields the file
    # is from a kernel or architecture that does not report topology.
    cores: set[tuple[str, str]] = set()
    package = core = None
    threads = 0
    for line in text.splitlines():
        if ":" not in line:
            if package is not None and core is not None:
                cores.add((package, core))
            package = core = None
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if key == "physical id":
            package = value
        elif key == "core id":
            core = value
        elif key == "processor":
            threads += 1
    if package is not None and core is not None:
        cores.add((package, core))

    physical = len(cores) or threads or (os.cpu_count() or 1)

    # Hybrid ARM and Intel both expose a per-CPU capacity; where they do not,
    # the maximum frequency separates the classes well enough to count them.
    capacities: list[int] = []
    for index in range(os.cpu_count() or 1):
        for node in (
            f"/sys/devices/system/cpu/cpu{index}/cpu_capacity",
            f"/sys/devices/system/cpu/cpu{index}/cpufreq/cpuinfo_max_freq",
        ):
            try:
                with open(node, encoding="utf-8") as handle:
                    capacities.append(int(handle.read().strip()))
                break
            except (OSError, ValueError):
                continue

    hybrid = len(set(capacities)) > 1
    if hybrid:
        top = max(capacities)
        fast_threads = sum(1 for value in capacities if value == top)
        # Threads, scaled to cores by the same ratio the package reports.
        ratio = physical / max(1, len(capacities))
        performance = max(1, round(fast_threads * ratio))
    else:
        performance = physical

    smt = (os.cpu_count() or physical) > physical
    return physical, performance, hybrid, smt


def _macos_cpu() -> tuple[int, int, bool, bool] | None:
    """Physical and performance cores from sysctl."""
    def sysctl(name: str) -> int | None:
        try:
            output = subprocess.run(
                ["sysctl", "-n", name],
                capture_output=True, text=True, timeout=PROBE_TIMEOUT,
                check=False,
            ).stdout.strip()
            return int(output) if output else None
        except (OSError, ValueError, subprocess.SubprocessError):
            return None

    physical = sysctl("hw.physicalcpu")
    if not physical:
        return None
    # On Apple silicon perflevel0 is the performance cluster. Intel Macs have
    # no perflevel nodes at all, where every core is a performance core.
    performance = sysctl("hw.perflevel0.physicalcpu") or physical
    levels = sysctl("hw.nperflevels") or 1
    logical = sysctl("hw.logicalcpu") or physical
    return physical, performance, levels > 1, logical > physical


def _brand() -> str:
    """A readable processor name, where the platform offers one."""
    if platform.system() == "Linux":
        try:
            with open("/proc/cpuinfo", encoding="utf-8",
                      errors="replace") as handle:
                for line in handle:
                    if line.startswith(("model name", "Model")):
                        return line.partition(":")[2].strip()
        except OSError:
            pass
    elif platform.system() == "Darwin":
        try:
            return subprocess.run(
                ["sysctl", "-n", "machdep.cpu.brand_string"],
                capture_output=True, text=True, timeout=PROBE_TIMEOUT,
                check=False,
            ).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            pass
    elif platform.system() == "Windows":
        # Set by the loader on every Windows session; no subprocess needed.
        name = os.environ.get("PROCESSOR_IDENTIFIER", "")
        if name:
            return name
    return platform.processor() or platform.machine()


def _cpu() -> Cpu:
    logical = os.cpu_count() or 1

    probe = {
        "Windows": _windows_cpu,
        "Linux": _linux_cpu,
        "Darwin": _macos_cpu,
    }.get(platform.system())

    detected = None
    if probe is not None:
        try:
            detected = probe()
        except Exception:  # noqa: BLE001
            # Any failure in a hardware probe is a missing fact, never an
            # error: the fallback below is always usable.
            detected = None

    if detected is not None:
        physical, performance, hybrid, smt = detected
        source = platform.system().lower()
    else:
        # Nothing to go on but the logical count. Assuming SMT and halving is
        # right far more often than it is wrong on anything that runs this.
        physical = max(1, logical // 2) if logical > 1 else 1
        performance = physical
        hybrid = False
        smt = logical > physical
        source = "assumed"

    return Cpu(
        logical=logical,
        physical=max(1, min(physical, logical)),
        performance=max(1, min(performance, logical)),
        brand=_brand(),
        hybrid=hybrid,
        smt=smt,
        source=source,
    )


# --- GPUs -------------------------------------------------------------------

def _run(command: list[str]) -> str:
    """Run a probe and return its output, or "" if it is unusable."""
    if shutil.which(command[0]) is None:
        return ""
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=PROBE_TIMEOUT,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout if result.returncode == 0 else ""


def _nvidia_gpus() -> list[Gpu]:
    output = _run([
        "nvidia-smi", "--query-gpu=name,memory.total",
        "--format=csv,noheader,nounits",
    ])
    gpus = []
    for line in output.splitlines():
        if not line.strip():
            continue
        name, _, memory = line.partition(",")
        try:
            memory_mb = int(float(memory.strip()))
        except ValueError:
            memory_mb = None
        gpus.append(Gpu("nvidia", name.strip(), memory_mb, True, "nvidia-smi"))
    return gpus


def _amd_gpus() -> list[Gpu]:
    """AMD devices, via whichever ROCm tool is installed."""
    output = _run(["rocm-smi", "--showproductname", "--csv"])
    gpus = []
    for line in output.splitlines():
        # The CSV carries a header and one row per card; the product name
        # column is the only field needed here.
        if not line.strip() or line.lower().startswith(("device", "card")):
            continue
        parts = [part.strip() for part in line.split(",")]
        name = next((part for part in parts[1:] if part and part != "N/A"), "")
        if name:
            gpus.append(Gpu("amd", name, None, True, "rocm-smi"))

    if not gpus:
        # rocminfo is present in more ROCm installs than rocm-smi is.
        info = _run(["rocminfo"])
        for match in re.finditer(r"Marketing Name:\s*(.+)", info):
            name = match.group(1).strip()
            if name and "cpu" not in name.lower():
                gpus.append(Gpu("amd", name, None, True, "rocminfo"))
    return gpus


_INTEGRATED_HINTS = (
    "iris", "uhd graphics", "hd graphics", "vega 3", "vega 6", "vega 7",
    "vega 8", "vega 10", "vega 11", "radeon graphics", "microsoft basic",
    "apple m", "mali", "adreno",
)


def _vendor_of(name: str) -> str:
    lowered = name.lower()
    if "nvidia" in lowered or "geforce" in lowered or "quadro" in lowered \
            or "tesla" in lowered or "rtx" in lowered:
        return "nvidia"
    if "amd" in lowered or "radeon" in lowered or "firepro" in lowered:
        return "amd"
    if "intel" in lowered or "arc " in lowered:
        return "intel"
    if "apple" in lowered:
        return "apple"
    return "unknown"


def _display_gpus() -> list[Gpu]:
    """Every display adapter the OS knows about.

    Presence only: this is the fallback for a card whose vendor tooling is not
    installed, and for integrated graphics, which no vendor tool reports.
    """
    system = platform.system()
    gpus: list[Gpu] = []

    if system == "Windows":
        output = _run([
            "powershell", "-NoProfile", "-NonInteractive", "-Command",
            ("Get-CimInstance Win32_VideoController | "
             "ForEach-Object { $_.Name }"),
        ])
        for line in output.splitlines():
            name = line.strip()
            if not name:
                continue
            lowered = name.lower()
            gpus.append(Gpu(
                vendor=_vendor_of(name),
                name=name,
                memory_mb=None,
                # Win32_VideoController's AdapterRAM is a 32-bit field that
                # wraps above 4 GB, so it is not read at all; the name is the
                # more reliable signal for whether a card is integrated.
                discrete=not any(hint in lowered
                                 for hint in _INTEGRATED_HINTS),
                source="win32_videocontroller",
            ))

    elif system == "Darwin":
        if platform.machine() == "arm64":
            # Unified memory: a real accelerator, but not one to reason about
            # as a separate device with its own VRAM.
            gpus.append(Gpu("apple", "Apple silicon GPU", None, False,
                            "platform"))

    elif system == "Linux":
        output = _run(["lspci"])
        for line in output.splitlines():
            if not re.search(r"VGA compatible controller|3D controller",
                             line):
                continue
            name = line.partition(":")[2].partition(":")[2].strip() or line
            lowered = name.lower()
            gpus.append(Gpu(
                vendor=_vendor_of(name),
                name=name,
                memory_mb=None,
                discrete=not any(hint in lowered
                                 for hint in _INTEGRATED_HINTS),
                source="lspci",
            ))

    return gpus


def _gpus() -> tuple[Gpu, ...]:
    """Vendor tooling first, because only it reports memory reliably."""
    found: list[Gpu] = []
    # A vendor tool that is absent, broken or hung is the normal case here,
    # not an error: the display probe below still runs, and the profile is
    # simply missing this card's memory figure.
    try:
        found.extend(_nvidia_gpus())
        found.extend(_amd_gpus())
    except Exception:  # noqa: BLE001, S110
        pass

    try:
        display = _display_gpus()
    except Exception:  # noqa: BLE001
        display = []

    # A card already reported by its own tooling is not added twice. Matching
    # on vendor rather than name: `nvidia-smi` says "NVIDIA GeForce RTX 4070"
    # where the display list says "NVIDIA GeForce RTX 4070 Laptop GPU".
    known_vendors = {gpu.vendor for gpu in found}
    for gpu in display:
        if gpu.vendor in known_vendors and gpu.vendor != "unknown":
            continue
        found.append(gpu)

    return tuple(found)


@lru_cache(maxsize=1)
def machine() -> Machine:
    """This machine's compute profile, detected once per process."""
    return Machine(
        cpu=_cpu(),
        gpus=_gpus(),
        system=platform.system(),
        machine_type=platform.machine(),
    )


# --- Recommendations --------------------------------------------------------

def _configured(name: str) -> int:
    """An explicit override from config, or 0 for "decide for me"."""
    try:
        return max(0, int(getattr(config, name, 0) or 0))
    except (TypeError, ValueError):
        return 0


def recommended_tensorflow_threads() -> int:
    """The thread count a small-op workload would want, for reporting.

    The performance core count rather than the logical one: the detector toolset
    scores small context windows, so it is bound by op-launch overhead rather
    than by arithmetic. Clamped to at least 2 so a single-fast-core machine
    still overlaps the embedding lookup with the forward pass.

    Reported, not applied. Measured against TensorFlow's own default on the
    machine this was written for, the difference was 0.1% -- see the module
    docstring -- so `tensorflow_threads()` returns 0 and nothing is set.
    """
    return max(2, machine().cpu.performance)


def tensorflow_threads() -> int:
    """Threads to set on TensorFlow, or 0 to leave it alone.

    0 by default, and deliberately: an interleaved A/B found no difference
    between TensorFlow's own choice and the recommendation above, and a knob
    that changes a number without changing a runtime is worse than no knob.
    `config.TF_INTRA_OP_THREADS` sets it for anyone who measures otherwise on
    their own hardware -- a many-core server, where TensorFlow would spawn one
    thread per logical processor for ops that do not benefit, is the case
    worth measuring.
    """
    return _configured("TF_INTRA_OP_THREADS")


def torch_threads() -> int:
    """Threads for PyTorch's intra-op pool.

    Physical cores rather than performance cores, which is the opposite of
    the TensorFlow recommendation above and deliberate: the transformer
    detector pushes one matrix of several hundred statement vectors through
    MPNet, which is large-op work that does scale across cores. Torch already
    defaults to the physical count on most builds; this makes it explicit so
    that a build defaulting to the logical count does not quietly run on
    efficiency cores.
    """
    override = _configured("TORCH_NUM_THREADS")
    if override:
        return override
    return machine().cpu.physical


def subprocess_jobs() -> int:
    """Worker count for an external tool that takes a job flag."""
    override = _configured("SUBPROCESS_JOBS")
    if override:
        return override
    return machine().cpu.physical


def ollama_options() -> dict:
    """Generation options derived from the hardware. Usually empty.

    Ollama does its own detection and, on the machine this was measured on,
    does it correctly: its default reached 7.16 tok/s against 7.26 for the
    best explicit thread count, a 1.4% difference that is inside the run-to-
    run noise, while the naive choice of all 12 logical threads reached 5.71
    -- 20% worse. Sending a thread count we have not measured on *this*
    machine would be more likely to hurt than help, so nothing is sent unless
    config asks for it.

    `num_gpu` is the same story: Ollama offloads as many layers as the card
    has memory for, and a number from here could only be a worse guess.
    """
    options: dict = {}

    threads = _configured("OLLAMA_NUM_THREAD")
    if threads:
        options["num_thread"] = threads

    layers = getattr(config, "OLLAMA_NUM_GPU", -1)
    try:
        layers = int(layers)
    except (TypeError, ValueError):
        layers = -1
    if layers >= 0:
        options["num_gpu"] = layers

    return options


def force_cpu() -> bool:
    """True when config says to ignore any accelerator."""
    return bool(getattr(config, "FORCE_CPU", False))


# --- Applying it to a library -----------------------------------------------

def configure_tensorflow() -> dict:
    """Set TensorFlow's thread pools. Returns what was done, for the log.

    Must run before the first op is built; TensorFlow refuses the change
    afterwards, which this reports rather than treating as an error.
    """
    report: dict = {"library": "tensorflow", "applied": False}
    try:
        import tensorflow as tf
    except ImportError:
        report["detail"] = "not installed"
        return report

    threads = tensorflow_threads()
    if not threads:
        # The measured outcome, not an oversight: see tensorflow_threads().
        report["detail"] = (
            f"left at TensorFlow's own default "
            f"(recommendation would be {recommended_tensorflow_threads()}; "
            f"measured difference 0.1%)"
        )
        threads = 0
    else:
        try:
            tf.config.threading.set_intra_op_parallelism_threads(threads)
            tf.config.threading.set_inter_op_parallelism_threads(threads)
            report.update(applied=True, threads=threads)
        except (RuntimeError, ValueError) as exc:
            # Already initialised: TensorFlow fixes its pools at the first op.
            report["detail"] = f"left at default: {exc}"

    try:
        report["gpus"] = [
            device.name for device in tf.config.list_physical_devices("GPU")
        ]
    except Exception:  # noqa: BLE001
        report["gpus"] = []

    if report["gpus"] and force_cpu():
        try:
            tf.config.set_visible_devices([], "GPU")
            report["forced_cpu"] = True
        except (RuntimeError, ValueError):
            pass

    return report


def configure_torch() -> dict:
    """Pick a device for PyTorch and set its thread count.

    Reports the device *and why*, because "cpu" has two very different
    causes -- no accelerator in the machine, or an accelerator the installed
    build cannot address. A CPU-only wheel on a CUDA machine is silent
    otherwise, and the run is then ten times slower for a reason nothing in
    the output explains.
    """
    report: dict = {"library": "torch", "device": "cpu"}
    try:
        import torch
    except ImportError:
        report["detail"] = "not installed"
        return report

    report["version"] = torch.__version__
    threads = torch_threads()
    try:
        torch.set_num_threads(threads)
        report["threads"] = threads
    except (RuntimeError, ValueError) as exc:
        report["detail"] = f"thread count unchanged: {exc}"

    if force_cpu():
        report["reason"] = "config.FORCE_CPU is set"
        return report

    # Order matters: the vendor backends first, then Apple, then Intel.
    # torch reports a ROCm build through the CUDA API, so `is_available()`
    # covers both and `version.hip` says which one it is.
    try:
        if torch.cuda.is_available():
            report["device"] = "cuda"
            report["backend"] = "rocm" if torch.version.hip else "cuda"
            # The device name is a nicety; the device still works without
            # it, so a driver that will not answer costs a log line.
            try:
                report["gpu"] = torch.cuda.get_device_name(0)
            except Exception:  # noqa: BLE001, S110
                pass
            return report
    # Each backend is probed the same way and for the same reason: a build
    # without it compiled in, or a driver that is present but unhealthy,
    # raises rather than returning False. Falling through to the next
    # backend -- and ultimately to the CPU -- is the right answer every time.
    except Exception:  # noqa: BLE001, S110
        pass

    try:
        if torch.backends.mps.is_available():
            report.update(device="mps", backend="mps")
            return report
    except Exception:  # noqa: BLE001, S110
        pass

    try:
        if hasattr(torch, "xpu") and torch.xpu.is_available():
            report.update(device="xpu", backend="xpu")
            return report
    except Exception:  # noqa: BLE001, S110
        pass

    # Still on the CPU. Say which of the two reasons it is.
    present = machine().accelerators
    if present:
        build = "+cpu" in torch.__version__ or not torch.version.cuda
        report["reason"] = (
            f"{present[0].vendor} GPU present but this torch build cannot "
            "use it" + (" (CPU-only wheel)" if build else "")
        )
    else:
        report["reason"] = "no discrete GPU detected"
    return report


# --- Reporting --------------------------------------------------------------

def summary() -> list[str]:
    """The profile as lines for a log or the setup check."""
    found = machine()
    cpu = found.cpu

    topology = f"{cpu.physical} physical / {cpu.logical} logical"
    if cpu.hybrid:
        topology += (f", {cpu.performance} performance + "
                     f"{cpu.physical - cpu.performance} efficiency")
    if cpu.source == "assumed":
        topology += " (assumed: topology probe unavailable)"

    lines = [
        f"CPU: {cpu.brand or 'unknown'}",
        f"  cores: {topology}",
        (f"  threads: {torch_threads()} for PyTorch, "
         f"{subprocess_jobs()} for CLI tools; TensorFlow "
         + (f"set to {tensorflow_threads()}" if tensorflow_threads()
            else "left at its own default")),
    ]

    if not found.gpus:
        lines.append("GPU: none detected -- every stage runs on the CPU")
    else:
        for gpu in found.gpus:
            memory = f", {gpu.memory_mb} MB" if gpu.memory_mb else ""
            kind = "discrete" if gpu.discrete else "integrated"
            lines.append(f"GPU: {gpu.name} ({gpu.vendor}, {kind}{memory})")
        if not found.accelerators:
            lines.append(
                "  integrated only: nothing to offload to, which is not a "
                "fault to fix"
            )

    options = ollama_options()
    lines.append(
        "Ollama: left to its own detection"
        if not options else f"Ollama: {options}"
    )
    return lines


def describe() -> dict:
    """The profile as data, for a run's metadata."""
    found = machine()
    return {
        "cpu": asdict(found.cpu),
        "gpus": [asdict(gpu) for gpu in found.gpus],
        "system": found.system,
        "machine": found.machine_type,
        "threads": {
            # 0 means "not set by us"; the recommendation is carried beside it
            # so a reader can see what was considered and declined.
            "tensorflow": tensorflow_threads(),
            "tensorflow_recommended": recommended_tensorflow_threads(),
            "torch": torch_threads(),
            "subprocess": subprocess_jobs(),
        },
    }


def main() -> None:
    """`python src/hardware.py` prints what this machine offers."""
    for line in summary():
        print(line)
    print()
    for library in (configure_torch(), configure_tensorflow()):
        name = library.pop("library")
        print(f"{name}: {library}")


if __name__ == "__main__":
    main()
