resource "aws_instance" "ec2_python" {
            instance_type = "t2.micro"
            disk_size = 50
            public_ip = true}