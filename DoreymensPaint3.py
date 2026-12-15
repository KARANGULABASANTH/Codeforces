# n=int(input())
# for i in range (1,n+1):
#     m=int(input())
#     li=list(map(int,input().split()))
#     di={}
#     if (len(set(li))>2):
#         print("NO")
#     else:
#         for num in li:
#             if num in di:
#                 di[num]+=1
#             else:
#                 di[num]=1
#         if (len(set(li))==2):
#             if (abs(di[li[0]]-di[li[1]])<=2):
#                 print('YES')
#             else:
#                 print('NO')
#         else:
#             print('YES')