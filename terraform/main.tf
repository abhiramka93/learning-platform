provider "aws" {
  region = "ap-south-2"
}

data "aws_ami" "example" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "image-id"
    values = ["ami-0c24c764e44ed98f2"]
  }
}
resource "aws_instance" "web" {
  ami           = data.aws_ami.example.id
  instance_type = "t3.micro"

  tags = {
    Name = "MyFirstTerraformInstance"
  }
}
output "ami_id" {
  value       = data.aws_ami.example.id
}
