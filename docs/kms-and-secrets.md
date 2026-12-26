# KMS & Secrets Manager Design

## AWS KMS Customer-Managed Keys (CMKs)
- Separate CMKs per domain (Data/RDS, S3/Logs, Secrets Manager) to isolate blast radius.
- Enable automatic annual key rotation.
- Use key policies for administrative separation (Key Admin vs. Key User) and grant-based access for temporary service permissions.

## AWS Secrets Manager
- Store RDS master/application credentials encrypted with a dedicated KMS CMK.
- Configure automatic rotation (e.g., every 30 days) using an AWS Lambda rotation function inside the VPC.
- Route app-tier requests via a VPC Interface Endpoint so traffic never traverses the public internet.
