lista = []
info = {}

while True:
    info['nome'] = input("Nome: ").upper()
    while True:
        info['sexo'] = input("Sexo (M/F): ").upper()
        if info['sexo'] in 'MFmf':
            break
    info['idade'] = int(input("Idade: "))
    lista.append(info.copy())

    if input("Deseja acrescentar mais pessoas? (S/N) ") in "Nn":
        break
media=0
M = []
# acima = []
for i in range(len(lista)):
    total = i+1
    media += lista[i]['idade']
    if lista[i]['sexo']=='F':
        M.append(lista[i]['nome'])

media = media / total
# for i in range(len(lista)):
    # if lista[i]['idade']>media:
        # acima.append(lista[i]['nome'] , lista[i]['sexo'] , str(lista[i]['idade']))

print(f'A) Ao todo temos {total} pessoas cadastradas.')
print(f'B) A média de idade é de {media:.2f} anos.')
print(f'C) As mulheres cadastradas foram: {*M,}.')
print(f'Lista das pessoas que estão acima da média: ')
for i in range(len(lista)):
    if lista[i]['idade'] > media:
        print(f'nome = {lista[i]['nome']}; sexo = {lista[i]['sexo']}; idade = {lista[i]['idade']}')