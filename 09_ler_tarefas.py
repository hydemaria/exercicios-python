# 09 - Leitura de Dados de Arquivo Texto (.txt)

print("📖 --- LISTA DE TAREFAS REGISTRADAS --- 📖\n")

# Abertura do arquivo no modo 'r' (Read / Ler)
with open("lista_de_tarefas.txt", "r") as arquivo:
    conteudo = arquivo.read()

# Exibe todo o conteúdo lido do arquivo
print(conteudo)