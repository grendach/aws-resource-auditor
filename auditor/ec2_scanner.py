import boto3
from datetime import datetime, timezone

class EC2Scanner:
    def __init__(self, session: boto3.Session):
        self.client = session.client('ec2')

    def get_stopped_instances(self) -> list[dict]:
        """
        Returns a list of stopped EC2 instances with useful metadata.
        Each item should be a dict with:
        - instance_id
        - instance_type
        - launch_time
        - days_stopped (calculate from launch_time to now)
        - region
        """
        findings = []

        response = self.client.describe_instances(
            Filters=[
                {
                    'Name': 'instance-state-name',
                    'Values': ['stopped']
                }
            ]
        )

        for reservation in response['Reservations']:
            for instance in reservation['Instances']:
                # extract fields
                instance_id = instance['InstanceId']
                instance_type = instance['InstanceType']
                launch_time = instance['LaunchTime']
                region = self.client.meta.region_name
                days_stopped = (datetime.now(timezone.utc) - launch_time).days
                findings.append({
                    'instance_id': instance_id,
                    'instance_type': instance_type,
                    'launch_time': launch_time,
                    'days_stopped': days_stopped,
                    'region': region
                })

        return findings

    def scan(self) -> list[dict]:
        findings = []
        findings.extend(self.get_stopped_instances())
        return findings
