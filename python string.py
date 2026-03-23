t=input()
v=t[:-1].split()

for x in v:
    print(x)

c=0
for x in v:
    if x!=x.lower():
        c+=1
print(c)

s=""
for i in range(len(v)):
    if len(v[i])%2==0:
        s+=str(i+1)+" "
if s=="":
    print("NAV")
else:
    print(s.strip())

f=False
for i in range(len(v)-1):
    if v[i]==v[i+1]:
        f=True
print("IR" if f else "NAV")