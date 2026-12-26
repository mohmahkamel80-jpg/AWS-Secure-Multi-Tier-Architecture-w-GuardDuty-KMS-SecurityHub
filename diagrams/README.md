# Architecture Diagrams

- `architecture.drawio`: Open in [draw.io](https://app.diagrams.net/) or Lucidchart to edit and export `architecture-overview.png`.
- Mermaid source below renders natively in GitHub Markdown:

```mermaid
flowchart TB
    User([Client / Browser]) --> WAF[CloudFront + WAF + Shield Standard]
    WAF --> ALB[ALB - Public Subnets]

    subgraph VPC[VPC 10.0.0.0/16 - Multi-AZ]
        ALB --> APP[App Tier - Private Subnets]
        APP --> RDS[(RDS - Isolated Data Subnet)]
        APP --> S3[(S3 Artifacts / Logs)]
        APP -.-> SM[Secrets Manager - Auto Rotation]
    end

    KMS[AWS KMS CMKs] -.-> RDS
    KMS -.-> S3
    KMS -.-> SM

    APP --> CT[CloudTrail Multi-Region]
    VPC --> CFG[AWS Config + SSM Remediation]
    CT --> GD[GuardDuty]
    CFG --> SH[Security Hub]
    GD --> SH

    GD --> EB[EventBridge]
    EB --> LMB[Lambda Auto-Remediation]
    LMB --> SNS[SNS Security Alerts]
```
