s = "MCMXCIV"
listaR = ['I', 'V', 'X', 'L', 'C', 'D', 'M']
lista  = [1, 5, 10, 50, 100, 500, 1000]
total = 0
i = 0
repetidos = []
while i < len(s):
    if i  not in repetidos:
        proxValor = 0
        valor = lista[listaR.index(s[i])]
        if(i < len(s) - 1):
            proxValor = lista[listaR.index(s[i+1])]
        aux = 0
        o = i + 1
        while proxValor > valor:
            repetidos.append(o)
            o += 1
            aux += valor
            valor = proxValor
            if(o < len(s) - 1):
                proxValor = lista[listaR.index(s[o])]
        valor -= aux
        total += valor
    i+=1

print(s , '=' , total)