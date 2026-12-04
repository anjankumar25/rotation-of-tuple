a=(10,20,30,40,50,80)
b=()
k = 2
h=len(a)-k
for i in range(h,len(a)):
    b+=(a[i],)
    
for i in range(h):
    b+=(a[i],)
print(b)