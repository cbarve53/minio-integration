import boto3
from botocore.client import Config

MINIO_ENDPOINT = "http://localhost:30090"
ACCESS_KEY = "minioadmin"
SECRET_KEY = "minioadminpass"

# Initialize S3 client
s3 = boto3.client(
    "s3",
    endpoint_url=MINIO_ENDPOINT,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    config=Config(signature_version="s3v4"),
    region_name="us-east-1"
)

# Create a bucket
bucket_name = "test-bucket"
s3.create_bucket(Bucket=bucket_name)

# Upload a file
file_name = "sample_data.csv"
s3.upload_file(file_name, bucket_name, file_name)

print(f"✅ Uploaded {file_name} to {bucket_name} in MinIO")
