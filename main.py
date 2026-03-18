import json

def carregar_usuarios():
    try:
        with open("usuarios.json", "r") as arquivo:
            return json.load(arquivo)
    except:
        return {}

def salvar_usuarios():
    with open("usuarios.json", "w") as arquivo:
        json.dump(usuarios, arquivo)

usuarios = carregar_usuarios()

def cadastrar():
    usuario = input("Digite um usuário: ")
    senha = input("Digite uma senha: ")

    if usuario in usuarios:
        print("Usuário já existe!")
    else:
        usuarios[usuario] = senha
        salvar_usuarios()
        print("Usuário cadastrado com sucesso!")

# 🔐 MENU INTERNO (NOVO)
def menu_logado(usuario):
    while True:
        print(f"\nBem-vindo, {usuario}!")
        print("1 - Ver usuário logado")
        print("2 - Logout")

        opcao = input("Escolha: ")

        if opcao == "1":
            print(f"Usuário atual: {usuario}")

        elif opcao == "2":
            print("Logout realizado!")
            break

        else:
            print("Opção inválida!")

def login():
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario in usuarios and usuarios[usuario] == senha:
        print("Login realizado com sucesso!")
        menu_logado(usuario)  # 🔥 entra no sistema
    else:
        print("Usuário ou senha incorretos!")

while True:
    print("\n1 - Cadastrar")
    print("2 - Login")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        login()

    elif opcao == "3":
        print("Saindo...")
        break