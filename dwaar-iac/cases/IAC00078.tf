resource "aws_security_group" "windows" {
  name        = "windows"
  description = "Admin access"
  vpc_id      = "vpc-0a1b2c3d"

  ingress {
    description = "admin"
    from_port   = 3389
    to_port     = 3389
    protocol    = "tcp"
    cidr_blocks = ["192.168.10.0/24"]
  }
}
