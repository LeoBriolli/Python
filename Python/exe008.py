def Pascal(L, C, memoria= {}):
    if(C == 1 or L == C):
        return 1
    else:
        if(L,C) not in memoria:
            memoria[(L,C)] = Pascal(L-1, C-1)  + Pascal(L-1, C)
        return memoria[(L, C)]


N = input()
L, C = N.split()
print(Pascal(int(L),int(C)))