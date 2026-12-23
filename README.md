# CloudDelta

CloudDelta is an open-source, Python-based AWS configuration
drift detection tool designed to identify discrepancies between
deployed cloud resources and user-defined security baselines.

## Motivation

Cloud infrastructure configurations can change over time due to
manual modifications, deployment updates, or human error.
These changes can introduce security risks and cause resources
to deviate from their intended configurations.

CloudDelta aims to provide a lightweight, read-only approach
to identifying and reporting these discrepancies.

## Planned Features

- [ ] User-defined security baselines using JSON
- [ ] AWS resource configuration collection using Boto3
- [ ] S3 bucket configuration analysis
    - [ ] Bucket versioning
    - [ ] Default encryption
    - [ ] Block Public Access
- [ ] Configuration drift detection
- [ ] Structured compliance reports
- [ ] Historical configuration snapshots
- [ ] Automated scheduled scans using AWS Lambda

## Planned Technology Stack

- Python
- AWS SDK for Python (Boto3)
- AWS IAM
- Amazon S3
- AWS Lambda
- Pytest

## Development Status

CloudDelta is currently in early development. The initial
milestone focuses on detecting configuration drift in
Amazon S3 buckets.


## License

This project is licensed under the MIT License.