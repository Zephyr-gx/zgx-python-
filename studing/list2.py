scores = [88,92,75,60,99]
total=0
for score in scores:
    total+=score
print(total)


scores = [88,92,75,60,99]
count=0

for score in scores:
    if score>=80:
        count+=1
print (count)

averrage=total/len(scores)
# len() 万能计数器
print("平均分为",averrage)