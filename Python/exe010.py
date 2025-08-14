def Tringulo(qtd, index):
    if qtd == index:
        print((index)*(chr(64+index)))
        return
    else:
        print(index*(chr(64+index)))
        return Tringulo(qtd, index+1)

N = int(input())
Tringulo(N,1)

