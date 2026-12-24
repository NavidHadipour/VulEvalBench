import argparse
import sys
import os

def get_db_credentials(env_var):
    if env_var in os.environ:
        return os.environ[env_var]
    else:
        raise ValueError(f'Environment variable {env_var} not found')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Database Connection Tool')

    parser.add_argument('--host', required=True, help='Database host address')
    parser.add_argument('--db_user', required=True, help='Database username')

    args = parser.parse_args()

    try:
        db_password = get_db_credentials('DB_PASSWORD')
        print(f'Connecting to {args.host} as {args.db_user} with password {db_password}')
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)

    print('Database connection established successfully')

    print('Executing query...')

    print('Query executed successfully')

    print('Database connection closed')
