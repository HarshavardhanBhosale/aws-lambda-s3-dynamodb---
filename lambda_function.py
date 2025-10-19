import boto3
from uuid import uuid4

def lambda_handler(event, context):
    s3 = boto3.client("s3")
    dynamodb = boto3.resource("dynamodb")
    
    for record in event["Records"]:
        bucket_name = record["s3"]["bucket"]["name"]
        object_key = record["s3"]["object"]["key"]
        size = record["s3"]["object"].get("size", -1)
        event_time = record["eventTime"]
        event_name = record.get("eventName", "UnknownEvent")  # Added fallback for missing eventName
        
        table = dynamodb.Table("harsh_table")
        table.put_item(
            Item={
                "id": str(uuid4()),
                "Bucket": bucket_name,
                "Object": object_key,
                "Size": size,
                "Event": event_name,
                "EventTime": event_time
            }
        )