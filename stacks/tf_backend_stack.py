from typing import Optional
import aws_cdk as cdk
from constructs import Construct
from aws_cdk import (
    CfnOutput,
    RemovalPolicy,
    aws_s3 as s3,
    aws_dynamodb as dynamodb,
)

class TfBackendStack(cdk.Stack):
    def __init__(self, scope: Construct, construct_id: str,
                 bucket_name: Optional[str] = None,
                 table_name: str = "tfstate-locks",
                 **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # S3 bucket for Terraform state
        # - If bucket_name is None, CDK will generate a unique physical name
        bucket = s3.Bucket(
            self, "TfStateBucket",
            bucket_name=bucket_name,  # must be globally unique if provided
            versioned=True,
            encryption=s3.BucketEncryption.S3_MANAGED,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            enforce_ssl=True,
            # For demo/cleanup convenience; in PROD consider RETAIN
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True,
        )

        # DynamoDB table for Terraform state locking
        lock_table = dynamodb.Table(
            self, "TfLockTable",
            table_name=table_name,
            partition_key=dynamodb.Attribute(name="LockID", type=dynamodb.AttributeType.STRING),
            billing_mode=dynamodb.BillingMode.PAY_PER_REQUEST,
            # For demo; in PROD consider RETAIN
            removal_policy=RemovalPolicy.DESTROY,
        )

        CfnOutput(self, "BucketName", value=bucket.bucket_name)
        CfnOutput(self, "TableName",  value=lock_table.table_name)