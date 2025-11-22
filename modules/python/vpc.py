import boto3

ec2 = boto3.client("ec2", region_name="us-east-1")

# 1️⃣ Create VPC
vpc_response = ec2.create_vpc(CidrBlock='10.0.0.0/16')
vpc_id = vpc_response['Vpc']['VpcId']
print("VPC Created:", vpc_id)

# Add Name tag
ec2.create_tags(Resources=[vpc_id], Tags=[
    {'Key': 'Name', 'Value': 'MyPythonVPC'}
])

# 2️⃣ Create Internet Gateway
igw_response = ec2.create_internet_gateway()
igw_id = igw_response['InternetGateway']['InternetGatewayId']
print("IGW Created:", igw_id)

# Attach IGW to VPC
ec2.attach_internet_gateway(InternetGatewayId=igw_id, VpcId=vpc_id)

# 3️⃣ Create Public Subnet
subnet_response = ec2.create_subnet(
    VpcId=vpc_id,
    CidrBlock='10.0.1.0/24',
    AvailabilityZone='us-east-1'
)
subnet_id = subnet_response['Subnet']['SubnetId']
print("Subnet Created:", subnet_id)

ec2.create_tags(Resources=[subnet_id], Tags=[
    {'Key': 'Name', 'Value': 'MyPublicSubnet'}
])

# 4️⃣ Create Route Table
rt_response = ec2.create_route_table(VpcId=vpc_id)
rt_id = rt_response['RouteTable']['RouteTableId']
print("Route Table Created:", rt_id)

# Add route to internet
ec2.create_route(
    RouteTableId=rt_id,
    DestinationCidrBlock='0.0.0.0/0',
    GatewayId=igw_id
)

# 5️⃣ Associate Subnet with Route Table
ec2.associate_route_table(SubnetId=subnet_id, RouteTableId=rt_id)

# 6️⃣ Enable auto-assign public IP on subnet
ec2.modify_subnet_attribute(
    SubnetId=subnet_id,
    MapPublicIpOnLaunch={'Value': True}
)

print("\n🎉 VPC Setup Completed Successfully!")
print("VPC ID         :", vpc_id)
print("Subnet ID      :", subnet_id)
print("IGW ID         :", igw_id)
print("Route Table ID :", rt_id)
