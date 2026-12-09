import boto3

s3 = boto3.client('s3')

response = s3.create_bucket(
    Bucket='yoga-python-boto3-test-bucket',
    CreateBucketConfiguration={
        'LocationConstraint': 'ap-southeast-2',
        'Tags': [
            {
                'Key': 'test',
                'Value': 'test'
            },
        ]
    },
)
