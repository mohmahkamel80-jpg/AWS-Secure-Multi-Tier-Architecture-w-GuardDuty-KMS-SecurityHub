# Secure Multi-Tier Architecture with GuardDuty, KMS & Security Hub

A defense-in-depth AWS reference architecture for a three-tier application (Web, App, Data) aligned with the **AWS Certified Solutions Architect – Associate (SAA-C03) Security domain** and the **AWS Well-Architected Framework (Security Pillar)**.

![Architecture Overview](architecture/architecture.png)

> **Note:** Open `diagrams/architecture.drawio` in [draw.io / diagrams.net](https://app.diagrams.net/) to customize or export your own high-resolution PNG and save it as `diagrams/architecture-overview.png`.

## Architecture Highlights
- **Edge Protection:** CloudFront, AWS WAF (SQLi/XSS managed rules), Shield Standard, and ACM TLS 1.2/1.3 enforcement.
- **Network Segmentation:** Multi-AZ VPC (`10.0.0.0/16`) with Public (ALB/NAT), Private App, and Isolated Data subnets; Security Groups follow least-privilege chaining.
- **Encryption at Rest & In Transit:** Customer-Managed Keys (CMKs) in **AWS KMS** with key policies and grant-based access controls protecting RDS, EBS, S3, and SSM Parameter Store.
- **Secrets Lifecycle:** **Secrets Manager** with automated Lambda-backed RDS credential rotation and CloudTrail read-audit logging.
- **Threat Detection & Posture:** **GuardDuty** (Recon, Backdoor, CryptoCurrency findings), **CloudTrail** (all-region + log file integrity validation), **AWS Config** rules with **SSM** auto-remediation, and **Security Hub** (CIS AWS Foundations Benchmark & PCI DSS).
- **Guardrails & Identity:** Organization **SCPs** (deny root, enforce approved regions/encryption), IAM roles with **Permission Boundaries**, and **EventBridge + Lambda** automated response.

## Service-to-Control Mapping
| Layer / Service | Primary Security Control | Verification Signal |
| :--- | :--- | :--- |
| WAF + Shield Standard | Blocks SQLi, XSS, rate spikes, volumetric DDoS | Sampled requests & WAF CloudWatch metrics |
| KMS CMKs | Key policies, rotation, grant scoping | `DescribeKey` rotation enabled; no `*` principals |
| Secrets Manager | Automated RDS password rotation | Rotation history & `GetSecretValue` in CloudTrail |
| CloudTrail | Multi-region trail + log validation | Digest files delivered to encrypted S3 bucket |
| AWS Config + SSM | Drift detection & auto-remediation | Rule status transitions from `NON_COMPLIANT` to `COMPLIANT` |
| GuardDuty + EventBridge | Finding-driven quarantine automation | Lambda execution logs + Security Hub `ACTIVE` -> `RESOLVED` |
| IAM + SCPs | Least privilege, permission boundaries, deny root | IAM Policy Simulator & SCP evaluation tests |

## Automated Incident Response Workflow
1. **Detection:** GuardDuty emits a `Recon`, `Backdoor`, or `CryptoCurrency` finding (or AWS Config flags a public S3 bucket / unencrypted EBS volume).
2. **Routing:** EventBridge matches severity (`>= 4.0` for GuardDuty) and invokes Lambda.
3. **Containment:** Lambda isolates the affected EC2 instance by swapping its security group to a quarantine group (no ingress/egress) or revokes temporary STS sessions.
4. **Reporting:** Lambda publishes context to an SNS topic for the security team.

## Repository Contents
- `diagrams/` — Editable `.drawio` architecture source and Mermaid diagram guide.
- `docs/` — Threat model (STRIDE), IAM/SCP design notes, KMS/Secrets runbooks, and compliance mapping.
- `policies/` — Reference SCP, KMS key policy, and permission boundary JSON templates.
- `automation/` — EventBridge rule definition and Python Lambda remediation handler.

## Deployment & Testing Notes
- Provisioning NAT Gateways, Multi-AZ RDS, GuardDuty, and Config incurs ongoing charges; tear down lab resources after testing.
- Test EventBridge + Lambda remediation in a dedicated sandbox account before enabling destructive containment actions.

## License

MIT, see [LICENSE](LICENSE).
