info = {}
info['Nome'] = input("Digite o nome do Aluno: ")
info['Média'] = float(input(f'Digite a média do {info["Nome"]}: '))
if info['Média'] >= 7:
    info['Situação'] = 'Aprovado'
else:
    info['Situação'] = 'Reprovado'

for k, v in info.items():
    print(f'{k} = {v}')