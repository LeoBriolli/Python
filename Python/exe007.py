noiva=[]
noivo=[]
final=[]
ambos=[]
apenas=[]
while(True):
    convite = input()
    if(convite == 'ACABOU'):
        break
    convite = convite.split(';')
    nome = convite[0]
    quem = convite[1]
    if(quem == 'noivo'):
        if(nome not in noivo):
            noivo.append(nome)
        if(nome not in final):
            final.append(nome)
    else:
        if(nome not in noiva):
            noiva.append(nome)
        if(nome not in final):
            final.append(nome)
for i in range(len(final)):
    if(final[i] not in noivo or final[i] not in noiva):
        apenas.append(final[i])
    if(final[i] in noivo and final[i] in noiva):
        noiva.remove(final[i])
        noivo.remove(final[i])
        ambos.append(final[i])
apenas.sort()
ambos.sort()
noiva.sort()
noivo.sort()
final.sort()
print("--------------------\nLISTA FINAL\n--------------------")
if(len(final) != 0):
    for i in range(len(final)):
        print(final[i])
print('*')
print("--------------------\nAPENAS NOIVA\n--------------------")
if(len(noiva) != 0):
    for i in range(len(noiva)):
        print(noiva[i])
print('*')
print("--------------------\nAPENAS NOIVO\n--------------------")
if(len(noivo) != 0):
    for i in range(len(noivo)):
        print(noivo[i])
print('*')
print("--------------------\nPOR AMBOS\n--------------------")
if(len(ambos) != 0):
    for i in range(len(ambos)):
        print(ambos[i])
print('*')
print("--------------------\nPOR APENAS UM DELES\n--------------------")
if(len(apenas) != 0):
    for i in range(len(apenas)):
        print(apenas[i])