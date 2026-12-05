n=int(input())
s=input()
di={'A':0,'D':0}
for letter in s:
    di[letter]+=1
di1={value:key for (key,value) in di.items()}
value=[value for (key,value) in di.items()]
s=set(value)
if (len(s)==1):
    print("Friendship")
else:
    m=max(value)
# print(di1[m])
    if (di1[m]=='A'):
        print("Anton")
    else:
        print("Danik")