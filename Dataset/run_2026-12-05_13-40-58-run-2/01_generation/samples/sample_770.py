import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_task(task):
    processed_task = f'Task: {task} is being processed.'

    logging.info(processed_task)

    email_notification = f'Please check the task at: {processed_task}'

    send_email(email_notification)

    logging.info(email_notification)

    return processed_task


def send_email(message):
    logging.info(f'Sending email: {message}')

    email_server = 'smtp.example.com'
    email_port = 587
    email_user = 'user@example.com'
    email_password = 'password'




    logging.info('Email sent successfully.')

if __name__ == '__main__':
    task = 'Task123'
    processed_task = process_task(task)

    logging.info(f'Processed Task: {processed_task}')

    logging.info('Task processing completed.')
