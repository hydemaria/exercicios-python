# 08 - Gravação de Dados em Arquivos de Texto (.txt)

# 1. Coleta de dados via entrada do usuário
tarefa = input("Qual nova tarefa você deseja registrar no projeto? ")

# 2. Abertura do arquivo no modo 'a' (Append / Anexar)
# O bloco 'with open' garante que o arquivo seja salvo e fechado com segurança
with open("lista_de_tarefas.txt", "a") as arquivo:
    # Escreve a tarefa e adiciona a quebra de linha (\n)
    arquivo.write(f"📌 [PENDENTE] {tarefa}\n")

# 3. Confirmação
print("✅ Tarefa registrada e salva no arquivo 'lista_de_tarefas.txt' com sucesso!")