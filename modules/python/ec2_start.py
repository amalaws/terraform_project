import boto3

# Create EC2 client
ec2 = boto3.client("ec2", region_name="us-east-1")

def launch_ec2():
    response = ec2.run_instances(
        ImageId="ami-0fa3fe0fa7920f68e",   # Replace with your AMI ID
        InstanceType="t2.micro",          # Free-tier eligible
        MinCount=1,
        MaxCount=1,
        KeyName="public",             # Replace with your keypair
        TagSpecifications=[
            {
                "ResourceType": "instance",
                "Tags": [
                    {"Key": "Name", "Value": "MyPythonEC2"}
                ]
            }
        ]
    )

    instance_id = response["Instances"][0]["InstanceId"]
    print("EC2 Instance Launched Successfully!")
    print("Instance ID:", instance_id)


# Run it
launch_ec2()
