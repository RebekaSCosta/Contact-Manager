import json
import os

def carregar_dados(caminho):
    if os.path.exists(caminho):
        with open(caminho, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}
            
def salvar_dados(dados, caminho):
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
        
def cadastrar_usuario():
    usuarios = carregar_dados('usuarios.json')
    usuario = input("Novo usuário: ")
    if usuario in usuarios:
        print("Usuário já existe.")
        return False
    senha = input("Nova senha: ")
    usuarios[usuario] = senha
    salvar_dados(usuarios, 'usuarios.json')
    print("Usuário cadastrado com sucesso!")
    return True
    
def login():
    usuarios = carregar_dados('usuarios.json')
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if usuarios.get(usuario) == senha:
        print("Login realizado com sucesso!\n")
        return True
    else:
        print("Usuário ou senha inválidos.\n")
        return False
        
def adicionar_contato(agenda):
    nome = input("Nome: ")
    if nome in agenda:
        print("Contato já existe.")
        return
        
    idade = int(input("Idade: "))
    telefone = input("Telefone: ")
    email = input("Email: ")
    renda = float(input("Renda: "))
    estado = input("Estado (UF): ").upper()
    
    agenda[nome]={
        "idade":idade,
        "telefone":telefone,
        "email":email,
        "renda":renda,
        "estado":estado
    }
    print("Contato adicionado com sucesso!")
        
def exibir_contatos(agenda):
    if not agenda:
        print("Nenhum contato na agenda.")
        return
    
    for nome, dados in agenda.items():
        print(f"Nome: {nome} | Telefone: {dados['telefone']} | Email: {dados['email']}")
            
def buscar_contato(agenda):
    nome = input("Digite o nome do contato: ")
    contato = agenda.get(nome)
    if contato:
        print(f"Nome: {nome}")
        for chave, valor in contato.items():
            print(f"{chave.capitalize()}: {valor}")
    else:
        print("Contato não encontrado.")
            
def remover_contato(agenda):
    nome = input("Nome do contato para remover: ")
    if nome in agenda:
        del agenda[nome]
        print("Contato removido.")
    else:
        print("Contato não encontrado.")
        
def corrigir_contato(agenda):
    nome = input("Nome do contato a corrigir: ")
    if nome not in agenda:
        print("Contato não encontrado.")
        return
    
    campo = input("Qual campo deseja alterar (idade, telefone, email, renda, estado)? ").lower()
    if campo in agenda[nome]:
        novo_valor = input(f"Novo valor para {campo}: ")
        if campo == "idade":
            novo_valor = int(novo_valor)
        elif campo == "renda":
            novo_valor = float(novo_valor)
        elif campo == "estado":
            novo_valor = novo_valor.upper()
        agenda[nome][campo] = novo_valor
        print("Contato atualizado.")
    else:
        print("Campo inválido.")
                
def mostrar_qtd_contatos(agenda):
    print(f"Quantidade de contatos:{len(agenda)}")
    
def mostrar_media_idade(agenda):
    if not agenda:
        print("Nenhum contato.")
        return
    
    media = sum(contato["idade"]for contato in agenda.values()) / len(agenda)
    print(f"Média de idade: {media:.2f}")
        
def contatos_por_estado(agenda):
    estados = {}
    for contato in agenda.values():
        estado = contato["estado"]
        estados[estado] = estados.get(estado, 0) + 1
   
    for estado, qtd in estados.items():
        print(f"{estado}: {qtd} contato(s)")
            
def menu(agenda):
    while True:
        print("\nMenu:")
        print("1 - Adicionar contato")
        print("2 - Exibir contatos")
        print("3 - Buscar contato")
        print("4 - Remover contato")
        print("5 - Corrigir contato")
        print("6 - Mostrar quantidade de contatos")
        print("7 - Mostrar média de idade")
        print("8 - Mostrar contatos por estado")
        print("9 - Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            adicionar_contato(agenda)
        elif opcao == "2":
            exibir_contatos(agenda)
        elif opcao == "3":
            buscar_contato(agenda)
        elif opcao == "4":
            remover_contato(agenda)
        elif opcao == "5":
            corrigir_contato(agenda)
        elif opcao == "6":
            mostrar_qtd_contatos(agenda)
        elif opcao == "7":
            mostrar_media_idade(agenda)
        elif opcao == "8":
            contatos_por_estado(agenda)
        elif opcao == "9":
            salvar_dados(agenda, 'agenda.json')
            print("Agenda salva. Até logo!")
            break
        else:
            print("Opção inválida.")
            
def iniciar():
    print("Bem-vindo à Agenda de Contatos")
    while True:
        escolha = input("Digite [1] para Login ou [2] para Cadastrar novo usuário: ")
        if escolha == "1" and login():
            break
        elif escolha == "2":
            cadastrar_usuario()
        else:
            print("Tente novamente.")
            
    agenda = carregar_dados('agenda.json')
    menu(agenda)
    
if __name__=="__main__":
    iniciar()
