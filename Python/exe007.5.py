lista = []
noiva = set()
noivo = set()
while (True):
    convite = input()
    if(convite == 'ACABOU'):
        break
    convite = convite.split(';')
    if(convite[1] == 'noivo'):
        noivo.add(convite[0])
    else:
        noiva.add(convite[0])

print("--------------------\nLISTA FINAL\n--------------------")
for i in sorted(noivo|noiva):
    print(i)
print('*')
print("--------------------\nAPENAS NOIVA\n--------------------")
for i in sorted(noiva-noivo):
    print(i)
print('*')
print("--------------------\nAPENAS NOIVO\n--------------------")
for i in sorted(noivo-noiva):
    print(i)
print('*')
print("--------------------\nPOR AMBOS\n--------------------")
for i in sorted(noivo&noiva):
    print(i)
print('*')
print("--------------------\nPOR APENAS UM DELES\n--------------------")
for i in sorted(noivo^noiva):
    print(i)    