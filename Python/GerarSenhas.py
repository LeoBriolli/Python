from random import randint
def gerarSenha(tamanho, tipo):
    match tipo:
        case 'A':
            senha = gerarSenhaA(tamanho)
        case 'B':
            senha = gerarSenhaB(tamanho)
        case 'C':
            senha = gerarSenhaC(tamanho)
        case 'D':
            senha = gerarSenhaD(tamanho)
        case 'E':
            senha = gerarSenhaE(tamanho)
    return senha

def gerarSenhaA(tamanho):
    caracteres = ['0','1','2','3','4','5','6','7','8','9']
    senha = ""
    for i in range(tamanho):
        caracter = caracteres[randint(0, len(caracteres)-1)]
        senha+=caracter
    return senha

def gerarSenhaB(tamanho):
    caracteres = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    senha = ""
    for i in range(tamanho):
        caracter = caracteres[randint(0, len(caracteres)-1)]
        senha+=caracter
    return senha

def gerarSenhaC(tamanho):
    caracteres = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    while True:
        validaNumeric = False
        validaLetra = False
        senha = ""
        for i in range(tamanho):
            caracter = caracteres[randint(0, len(caracteres)-1)]
            senha+=caracter
        for i in senha:
            if i.isnumeric():
                validaNumeric = True
            if not i.isnumeric():
                validaLetra = True
            if validaNumeric and validaLetra:
                break  
        if validaNumeric and validaLetra:
            break        
    return senha

def gerarSenhaD(tamanho): 
    caracteres = ['0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    while True:
        validaNumeric = False
        validaUpper = False
        validaLower = False
        senha = ""
        for i in range(tamanho):
            caracter = caracteres[randint(0, len(caracteres)-1)]
            senha+=caracter
        for i in senha:
            if i.isnumeric():
                validaNumeric = True
            if i.isupper() and not i.isnumeric():
                validaUpper = True
            if not i.isupper() and not i.isnumeric():
                validaLower = True
            if validaNumeric and validaLower and validaUpper:
                break  
        if validaNumeric and validaLower and validaUpper:
            break        
    return senha

def gerarSenhaE(tamanho): 
    caracteres = ['!','#','$','%','&','*','+','-','/','@','_','0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    while True:
        validaNumeric = False
        validaUpper = False
        validaLower = False
        validaEspeciais = False
        senha = ""
        for i in range(tamanho):
            caracter = caracteres[randint(0, len(caracteres)-1)]
            senha+=caracter

        for i in senha:
            if i in caracteres[slice(0,12)]:
                validaEspeciais = True
            if i.isnumeric():
                validaNumeric = True
            if i.isupper() and not i.isnumeric():
                validaUpper = True
            if not i.isupper() and not i.isnumeric():
                validaLower = True
            if validaNumeric and validaEspeciais  and validaLower and validaUpper:
                break
        if validaNumeric and validaEspeciais and validaLower and validaUpper:
            break
        
    return senha   

print("\n"*20)
# while True:
#     tamanho = int(input("Insira o tamanho da senha (8 a 20 Caracteres) "))
#     if(8 <= tamanho <= 20):
#         break
#     print("\n"*20)
tamanho = randint(6,25)
while True:
    print("\n[A] Númerica")
    print("[B] Alfabética")
    print("[C] Alfanumérica 1")
    print("[D] Alfanumérica 2")
    print("[E] Geral")
    tipo = input("\nEscolha o tipo de senha: ").upper()
    if(tipo in ['A', 'B', 'C','D', 'E']):
        break
    else:
        print("Tipo de senha inválido")
    print("\n"*20)

senha = gerarSenha(tamanho,tipo)
print(f'Senha gerada: \n{senha}')