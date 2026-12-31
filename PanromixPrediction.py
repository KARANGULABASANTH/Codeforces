# def isPrime(n):
#     count=0
#     for i in range (1,n+1):
#         if n%i==0:
#             count+=1
#     if (count==2):
#         return "Yes"
#     else:
#         return "No"
# li=list(map(int,input().split()))
# count=0
# for i in range (li[0]+1,li[1]+1):
#     a=isPrime(i)
#     if (a=="Yes"):
#         if i!=li[1]:
#             print("NO")
#             count=1
#             break
#         elif i==li[1]:
#             print("YES")
#             count=1
#             break
# if (count==0):
#     print("NO")