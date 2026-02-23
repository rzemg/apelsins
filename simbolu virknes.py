teikums = input("Ievadi teikumu: ")

if teikums[-1] == "?":
    print("Jautājuma teikums")
elif teikums[-1] == "!":
    print("Rosinājuma teikums")
else:
    print("Stāstījuma teikums")

vardi = teikums.split(" ")

print("Vārdu skaits:", len(vardi))

print("Vārdu pēdējie burti:")
for vards in vardi:
    print(vards[-1])

print("Vārdu garumi:")
for vards in vardi:
    print(len(vards))