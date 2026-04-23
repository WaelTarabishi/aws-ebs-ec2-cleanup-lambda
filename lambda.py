import boto3
from datetime import datetime, timezone, timedelta

ec2 = boto3.client('ec2')

# Configurable retention period
RETENTION_DAYS = 30


def lambda_handler(event, context):
    """
    Entry point for AWS Lambda.

    This function:
    1. Finds unattached EBS volumes
    2. Finds snapshots not linked to existing volumes
    3. Deletes resources older than RETENTION_DAYS
    """

    now = datetime.now(timezone.utc)
    cutoff_date = now - timedelta(days=RETENTION_DAYS)

    # Step 1: Get all volumes
    volumes = ec2.describe_volumes()['Volumes']
    volume_ids = {v['VolumeId'] for v in volumes}

    # Step 2: Delete unattached volumes older than X days
    for volume in volumes:
        if not volume['Attachments']:  # not attached to any EC2
            create_time = volume['CreateTime']

            if create_time < cutoff_date:
                print(f"Deleting volume: {volume['VolumeId']}")
                ec2.delete_volume(VolumeId=volume['VolumeId'])

    # Step 3: Get all snapshots owned by this account
    snapshots = ec2.describe_snapshots(OwnerIds=['self'])['Snapshots']

    # Step 4: Delete orphan snapshots
    for snapshot in snapshots:
        volume_id = snapshot.get('VolumeId')
        start_time = snapshot['StartTime']

        # Case: volume doesn't exist anymore
        if not volume_id or volume_id not in volume_ids:
            if start_time < cutoff_date:
                print(f"Deleting snapshot: {snapshot['SnapshotId']}")
                ec2.delete_snapshot(SnapshotId=snapshot['SnapshotId'])

    return {
        "status": "cleanup completed"
    }