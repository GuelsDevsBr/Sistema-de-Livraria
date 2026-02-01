import time
import hashlib
bloqueio = {}

def cadastrar_usuario():
    
    N = input("Digite seu nome:")
    if len(N) <6:
        print(" Seu usuário deve ter pelo menos 6 digitos!") 
        print("Voltando para o menu...")
        time.sleep(2)
        return
    E = input("Digite seu email:")
    if not "@gmail.com" in E:
        print("Seu email deve contar [@gmail.com]")
        print("Voltando para o menu...")
        time.sleep(2)
        return

    with open("data/usuarios.txt", "r") as a:
        for linha in a:
            email_salvo = linha.split(",")[1].replace("Email: ", "").strip().lower()
            if email_salvo == E.lower():
                print("Email já cadastrado.")
                time.sleep(2)
                return
            
            
    S = input("Digite sua senha:")
    if len(S) <6:
        print("Sua senha deve ter pelo menos 6 digitos!")
        print("Voltando para o menu...")
        time.sleep(2)
        return
    hash_s = hashlib.sha256(S.encode()).hexdigest()
    
    banco_de_dados(N, E, hash_s)

def logar():
    global bloqueio

    login_E = input("Digite seu email que foi cadastrado: ").strip().lower()
    if "@gmail.com" not in login_E:
        print("Seu email deve conter @gmail.com")
        return

    if login_E in bloqueio:
        tempo_restante = bloqueio[login_E] - time.time()
        if tempo_restante > 0:
            print(f"Conta bloqueada. Tente novamente em {int(tempo_restante)} segundos.")
            return
        else:
            del bloqueio[login_E] 

    encontrado = False
    with open("data/senhas.txt", "r") as b:
        for linha in b:
            linha = linha.strip()
            email_salvo = linha.split(",")[0].replace("Email: ", "").strip().lower()
            if email_salvo == login_E:
                encontrado = True
                hash_salvo = linha.split(",")[1].replace("Senha: ", "").strip()
                break

    if not encontrado:
        print("Email não encontrado!")
        return

    tentativas = 0
    while tentativas < 3:
        login_S = input("Digite sua senha: ").strip()
        if len(login_S) < 6:
            print("Senha deve ter pelo menos 6 dígitos!")
            continue

        hash_login = hashlib.sha256(login_S.encode()).hexdigest()
        if hash_login == hash_salvo:
            print("Login realizado com sucesso!")
            return
        else:
            tentativas += 1
            print(f"Senha incorreta! Tentativas restantes: {3 - tentativas}")

    bloqueio[login_E] = time.time() + 30
    print("Conta bloqueada por 30 segundos devido a excesso de tentativas!")

    
def banco_de_dados(N, E, hash_s):
    
    with open("data/usuarios.txt", "a") as arquivo:
        arquivo.write(f"Nome: {N}, Email: {E}\n")
        
    with open("data/senhas.txt", "a") as senhas:
        senhas.write(f"Email: {E}, Senha: {hash_s}\n")
        

def listar_usuarios():
    
    with open("data/usuarios.txt", "r") as a:
        for linhas in a:   
            print(linhas.strip())
            


def buscar_usuario():
    
    Nome = input("Digite o usuario que está procurando:").strip()
    
    with open("data/usuarios.txt", "r") as a:
        encontrado = False
        
        for usuarios in a:
            linha = usuarios.strip()
            parte_nome = linha.split(",")[0]  
            nome_salvo = parte_nome.replace("Nome: ", "").strip()
            if Nome.lower() == nome_salvo.lower():
                print("Usuário encontrado:", linha)
                encontrado = True
                break
                
        if not encontrado:
            print("Usuário não encontrado ou não cadastrado.")

while True:
    
    
    print("_____________Menu de Cadastro______________")
    
    print("Digite 1 se desejar registrar.")
    print("Digite 2 se deseja fazer login.")
    print("Digite 3 se deseja buscar um usuário.")
    print("Digite 4 se deseja listar os usuários.")
    print("Digite 5 se deseja sair.")
    
    
    escolher = int(input("Digite:"))
    
    if escolher == 1:
        cadastrar_usuario()
    elif escolher == 2:
        logar()
    elif escolher == 3:
        buscar_usuario()
    elif escolher == 4:
        listar_usuarios()
    elif escolher == 5:
        print("Saindo...")
        time.sleep(2)
        break
    else:
        print("Opção invalida.")
        time.sleep(2)
        continue