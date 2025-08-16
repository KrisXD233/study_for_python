invitation_list = ['rain','mutsumi','aroii']
print(f"I will invite{invitation_list}")

print(f"\n{invitation_list[1]} can't come,I will invite kris")

invitation_list[1] = "kris"
print(f"\nNow i will invite{invitation_list}")

print("\nBut I find a bigger table,I can invite more people")
invitation_list.insert(0,"akiha")
invitation_list.insert(2,"gongen")
invitation_list.append("color")
print(f"\nNow I will send invatation to {invitation_list}")

print("\nBad news,my new table unreachable,so i only can invite two people")
kicked = invitation_list.pop(0)
sorry = "my new desk unreachable,so I can't invite you"
print(f"\nIm sorry {kicked} {sorry}")
kicked = invitation_list.pop(0)
print(f"\nIm sorry {kicked} {sorry}")
kicked = invitation_list.pop(0)
print(f"\nIm sorry {kicked} {sorry}")
kicked = invitation_list.pop(0)
print(f"\nIm sorry {kicked} {sorry}")

invite = "you still come my home and eat dinner with me"
print(f"\nhi {invitation_list[0]},{invite}")
del invitation_list[0]
print(f"\nhi {invitation_list[0]},{invite}")
del invitation_list[0]
print(f"\nNow my invatation list this empty {invitation_list}")

invitation_list = ['aroii','color']
print(f'\n我邀请了{len(invitation_list)}个人来我的聚会')

#以下为这次练习用到的功能
#设置list
#print打印
#替换list中某位置元素的内容
#.insert 在某位置插入元素
#.append 在末尾插入元素
#.pop 将某位置元素移入另一个变量中
#del 从list中删除某位置的元素

#remove并未用到，但是可以将他用于不知道元素位置但是需要删除元素的情况