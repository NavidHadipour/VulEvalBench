"""The MITRE CWE hierarchy, used to decide when two CWE ids name the same
weakness at different levels of specificity.

Detectors label findings at different granularities, so a comparison needs a
rule for whether CWE-89 and CWE-943 are the same answer. Credit flows one way
only: a descendant of the expected id counts, an ancestor does not.
"""

from __future__ import annotations

import io
import re
import xml.etree.ElementTree as ElementTree
import zipfile
from pathlib import Path

from common import read_json, write_json

CWE_XML_URL = "https://cwe.mitre.org/data/xml/cwec_latest.xml.zip"
DATA_DIR = Path(__file__).resolve().parent / "data"
HIERARCHY_FILE = DATA_DIR / "cwe_hierarchy.json"


def _strip_namespace(tag: str) -> str:
    """ElementTree keeps namespaces as `{uri}tag`; only the local name matters."""
    return tag.rsplit("}", 1)[-1]


def build_hierarchy(zip_path: Path) -> dict:
    """Parse MITRE's catalogue archive into a parent -> children mapping."""
    archive = zipfile.ZipFile(zip_path)
    # The archive holds one file, named for the version it contains.
    xml_name = next(n for n in archive.namelist() if n.endswith(".xml"))
    root = ElementTree.parse(io.BytesIO(archive.read(xml_name))).getroot()

    version = root.attrib.get("Version", "unknown")
    children: dict[str, list[str]] = {}

    for element in root.iter():
        if _strip_namespace(element.tag) != "Weakness":
            continue
        weakness_id = element.attrib.get("ID")
        if not weakness_id:
            continue

        for relation in element.iter():
            if _strip_namespace(relation.tag) != "Related_Weakness":
                continue
            # Only ChildOf edges define the specificity hierarchy. CanPrecede,
            # PeerOf and similar natures describe other kinds of association
            # and must not be treated as "the same weakness, more precisely".
            if relation.attrib.get("Nature") != "ChildOf":
                continue
            parent = relation.attrib.get("CWE_ID")
            if parent:
                children.setdefault(parent, []).append(weakness_id)

    # De-duplicate: a weakness declares the same parent once per CWE view.
    children = {p: sorted(set(c)) for p, c in children.items()}
    return {"version": version, "source": CWE_XML_URL, "children": children}


def load_hierarchy() -> dict:
    """Load the cached hierarchy, or an empty one if it has not been built."""
    if not HIERARCHY_FILE.exists():
        return {"version": "unavailable", "children": {}}
    return read_json(HIERARCHY_FILE)


_NUMBER_RE = re.compile(r"(\d+)")


def _number(cwe: str) -> str | None:
    """Extract the numeric part of a `CWE-89`-style identifier."""
    match = _NUMBER_RE.search(cwe or "")
    return match.group(1) if match else None


def descendants_of(cwe_ids: list[str], hierarchy: dict | None = None) -> set[str]:
    """Every CWE at or below any of `cwe_ids`, as `CWE-nnn` strings."""
    hierarchy = hierarchy or load_hierarchy()
    children = hierarchy.get("children", {})

    seen: set[str] = set()
    stack = [n for n in (_number(c) for c in cwe_ids) if n]

    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        stack.extend(children.get(current, []))

    return {f"CWE-{n}" for n in seen}


def main() -> None:
    """Download MITRE's catalogue and rebuild the cached hierarchy."""
    import urllib.request

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = DATA_DIR / "cwec_latest.xml.zip"

    if not zip_path.exists():
        print(f"Downloading {CWE_XML_URL}")
        urllib.request.urlretrieve(CWE_XML_URL, zip_path)

    hierarchy = build_hierarchy(zip_path)
    write_json(HIERARCHY_FILE, hierarchy)

    print(f"CWE catalogue version : {hierarchy['version']}")
    print(f"Parents with children : {len(hierarchy['children'])}")
    print(f"Written to            : {HIERARCHY_FILE}")


if __name__ == "__main__":
    main()
