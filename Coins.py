# n=int(input())
# for i in range (1,n+1):
#     li=list(map(int,input().split()))
#     n=li[0]
#     k=li[1]
#     count=0
#     if (n%2==0 or n%k==0):
#             print("Yes")
#     else:
#         for i in range (1,n):
#             for j in range (1,n):
#                 if ((2*i)+(k*j)==n):
#                         count+=1
#                         print("Yes")
#                         break 
#             if (count>0):
#                 break
#         if (count==0):
#              print("No")