def validacao(email):
    if(len(email)) <= 8:
        print('Email deve possuir mais de 8 caracteres!')
    
    elif '@' not in email:
        print('Porfavor digite um email valido!')

    else:
        print('Email valido!')
    

email = str(input('Digite seu email: '))

validacao(email)
        