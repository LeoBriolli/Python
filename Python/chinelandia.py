caminho="Python/chinelandia - testes/1_in.txt"

with open(caminho, 'r', encoding='utf-8') as arquivo:
    E = []
    D = []
    N = int(arquivo.readline().strip())
    for i in range(N):
        linha = arquivo.readline().strip().split()        
        E.append(int(linha[0]))
        D.append(int(linha[1]))

auxE = set(sorted(E))
auxE = [items for items in auxE]
auxD = set(sorted(D))
auxD = [items for items in auxD]
for i in range(len(auxD)):
    if(E.count(auxE[i]) > 1):
        print(auxE[i] ,"E", E.count(auxE[i])-1)
    if(D.count(auxD[i]) > 1):
        print(auxD[i] ,"D", D.count(auxD[i])-1)