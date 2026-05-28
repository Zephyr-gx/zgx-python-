count=0
for i in range (1,101):
    if i %3==0 and i %5!=0:
        count = count +1  
# 求和=count+i 统计数量=count+1 
print (count)


count =0
for i in range (0,101):
    if i %2==0:
        count=count+1
print (count)


count=0
for i in range (1,101):
    if i%7==0:
        count=count+1
print(count)

# (1,100)是1-99 （101）是0-100

count=0 
total=0
for i in range (1,101):
    if i %6==0:
        count=count+1
        total+=i
print(count)
print(total)