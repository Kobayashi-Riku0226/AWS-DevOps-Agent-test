variable "aws_region" {
  default = "ap-northeast-1"
}

variable "vpc_cidr" {
  default = "172.17.0.0/16"
}

variable "public_subnet_cidrs" {
  default = ["172.17.1.0/24", "172.17.2.0/24"]
}

variable "availability_zones" {
  default = ["ap-northeast-1a", "ap-northeast-1c"]
}

variable "instance_type" {
  default = "t3.micro"
}

variable "ami_id" {
  description = "Ubuntu AMI (ap-northeast-1)"
  default     = "ami-0478d64d580a0c8e5"
}

variable "key_name" {
  description = "EC2 Key Pair name for SSH access"
}

variable "project_name" {
  default = "devops-agent-test-alb-ec2"
}

variable "allowed_cidr" {
  description = "CIDR block allowed for SSH access"
  default     = "0.0.0.0/0"
}