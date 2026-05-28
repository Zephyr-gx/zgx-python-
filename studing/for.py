total=0
for i in range(1,110):
    total=total+i
print(total)
# for total、
# range（100）=1-99



print(sum(range(1,100)))
# 一行流 sum函数



for i in range(1,21):
    if i % 2==0:
        print(i)
# % 叫做取模运算符，它的作用是计算两个数相除后的余数。

total=0
for i in range(1,20):
    if i%3!=1:
        total=total+i
print(total)


total=0
for i in range (1,100):
    if i%3==0 and i%5!=0:
        total=total+i
print(total)
# 1 到 99 之间，能被 3 整除，但不能被 5 整除的数的总和。

