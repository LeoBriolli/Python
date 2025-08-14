def par(num):
    if num == 0:
        return True
    elif num == 1:
        return False
    else:
        return par(num-2)
    
N = int(input())
print('numero par' if par(N) else 'numero nao par')
