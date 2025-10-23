def idade(ano_nascimento, ano_atual):
    return ano_atual - ano_nascimento

ano_nascimento = int(input('Digite o ano do seu nascimento: '))
ano_atual = int(input('Digite o ano atual: '))

print(idade(ano_nascimento,ano_atual))