# MinIO Integration Project

## Project Description
This project sets up a MinIO instance inside a local Kubernetes cluster and configures it as an S3-compatible object storage layer. MinIO provides high-performance, Amazon S3-compatible object storage suitable for local data pipelines.

## Structure
```
minio-integration/
├── k8s/
│   ├── minio-deployment.yaml
│   ├── minio-service.yaml
│   └── minio-secret.yaml
├── src/
│   └── upload_to_minio.py
├── requirements.txt
└── README.md
```

## Setup Steps

### 1. Deploy to Kubernetes
```
kubectl apply -f k8s/
```

### 2. Access MinIO Console
```
http://localhost:30091
Username: minioadmin
Password: minioadminpass
```

### 3. Use Python Client
Run the script in `src/` to upload a file to your local MinIO bucket.

### 4. Verify Upload
```
mc alias set local http://localhost:30090 minioadmin minioadminpass
mc ls local/test-bucket
```

✅ MinIO is now ready as a local S3-compatible object storage.
