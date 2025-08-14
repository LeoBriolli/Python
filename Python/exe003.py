info= {}
lista = []
info['nome'] = input("Nome do jogador: ")
n = int(input(f'Quantas partidas {info['nome']} jogou? '))

for i in range(1,n+1):
     lista.append(int(input(f'Quantos gols na partida {i}?')))
info['gols'] = lista
info['total'] = sum(lista)
print('=-' * 30)
print(info)
print('=-' * 30)
for k, v in info.items():
    print(f'{k} = {v}')

print('=-' * 30)

print(f'O jogador jogou {n} partidas.')

for i, v in enumerate(info['gols']):
    print(f'=> Na partida {i+1}, fez {v} gols.')
    n+=1
print(info['total'])
print('=-' * 30)