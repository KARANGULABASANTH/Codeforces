# n=int(input())
# li=list(map(int,input().split()))
# i=0
# j=n-1
# first=0
# second=0
# count=1
# while(i<=j):
#   if (count%2!=0):
#     if (li[i]<li[j]):
#       first+=li[j]
#       j-=1
#     else:
#       first+=li[i]
#       i+=1
#     count+=1
#   else:
#     if (li[i]<li[j]):
#       second+=li[j]
#       j-=1
#     else:
#       second+=li[i]
#       i+=1
#     count+=1
# li1=[first,second]
# for num in li1:
#   print(num,end=" ")