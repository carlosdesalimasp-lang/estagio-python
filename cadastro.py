# Lista para guardar todos os usuários
cadastros = []

while True:
    # Pedir nome
    nome = input("Digite o nome: ")
    
    # Pedir e validar idade
    while True:
        try:
            idade = int(input("Digite a idade: "))
            break  # Sai do loop se a conversão funcionar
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
    
    # Adicionar à lista
    cadastros.append(pessoa)
    print(f"\n✅ {nome} cadastrado com sucesso!\n")
    
    # Perguntar se quer continuar
    continuar = input("Cadastrar outra pessoa? (s/n): ").lower()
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
