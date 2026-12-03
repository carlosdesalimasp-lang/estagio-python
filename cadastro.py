import json

# Nome do arquivo onde os dados serão salvos
ARQUIVO = "dados_usuarios.json"

def carregar_dados():
    """Carrega os dados do arquivo, se ele existir"""
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        # Se o arquivo não existir, retorna lista vazia
        return []

def salvar_dados():
    """Salva a lista de cadastros no arquivo"""
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(cadastros, f, ensure_ascii=False, indent=4)
    print("💾 Dados salvos com sucesso!")

# Carregar dados ao iniciar o programa
cadastros = carregar_dados()
print(f"✅ {len(cadastros)} usuários carregados do sistema.")

while True:
    # Pedir nome
    nome = input("\nDigite o nome: ")
    
    # Pedir e validar idade
    while True:
        try:
            idade = int(input("Digite a idade: "))
            break
        except ValueError:
            print("⚠️ Erro: por favor, digite um número válido para a idade!")
    
    # Pedir cargo
    cargo = input("Digite o cargo: ")
    
    # Criar dicionário com os dados
    pessoa = {
        "nome": nome,
        "idade": idade,
        "cargo": cargo
    }
    
    # Adicionar à lista e salvar
    cadastros.append(pessoa)
    salvar_dados()
    print(f"✅ {nome} cadastrado com sucesso!")
    
    # Perguntar se quer continuar
    continuar = input("\nCadastrar outra pessoa? (s/n): ").lower()
    if continuar != 's':
        break

# Exibir todos os cadastrados
print("\n" + "=" * 50)
print("📋 LISTA DE TODOS OS CADASTRADOS")
print("=" * 50)

for i, p in enumerate(cadastros, 1):
    print(f"{i}. Nome: {p['nome']} | Idade: {p['idade']} | Cargo: {p['cargo']}")

print("=" * 50)
print(f"📊 Total de pessoas cadastradas: {len(cadastros)}")
print("\n✅ Programa encerrado. Bom trabalho!")
