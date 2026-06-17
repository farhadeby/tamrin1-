l1=[1,1,2,3,3,3,3,5,5,5]
dict={}
count=0
max=0
for i in range(len(l1)):
    for j in range(len(l1)):
        if(l1[i]==l1[j]):
            count+=1
            
    dict[l1[i]]=count
    count=0 


sort = sorted(dict.items(), key=lambda x: x[1], reverse=True)
many=int(input("tedad vard kon"))
c=0
for i in sort:
    c=c+1
    if(c<=many):
     print(i[0],i[1])
    