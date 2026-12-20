#################### File Handling ###################

# p = open(r'/home/muntaha/DevOps/FinTech-Enterprise-Project/FinTech-Enterprise-Project-Infra-Terraform/Terraform-FinTech-Infra/Networking/Stage/terraform.tfvars')

# print(p.read())
# r = read, w= create a newfile or overwrite the exsisting file, a = append the text in the exsisting file.
# x = only create a new file.


# r = open("superman.txt", 'a')

# r.write("and now i am appending some content inside the file")
# r.close()

r = open("Batman.tf", 'x')
r = open("Batman.tf", 'a')

r.write('''resource "aws_instance" "ec2_python" {
            instance_type = "t2.micro"
            disk_size = 50
            public_ip = true}''')
r.close()