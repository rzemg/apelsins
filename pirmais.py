teikums=input()
teikums=teikums[:-1]
vardi=teikums.split()

for vards in vardi:
    print(vards)

drukatie=0
for vards in vardi:
    for i in range(len(vards)):
        if vards[i]>='A' and vards[i]<='Z':
            drukatie+=1
            break

print(drukatie)

for vards in vardi:
    if len(vards)%2==0:
        print(vards, end=" ")