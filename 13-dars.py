#2.12.2024
#mavzu:mustahkamlash
#topshiriq   judaa oson:yo'ldagi darahtlar
a = int(input("a="))
b = int(input("b="))
v = b-a
s = int(input("daraxtlar orasidagi masofa="))
r = (v//s)+1
print(r)                                               #baho:5/5

#2-topshiriq:yig'indilar soni
n = int(input("son="))
y=n//2
a =0
b= n
for x in range(y+1):
    if n+x==b:
        a+=1
    n=n-1
print(b,a)                                            #baho:5/5