import duckdb
import json
import os

def lambda_handler(event, context):
    # Ensure /tmp is used for any temporary files
    os.environ['HOME'] = '/tmp'

    conn = duckdb.connect(':memory:')
    result = conn.execute("SELECT 1 AS test_value").fetchall()
    conn.close()

    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 'DuckDB query succeeded',
            'result': result
        })
    }
