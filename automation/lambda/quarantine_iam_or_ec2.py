import json
import os
import boto3

ec2 = boto3.client("ec2")
sns = boto3.client("sns")

QUARANTINE_SG_ID = os.environ.get("QUARANTINE_SG_ID", "sg-REPLACE_ME")
SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")


def lambda_handler(event, context):
    detail = event.get("detail", {})
    finding_type = detail.get("type", "Unknown")
    severity = detail.get("severity", 0)
    resource = detail.get("resource", {})

    actions_taken = []

    if resource.get("resourceType") == "Instance":
        instance_id = resource.get("instanceDetails", {}).get("instanceId")
        if instance_id and QUARANTINE_SG_ID != "sg-REPLACE_ME":
            ec2.modify_instance_attribute(
                InstanceId=instance_id,
                Groups=[QUARANTINE_SG_ID]
            )
            actions_taken.append(f"Isolated EC2 instance {instance_id} into {QUARANTINE_SG_ID}")

    message = {
        "finding_type": finding_type,
        "severity": severity,
        "actions_taken": actions_taken or ["Alert logged; manual review required."]
    }

    if SNS_TOPIC_ARN:
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject=f"[GuardDuty Severity {severity}] {finding_type}",
            Message=json.dumps(message, indent=2)
        )

    return {"statusCode": 200, "body": json.dumps(message)}
