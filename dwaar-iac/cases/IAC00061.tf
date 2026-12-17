resource "aws_eks_cluster" "main" {
  name     = "main"
  role_arn = "arn:aws:iam::123456789012:role/eks"

  vpc_config {
    subnet_ids              = ["subnet-0a1b", "subnet-0c2d"]
    endpoint_private_access = true
    endpoint_public_access  = false
  }
}
