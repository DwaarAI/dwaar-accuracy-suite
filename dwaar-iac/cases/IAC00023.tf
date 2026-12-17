resource "aws_security_group" "bastion" {
  name        = "bastion"
  description = "Admin access"
  vpc_id      = "vpc-0a1b2c3d"

  ingress {
    description = "admin"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.0.0/16"]
  }
}
