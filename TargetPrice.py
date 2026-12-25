n=int(input())
for i in range (1,n+1):
    li=[]
    for j in range (1,11):
        li1=list(input())
        li.append(li1)
    score=0
    for k in range (0,10):
        for p in range (0,10):
            if (li[k][p]=='X'):
                if (k==0 or k==9 or p==0 or p==9):
                    score+=1
                elif (p==1 or p==8 or k==1 or k==8):
                    score+=2
                elif (p==2 or p==7 or k==2 or k==7):
                    score+=3
                elif (p==3 or p==6 or k==3 or k==6):
                    score+=4
                else:
                    score+=5
    print(score)