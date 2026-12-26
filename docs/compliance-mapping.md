# Compliance Mapping (CIS AWS Benchmark & PCI DSS)

| Control Area | AWS Service | CIS AWS Foundations | PCI DSS v3.2.1 / v4.0 |
| :--- | :--- | :--- | :--- |
| Multi-region audit logging | CloudTrail + S3 + KMS | 3.1, 3.2, 3.7 | Req 10.2, 10.5 |
| Encryption at rest | KMS CMKs (RDS/S3/EBS) | 2.1.1, 2.2.1 | Req 3.4, 3.5 |
| Root account restriction | IAM + SCPs | 1.4, 1.5 | Req 7.1, 8.2 |
| Threat detection | GuardDuty + Security Hub | 4.x monitoring | Req 11.4, 12.10 |
| Drift & auto-remediation | AWS Config + SSM | 2.1.2, 2.2.2 | Req 2.2, 11.5 |
