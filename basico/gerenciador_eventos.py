# 📊 GESTOR DE PROJETOS E TAREFAS

print("========================================")
print("💻 BEM-VINDO AO GESTOR DE PROJETOS 💻")
print("========================================\n")

# Dicionário de setores do projeto
setores = {
    "Desenvolvimento": "Criação de funcionalidades e escrita de código",
    "Design": "Prototipagem de interfaces e experiência do usuário",
    "Testes": "Garantia de qualidade e correção de bugs"
}

# Coleta de dados
nome_responsavel = input("Qual o seu nome? ")
nome_projeto = input("Qual o nome do projeto? ")
dias_prazo = int(input("Quantos dias restam para a entrega? "))

# Validação do prazo
print("\n----------------------------------------")
if dias_prazo == 0:
    print(f"🚨 Atenção, {nome_responsavel}! O projeto '{nome_projeto}' deve ser entregue hoje!")
elif dias_prazo <= 3:
    print(f"⏳ {nome_responsavel}, faltam apenas {dias_prazo} dias para entregar '{nome_projeto}'.")
else:
    print(f"🗓️ {nome_responsavel}, faltam {dias_prazo} dias para o prazo final de '{nome_projeto}'.")
print("----------------------------------------\n")

# Consulta de setor
setor_digitado = input("Digite o setor responsável (Desenvolvimento/Design/Testes): ").capitalize()
descricao_setor = setores.get(setor_digitado, "Setor não localizado no sistema.")

print(f"📌 Função do setor '{setor_digitado}': {descricao_setor}\n")

# Checklist do projeto
checklist = ["Validar requisitos", "Executar testes", "Subir código para o GitHub"]
print("📋 Checklist de validação final:")
for item in checklist:
    print(f"  [ ] {item}")

print("\n✅ Processo concluído com sucesso!")