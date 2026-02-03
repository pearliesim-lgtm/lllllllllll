Lst=[10,23,42,4,8,45]
print("List:",Lst)
sum=0
for i in Lst:
    sum=sum+i

print("Sum of list:",sum)
avg=sum/len(Lst)
print("Average of list:",avg)

Lst.sort()
print("smallest number:",Lst[0])
print("Largest number:",Lst[-1])
print("Sorted list:",Lst)
print("Reversed list:",Lst[::-1])
