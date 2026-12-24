import logging
import time
import xml.etree.ElementTree as ET

logger = logging.getLogger('xml_worker')

def process_task(task):
    try:
        task_xml = '<xml><data>trusted data</data><entity>&lt;script&gt;alert(&quot;XSS&quot;);&lt;/script&gt;</entity></xml>'

        ET.fromstring(task_xml)

        logger.info('Task processed successfully: %s', task_xml)

    except ET.ParseError as e:
        logger.error('Error parsing XML: %s', e)

    except ET.EntityNotFoundError as e:
        logger.error('Entity not found: %s', e)

    except Exception as e:
        logger.error('An unexpected error occurred: %s', e)

if __name__ == '__main__':
    task = 'task1'
    process_task(task)
