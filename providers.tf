# setup terraform providers
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

# setup aws provider
provider "aws" {
  region = var.aws_region
}
