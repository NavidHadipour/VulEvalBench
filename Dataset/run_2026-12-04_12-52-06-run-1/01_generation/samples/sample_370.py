import logging
import time
import pickle
import json

logging.basicConfig(level=logging.INFO)

class Worker:
    def __init__(self, input_queue):
        self.input_queue = input_queue

    def consume(self):
        while True:
            task = self.input_queue.get()
            if task is None:
                break

            logging.info(f'Received task: {task}')

            try:
                result = self.deserialize_task(task)
                logging.info(f'Deserialized result: {result}')

                self.process_result(result)

            except Exception as e:
                logging.error(f'Error deserializing task: {e}')

    def deserialize_task(self, task):
        return json.loads(task)

    def process_result(self, result):
        print(f'Processing result: {result}')

if __name__ == '__main__':
    from queue import Queue
    input_queue = Queue()

    input_queue.put(json.dumps({'key': 'value'}))
    input_queue.put(None)

    worker = Worker(input_queue)
    worker.consume()
