l1=[1,1,2,3,3]
l2=[]
counter=0
z=len(l1)
for i in z :
    one1=l1[i]
    for j in range(len(l1)):
        if(l1[j]==one1):
            counter+=1
    if(counter>1):
        l1.remove(l1[i])
        z=z-1
    counter=0    

print(l1)