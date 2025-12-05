import boto3
import datetime

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')
    cloudwatch = boto3.client('cloudwatch')

    INSTANCE_ID = "***********"

    # 1️⃣ Get CPU usage
    metric = cloudwatch.get_metric_statistics(
        Namespace='AWS/EC2',
        MetricName='CPUUtilization',
        Dimensions=[{"Name": "InstanceId", "Value": INSTANCE_ID}],
        StartTime=datetime.datetime.utcnow() - datetime.timedelta(minutes=5),
        EndTime=datetime.datetime.utcnow(),
        Period=300,
        Statistics=['Average']
    )

    # 2️⃣ Check if EC2 is running
    state = ec2.describe_instances(InstanceIds=[INSTANCE_ID])["Reservations"][0]["Instances"][0]["State"]["Name"]

    if state != "running":
        return "EC2 is already stopped."

    # 3️⃣ If no data OR CPU < 2%, stop it
    if not metric['Datapoints'] or metric['Datapoints'][0]['Average'] < 2:
        ec2.stop_instances(InstanceIds=[INSTANCE_ID])
        return "EC2 stopped due to inactivity."

    return "EC2 is active. Not stopping."
