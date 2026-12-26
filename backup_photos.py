import os
import boto3

KEY = os.environ["AWS_KEY"]
SECRET = os.environ["AWS_SECRET"]

s3 = boto3.client("s3", aws_access_key_id=KEY, aws_secret_access_key=SECRET)
s3.upload_file("photos/dosa.jpg", "family-photos", "dosa.jpg")
