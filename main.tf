module "vpc" {
  source = "./modules/vpc"

  vpc_cidr = "10.0.0.0/16"
  vpc_name = "main-vpc"
}

module "subnet" {
  source = "./modules/subnet"

  vpc_id                 = module.vpc.vpc_id
 

  public_subnet_cidr     = "10.0.1.0/24"
  private_subnet_cidr    = "10.0.2.0/24"
  availability_zone      = "us-east-1a"
  public_subnet_name     = "public-subnet"
  private_subnet_name    = "private-subnet"
  internet_gateway_name  = "main-gateway"
  public_route_table_name = "public-route-table"
}

resource "aws_security_group" "web_sg" {
  vpc_id      = module.vpc.vpc_id
  description = "Allow HTTP and SSH traffic"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "web-sg"
  }
}

module "ec2" {
  source = "./modules/ec2"
  count = 2
  ami_id            = "ami-0cae6d6fe6048ca2c"  # Update this as per your region
  instance_type     = "t3.micro"
  subnet_id         = module.subnet.public_subnet_id
  key_name          = "public"  # Ensure this key pair exists in your AWS account
  security_group_id = aws_security_group.web_sg.id
}

resource "aws_instance" "web" {
  count = 1 
  ami           = "ami-0ecb62995f68bb549"
  instance_type = "t3.micro"

 

  tags = {
    Name = "HelloWorld"
  }
}
