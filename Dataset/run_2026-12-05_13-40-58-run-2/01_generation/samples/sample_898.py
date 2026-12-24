import logging
import time
import html

def process_task(data):
    processed_data = data.upper()

    send_email(processed_data)

    return processed_data


def send_email(data):
    email_body = f"Dear User,<br><br>Processed Data: {data}<br><br>Best regards,<br>System"
    logging.info(f"Sending email to user: {email_body}")

if __name__ == "__main__":
    data = "<script>alert('XSS')</script>"

    processed_data = process_task(data)

    logging.info(f"Processed Data: {processed_data}")

    time.sleep(1)

    logging.info("Task completed.")
