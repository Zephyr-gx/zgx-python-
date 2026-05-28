count=0
while count < 3:
    password=input("输入密码")

    if password=="123465":
        print ("ok")
        break
    else:
        print ("no")
        count +=1
        print("你还有",3-count,"次机会")
if count ==3:
    print("账号已锁定")