import boto3

# Create EC2 client
ec2 = boto3.client("ec2", region_name="us-east-1")

# Launch EC2 instance
response = ec2.run_instances(
    ImageId="ami-0fa3fe0fa7920f68e",     # your AMI ID
    InstanceType="t3.micro",            # free-tier eligible
    MinCount=1,
    MaxCount=1,
    KeyName="public",               # your SSH key name
  
   
)

print("EC2 Instance created successfully!")
print("Instance ID:", response['Instances'][0]['InstanceId'])




