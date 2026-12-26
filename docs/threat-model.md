# Threat Model (STRIDE)

| Threat | Example Scenario | AWS Mitigation |
| :--- | :--- | :--- |
| **Spoofing** | Stolen IAM credentials used from an unusual IP | GuardDuty `Recon` / `UnauthorizedAccess` + IAM MFA + SCPs |
| **Tampering** | Attacker alters CloudTrail logs or S3 objects | CloudTrail log file integrity validation + KMS CMKs + S3 Versioning |
| **Repudiation** | User denies reading an RDS secret | CloudTrail data/management events for `GetSecretValue` |
| **Information Disclosure** | Unencrypted RDS/EBS snapshot shared externally | KMS CMKs with strict key policies + Config rule `rds-storage-encrypted` |
| **Denial of Service** | HTTP flood or SQLi/XSS targeting the ALB | CloudFront + AWS WAF managed rules + Shield Standard |
| **Elevation of Privilege** | Compromised app role tries to attach `AdministratorAccess` | IAM Permission Boundary + Organization SCPs |
