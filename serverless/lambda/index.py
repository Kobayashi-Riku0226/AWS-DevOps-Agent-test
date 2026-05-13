import json
import os
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])


def handler(event, context):
    userid = event.get("queryStringParameters", {}).get("userid")
    if not userid:
        return {"statusCode": 400, "body": json.dumps({"error": "userid is required"})}

    try:
        response = table.get_item(Key={"id": int(userid)})
        item = response.get("Item")
        if not item:
            return {"statusCode": 404, "body": json.dumps({"error": "User not found"})}

        return {
            "statusCode": 200,
            "body": json.dumps({
                "username": item["username"],
                "registered_date": item["registered_date"],
            }),
        }
    except Exception:
        return {"statusCode": 500, "body": json.dumps({"error": "Internal server error"})}
