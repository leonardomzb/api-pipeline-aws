import logging

from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)

def get_client():
    return S3Hook(aws_conn_id="s3_default").get_conn()


def upload_file(bucket: str, key: str, data: str):
    try:
        client = get_client()

        client.put_object(
            Bucket=bucket,
            Key=key,
            Body=data,
        )

    except ClientError:
      logger.exception("Error subiendo archivo.", key, bucket)
      raise