#!/usr/bin/env python3
import aws_cdk as cdk
from stacks.tf_backend_stack import TfBackendStack

app = cdk.App()

# Optional context (can be set via cdk.json or --context on CLI)
bucket_name = app.node.try_get_context("bucketName")  # optional, must be globally unique if provided
table_name  = app.node.try_get_context("tableName") or "tfstate-locks"

TfBackendStack(
    app,
    "TfBackendStack",
    bucket_name=bucket_name,
    table_name=table_name,
    env=cdk.Environment(
        account=app.account,   # or hardcode: account="123456789012"
        region=app.region      # or hardcode: region="us-east-1"
    ),
)

app.synth()