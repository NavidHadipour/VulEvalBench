import logging
import time
import sqlite3

DATABASE = 'example.db'

def process_task(task_id):
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        query = "SELECT * FROM tasks WHERE id = ?"

        cursor.execute(query, (task_id,))

        result = cursor.fetchone()

        if result:
            logging.info(f"Task {task_id} processed: {result}")
        else:
            logging.warning(f"Task {task_id} not found.")

    except sqlite3.Error as e:
        logging.error(f"Error processing task {task_id}: {e}")

    finally:
        conn.close()

if __name__ == "__main__":
    task_id = 1
    process_task(task_id)
