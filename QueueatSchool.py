#     266B
# li=list(map(int,input().split()))
# q=list(map(str,input()))
# for i in range (0,li[1]):
#     t=0
#     while (t<len(q)):
#         count=0
#         if (q[t]=='B'):
#             if t!=len(q)-1:
#                 if (q[t+1]=='G'):
#                     z=q[t]
#                     q[t]=q[t+1]
#                     q[t+1]=z
#                     t+=2
#                     count=1
#         if (count==0):
#             t+=1
#     # print(q)
# for g in q:
#     print(g,end="")