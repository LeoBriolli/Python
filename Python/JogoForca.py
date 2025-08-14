from random import randint
import unicodedata

def ler_arquivo(caminho):
    dados = []
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        entrada = {}
        for linha in arquivo:
            linha = linha.strip()
            if linha.startswith('P:'):
                if entrada:
                    dados.append(entrada)
                entrada = {
                    'palavra': linha[2:].strip().upper(),
                    'dicas': []
                }
            elif linha.startswith('D:'):
                if entrada:
                    entrada['dicas'].append(linha[2:].strip())
        if entrada:
            dados.append(entrada)
    return dados

def escolherPalavra(dados, memoria):
    while True:
        randomNum = randint(0,99)
        if randomNum not in memoria:
            memoria.append(randomNum)
            palavra = dados[randomNum]
            return palavra, memoria
        if len(memoria) >= 100:
            return "Fim", memoria

def exibirPalavra(palavra, acerto):
    mascara=""
    for i in range(len(palavra)):    
        if palavra[i] in [':', ' ', '-'] or palavra[i].isnumeric():
            mascara+=(palavra[i])
        elif remover_acentos(palavra[i]) in acerto:
            mascara+=(palavra[i])
        else:
            mascara+=("_")
    print(mascara)
    if(mascara == palavra):
        return True
    else:
        return False

def exibirDicas(dicas, dicasMemoria):
    while True:
        randomNum = randint(0,len(dicas)-1)
        if dicas[randomNum] not in dicasMemoria:
            dicasMemoria.append(dicas[randomNum])          
            break
        if len(dicasMemoria) >= len(dicas):           
            return dicasMemoria
    if len(dicasMemoria) >= len(dicas):
        dicasMemoria.append(f'{"-=-"*7} Acabaram as dicas! {"-=-"*7}')
    return dicasMemoria

def remover_acentos(char):
    return unicodedata.normalize('NFD', char).encode('ascii', 'ignore').decode('utf-8')

def verificaInput(palavra, palpite):
    for i, letra in enumerate(palavra):
        if remover_acentos(palpite) == remover_acentos(letra):
            return True
    return False

def desenho(chance):
    match chance:
        case 5:
            print("  O  ")
        case 4:
            print("  O  ")
            print("  |  ")
        case 3:
            print("  O  ")
            print("  |\\ ")
        case 2:
            print("  O  ")
            print(" /|\\ ")
        case 1:
            print("  O  ")
            print(" /|\\ ")
            print(" /   ")
        case 0:
            print("  O  ")
            print(" /|\\ ")
            print(" / \\ ")

def jogo(dados):
    continuar = True
    memoria = []
    while len(memoria) < len(dados) and continuar:
        dicasMemoria=[]
        acerto = []
        erro = []
        chance = 6
        palavra, memoria = escolherPalavra(dados, memoria)
        print("\n"*20)
        dicasMemoria = exibirDicas(palavra["dicas"], dicasMemoria)
        while True:
            for i in dicasMemoria:
                print(i)
            print('\n')
            print(*erro)
            desenho(chance)
            print('\n')
            if(exibirPalavra(palavra["palavra"], acerto)):
                print("\n"*20)
                print("Você acertou a palavra/frase '",palavra['palavra'],"', parábens! Deseja continuar jogando?")
                break   
            print('\n')       
            palpite = input().strip().upper()
            chance-=1
            if(len(palpite)==1 and verificaInput(palavra["palavra"], palpite)):
                acerto.append(palpite)
                chance+=1
            elif(len(palpite)==1):
                erro.append(palpite)
            if palpite == remover_acentos(palavra["palavra"]):
                print("\n"*20)
                print("Você acertou a palavra/frase '",palavra['palavra'],"', parábens! Deseja continuar jogando?")
                chance+=1
                break
            if palpite == "DICA":
                if len(dicasMemoria) > len(palavra["dicas"]):                   
                   chance+=1
                dicasMemoria = exibirDicas(palavra["dicas"], dicasMemoria)               
            if chance <= 0:
                desenho(chance)
                print("Acabaram as vidas")
                print("A palavra era", palavra['palavra'])  
                break             
        print('[1] Sim')
        print('[2] Não')
        resp=input("Deseja continuar jogando?")
        if(resp == '1'):
            print("\n"*20)
            continuar = True
        else:
            break
        
jogo(ler_arquivo('jogo.txt'))