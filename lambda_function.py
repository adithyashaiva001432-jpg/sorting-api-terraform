# lambda_function.py — full code

import json
import boto3
import uuid
from datetime import datetime

# Connect to DynamoDB in Mumbai region
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
table = dynamodb.Table('SortingAPILogs-tf')

def lambda_handler(event, context):
    try:
        # Parse the incoming request body
        body = json.loads(event.get('body', '{}'))
        input_array = body.get('array', [])

        # Sort the array (Python built-in sort)
        sorted_array = sorted(input_array)

        # Save request + response to DynamoDB
        table.put_item(Item={
            'id': str(uuid.uuid4()),  # unique ID for each request
            'timestamp': datetime.utcnow().isoformat(),
            'input': json.dumps(input_array),
            'output': json.dumps(sorted_array)
        })

        # Return the sorted result
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'input_array': input_array,
                'sorted_array': sorted_array
            })
        }

    except Exception as e:
        # Return error if something goes wrong
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }

