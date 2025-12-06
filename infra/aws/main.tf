terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

resource "aws_s3_bucket" "data" {
  bucket = var.s3_bucket
  force_destroy = true
}

resource "aws_s3_bucket" "models" {
  bucket = "${var.s3_bucket}-models"
  force_destroy = true
}

output "s3_data_bucket" {
  value = aws_s3_bucket.data.bucket
}

output "s3_model_bucket" {
  value = aws_s3_bucket.models.bucket
}
