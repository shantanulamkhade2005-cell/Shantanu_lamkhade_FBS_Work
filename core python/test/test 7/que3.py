# li=[]
# for i in range(1,51):
#     li.append(i)
# print(li)
li=[i for i in range(1,51)]
res=[i for i in li if i % 2 == 0]
print(res)