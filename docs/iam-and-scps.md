# IAM & Service Control Policies (SCPs)

## Design Principles
1. **Deny Root Usage:** Organization-level SCP blocks all root account actions except approved recovery procedures.
2. **Region Restriction:** SCP denies resource creation outside approved regions (e.g., `eu-west-1`, `us-east-1`).
3. **Permission Boundaries:** Developers and application roles can only exercise permissions allowed by the intersection of identity policies and the attached permission boundary.
4. **Least Privilege:** No wildcard `*` resources in production application roles.

See reference JSON files in `../policies/`.
