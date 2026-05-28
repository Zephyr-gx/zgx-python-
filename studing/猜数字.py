answer=7
count=0

while True:
    guess=int(input("请输入你猜的数字"))
    count+=1

    if guess==answer:
        print ("猜到了")
        print("共输入",count,"次")
        break
    if count==5:
        print("gun")
        break

    
    elif guess>answer:
        print("猜大了")
    else:
        print("猜小了")
