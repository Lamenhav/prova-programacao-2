def valor_ingresso(idade,estudante):
    if idade < 12:
        return 10
    elif idade >= 12 and idade <= 17:
        return 15
    elif idade >= 18:
        if estudante:
            return 20
        else:
            return 30

idade = int(input("Digite sua idade: "))
if idade >= 18:
    estudante = str(input("É estudante? (DIGITE S OU N): "))
    if estudante == 's':
        print(valor_ingresso(idade,True))
    elif estudante == 'n':
        print(valor_ingresso(idade,False))
else:
    print(valor_ingresso(idade,True))