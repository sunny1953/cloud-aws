import boto3
import time
import urllib.request

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')
    INSTANCE_ID = "*********"
    NEXTCLOUD_URL = "*******"   # Your Elastic IP

    # 1. Start EC2 instance
    ec2.start_instances(InstanceIds=[INSTANCE_ID])

    # 2. Wait until EC2 state = running
    waiter = ec2.get_waiter('instance_running')
    waiter.wait(InstanceIds=[INSTANCE_ID])

    # 3. Wait until Apache / Nextcloud actually responds on port 80
    for _ in range(60):  # 60 attempts × 2 seconds = 120 seconds max wait
        try:
            urllib.request.urlopen(NEXTCLOUD_URL, timeout=2)
            break   # Web server is online → continue
        except:
            time.sleep(2)  # Wait 2 seconds and retry

    # 4. Redirect to Nextcloud UI automatically
    return {
        "statusCode": 302,
        "headers": {
            "Location": NEXTCLOUD_URL,
            "Content-Type": "text/html"
        },
        "body": "<h3>Starting EC2... Redirecting to Nextcloud...</h3>"
    }
