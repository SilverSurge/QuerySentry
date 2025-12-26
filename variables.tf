variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "aws_azs" {
  type    = list(string)
  default = ["us-east-1a", "us-east-1b"]
}

variable "project_name" {
  type    = string
  default = "query-sentry"
}

variable "db_name" {
  type = string
}

variable "db_username" {
  type = string
}

variable "db_password" {
  type      = string
  sensitive = true
}

variable "model_id" {
  type = string
}
