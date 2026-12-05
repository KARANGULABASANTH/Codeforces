# n=int(input())
# di={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8,'i':9,'j':10,'k':11,'l':12,'m':13,'n':14,'o':15,'p':16,'q':17,'r':18,
#     's':19,'t':20,'u':21,'v':22,'w':23,'x':24,'y':25,'z':26}
# li=[]
# count=0
# for i in range (1,n+1):
#     s=input()
#     li.append(s)
# for i in range (0,n):
#     s=li[i]
#     li1=list(s)
#     li1.sort()
#     if (len(li1)==len(set(li1))):
#         score=di[li1[0]]
#         for i in range (1,len(li1)):
#             if (di[li1[i]]-score==1):
#                 score=di[li1[i]]
#                 # print("Hi")
#                 continue
#             else:
#                 count+=1
#                 break
#         if (count==0):
#             print("Yes")
#         else:
#             print("No")
#         count=0
#     else:
#         print("No")