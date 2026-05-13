import os
import boto3

bucket = os.environ["S3_BUCKET"]
key = os.environ["S3_KEY"]

print(f"Downloading s3://{bucket}/{key}")

s3 = boto3.client("s3")
obj = s3.get_object(Bucket=bucket, Key=key)
content = obj["Body"].read().decode("utf-8", errors="replace")

print("=== File Content ===")
print(content)
print("=== Done ===")
