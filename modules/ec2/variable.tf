variable "ami_id" {
  description = "The AMI ID to use for the instance"
  type        = string
  default     = "ami-06f621d90fa29f6d0"  # Update this as per your region
}

variable "instance_type" {
  description = "The type of instance to use"
  type        = string
  default     = "t2.micro"
}

variable "subnet_id" {
  description = "The ID of the subnet to launch the instance in"
  type        = string
}

variable "key_name" {
  description = "The key name to use for the instance"
  type        = string
  default     = "my-key-pair"  # Ensure this key pair exists in your AWS account
}

variable "security_group_id" {
  description = "The ID of the security group to associate with the instance"
  type        = string
}
