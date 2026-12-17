# n=int(input())
# for i in range (1,n+1):
#     li=list(map(int,input().split()))
#     li1=list(map(int,input().split()))
#     count=0
#     li2=[]
#     for j in range (1,li[1]+1):
#             if j not in li1:
#                 count+=1
#             else:
#                 li2.append(count+1)
#                 count=0
#     # print(li2)
#     for p in reversed(range(0,li[1]+1)):
#             if p not in li1:
#                 count+=1
#             else:
#                 li2.append(count)
#                 count=0
#     # print(li2)
#     print(max(li2))