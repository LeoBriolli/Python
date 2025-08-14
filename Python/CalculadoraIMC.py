def imc(peso, altura):
    imc = peso/(altura*altura)
    print(f'Seu IMC é {imc:.2f}, ', end="")
    if imc >= 40:
        print("Obesidade classe 3")
        return imc
    if imc >= 35:
        print("Obesidade classe 2")
        return imc
    if imc >= 30:
        print("Obesidade classe 1")
        return imc
    if imc >= 25:
        print("Pre-obesidade")
        return imc
    if imc >= 18.5:
        print("Peso Saudável")
        return imc
    if imc >= 17:
        print("Magreza grau 1")
        return imc
    if imc >= 16:
        print("Magreza grau 2")
        return imc
    if imc < 16:
        print("Magreza grau 3")
        return imc

peso = float(input("Insira o peso: "))
altura = float(input("Insira a altura: "))
imc(peso,altura)
