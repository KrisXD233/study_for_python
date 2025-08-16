first_name = "ada"
#定义变量
last_name = "lovelace"
#定义变量
full_name = f"{first_name} {last_name}" #f-string
#full_name = "{} {}".format(first_name,last_name) #.format
#full_name = first_name + " " + last_name #硬拼
message = f"Hello,{full_name.title()}"
#定义变量
print(message)
#输出