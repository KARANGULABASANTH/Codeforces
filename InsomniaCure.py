k=int(input())
l=int(input())
m=int(input())
n=int(input())
d=int(input())
count=0

for i in range (1,d+1):
    if (i%k==0):
        continue
        # count+=1
    elif (i%l==0):
        continue 
        # count+=1
    elif (i%m==0):
        continue 
    elif (i%n==0):
        continue
    else:
        count+=1
print(d-count)