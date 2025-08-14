while True:
    N = int(input())
    if(1 <= N <= 200):
        break
canal = [] 
inscritos = []
money = []
premium = []
bonus = []
for i in range(N):
    dados = input().split(';')
    canal.append(dados[0])
    inscritos.append(dados[1])
    money.append(dados[2])
    premium.append(dados[3])
X = float(input())
Y = float(input())

for i in range(N):
    if(premium[i] == 'sim'):
        bonus.append(float((int(inscritos[i])//1000) * X + float(money[i])))
    else:
        bonus.append(float((int(inscritos[i])//1000) * Y + float(money[i])))

print(f'{5*"-"}\nBÔNUS\n{5*"-"}')
for i in range(N):
    print(f'{canal[i]}: R$ {bonus[i]:.2f}')