
aluno1 = str(input('Digite o Primeiro nome: '))
aluno2 = str(input('Digite o Segundo nome: '))

lista_aluno = []

lista_aluno.append(aluno1)
lista_aluno.append(aluno2)

try:
    numero_selecionado = int(input("Digite um número para exibir o aluno selecionado: "))
    print(f"{lista_aluno[numero_selecionado-1]}")
except IndexError:   
    print("Numero Inválido")