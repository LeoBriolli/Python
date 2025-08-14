from datetime import datetime
info = dict()
info['nome'] = input("Nome:")
nasc = int(input("Ano de Nascimento: ")) 
info['idade'] = datetime.now().year - nasc
info['carteira'] = int(input("Carteira de Trabalho (0 não tem)?: "))
if info['carteira']:
    info['contrato'] = int(input("Ano de contratação: "))
    info['salario'] = float(input("Salário: R$ "))
    info['aposentadoria'] = info['contrato'] - nasc + 35
    
print("=-" * 30)

for k, v in info.items():
    print(f'{k} = {v}')