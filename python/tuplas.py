import random as rd

banco = []

# criando o primeiro usuário: 

usuario01 = {
    'fixos': (101, 'ana_silva'),   
    'email': 'ana.silva@email.com',
    'nivel_acesso': 1                  
}

# criando o segundo usuário: 

usuario02 = {
    'fixos': (102, 'carlos_souza'),
    'email': 'carlos.souza@email.com',
    'nivel_acesso': 2                  
}

# adicionando os dois dicionários dentro da lista

banco.append(usuario01)
banco.append(usuario02)

while True:

    print("""menu:

01. adicionar novo usuário
02. consultar usuário por ID
03. listar todos os usuários
04. atualizar o e-mail
05. relatório de administradores
06. encerrar o programa

""")

    opcao = int(input("informe a sua opção: "))

    id = int(input("informe o ID do novo usuário: "))
    nome = input("informe o nome do novo usuário: ")
    email = input("informe o e-mail do novo usuário: ")
    nivel_acesso = int(input("informe o nível de acesso do novo usuário: "))

    info_fixas = (id, nome)
    banco.append({'fixos': info_fixas, 'email': email, 'nivel_acesso': nivel_acesso})

    print("valores adicionados com sucesso!")
    print(f'\nid: {banco[-1]["fixos"][0]} | nome: {banco[-1]["fixos"][1]} | e-mail: {banco[-1]["email"]} | nível de acesso: {banco[-1]["nivel_acesso"]}' )

    