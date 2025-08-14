from random import randint
from time import sleep
info = {'Jogador 1': randint(1,6),'Jogador 2': randint(1,6),'Jogador 3': randint(1,6),'Jogador 4': randint(1,6)}
print("Valores Sorteados:")
for k, v in info.items():
    print(f'   O {k} tirou {v}')
    sleep(1)
ranking = {}
for i in range(6):
    for k, v in info.items():
        if v == 6-i:
            ranking[k] = info[k]
print("Ranking dos jogadores: ")
i = 1
for k, v in ranking.items():
    print(f'   {i}º lugar: {k} com {v}')
    i+=1
    sleep(1)


