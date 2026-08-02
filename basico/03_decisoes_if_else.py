# 03 - Tomada de Decisão com if, elif e else

# Recebendo a quantidade de dias para uma entrega
dias_restantes = input("Quantos dias faltam para a entrega do projeto? ")
dias_restantes = int(dias_restantes)  # Converte texto para número inteiro

# Lógica de verificação
if dias_restantes == 0:
    print("🚨 O prazo encerra HOJE! Faça a entrega final.")
elif dias_restantes <= 3:
    print(f"⏳ Atenção! Faltam apenas {dias_restantes} dias para a entrega.")
else:
    print(f"🗓️ Faltam {dias_restantes} dias. Siga o planejamento de execução.")