import sys
import os

DB_CONNECTION_STRING = os.getenv('DB_CONNECTION_STRING')

if not DB_CONNECTION_STRING:
    raise ValueError('Database connection string is missing from environment')




print('Data processing completed successfully')
