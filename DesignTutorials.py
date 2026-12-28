import random
n=int(input())
if (n>=100000 and ((n//2)%2==0 or (n//2)%3==0)):
    print(f"{n//2} {n-(n//2)}")
else:
    while (True):
        a=random.randint(2,n+1)
        b=random.randint(2,n+1)
        if ((a%2==0 or a%3==0) and (b%2==0 or b%3==0) and (a!=3 and a!=2 and b!=3 and b!=2)):
            if (a+b==n):
                print(f"{a} {b}")
                break