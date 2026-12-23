import sys
import json
import datetime
import base64
from zoneinfo import ZoneInfo

def lambda_handler(event, context):

    datetime_now = datetime.datetime.now(ZoneInfo("Asia/Tashkent"))
    current_datetime = datetime_now.strftime("%d-%m-%Y %H:%M:%S")

    if 'body' not in event or event['body'] is None:
        PAYLOAD = "NOT PROVIDED"
    else:
        body = event['body']

        if event.get('isBase64Encoded', False):
            PAYLOAD = base64.b64decode(body).decode('utf-8')
        else:
            PAYLOAD = body

    response = {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "APIVersion": "v1.2",
            "Message": "AWS Lambda with Docker and Python!",
            "Developer": "Farxod Muslimov",
            "Python": str(sys.version),
            "TimeStamp": current_datetime,
            "TimeZone": "Asia/Tashkent (UTC+5)",
            "Payload": PAYLOAD
        })
    }

    return response
