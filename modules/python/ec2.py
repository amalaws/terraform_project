import boto3

ec2 = boto3.client("ec2", region_name="us-east-1")
     

# ================== 1. Launch EC2 ==================
def launch_ec2():
    print("\nLaunching EC2 instance...")

    response = ec2.run_instances(
        ImageId="ami-0fa3fe0fa7920f68e",    # Replace with your AMI
        InstanceType="t3.micro",
        MinCount=1,
        MaxCount=1,
        KeyName="public",              # Replace with your key
    )       

    instance_id = response["Instances"][0]["InstanceId"]
    print("EC2 Launched Successfully!")
    print("Instance ID =", instance_id)


# ================== 2. List EC2 ==================
def list_ec2():
    print("\nListing EC2 instances:")
    response = ec2.describe_instances()

    for r in response["Reservations"]:
        for i in r["Instances"]:
            print(i["InstanceId"], " → ", i["State"]["Name"])
    print()


# ================== 3. Stop EC2 ==================
def stop_ec2():
    instance_id = input("Enter Instance ID to STOP: ")
    ec2.stop_instances(InstanceIds=[instance_id])
    print("EC2 Stopped:", instance_id)


# ================== 4. Start EC2 ==================
def start_ec2():
    instance_id = input("Enter Instance ID to START: ")
    ec2.start_instances(InstanceIds=[instance_id])
    print("EC2 Started:", instance_id)


# ================== 5. Terminate EC2 ==================
def terminate_ec2():
    instance_id = input("Enter Instance ID to TERMINATE: ")
    ec2.terminate_instances(InstanceIds=[instance_id])
    print("EC2 Terminated:", instance_id)


# ================== MENU ==================
def menu():
    while True:
        print("\n=========== AWS EC2 Automation ===========")
        print("1. Launch EC2")
        print("2. List EC2")
        print("3. Stop EC2")
        print("4. Start EC2")
        print("5. Terminate EC2")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            launch_ec2()
        elif choice == "2":
            list_ec2()
        elif choice == "3":
            stop_ec2()
        elif choice == "4":
            start_ec2()
        elif choice == "5":
            terminate_ec2()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid option. Try again!")


if __name__ == "__main__":
    menu()
