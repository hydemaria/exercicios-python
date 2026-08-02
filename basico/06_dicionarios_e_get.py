# 06 - Dicionários e Método .get()

# Criando um dicionário com tipos de prioridade e suas descrições
prioridades = {
    "Alta": "Resolver imediatamente (bloqueia o progresso)",
    "Media": "Planejar para executar durante a semana",
    "Baixa": "Executar quando houver tempo livre"
}

entrada = input("Digite o nível de prioridade (Alta/Media/Baixa): ").capitalize()

# Busca segura com o .get()
descricao = prioridades.get(entrada, "Nível de prioridade não cadastrado no sistema.")

print(f"A prioridade '{entrada}' significa: {descricao}")