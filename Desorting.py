# n=int(input())
# for i in range (1,n+1):
#     m=int(input())
#     li=list(map(int,input().split()))
#     if (m>2):
#         count=0
#         li1=[]
#         j=0
#         k=1
#         while (k<m):
#             ans=li[k]-li[j]
#             if (ans<0):
#                 count=1
#                 print(0)
#                 break
#             else:
#                 li1.append(ans)
#                 k+=1
#                 j+=1
#         if (count==0):
#             ans=min(li1)
#             a=ans//2
#             print(a+1)
#     elif (m==2):
#         ans=li[1]-li[0]
#         if (ans<0):
#             print(0)
#         else:
#             a=ans//2
#             print(a+1)
#     else:
#         print(0)