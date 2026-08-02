# 07 - Menu Interativo com laço while

opcao = ""

while opcao != "3":
    print("\n🖥️ --- SISTEMA DE GESTÃO DE ESTUDOS ---")
    print("1 - Consultar próxima aula")
    print("2 - Ver lista de tópicos aprendidos")
    print("3 - Sair do sistema")
    
    opcao = input("Escolha uma opção (1, 2 ou 3): ")

    if opcao == "1":
        print("📖 Próxima aula: Manipulação de Arquivos e Funções em Python.")
    elif opcao == "2":
        print("✅ Tópicos aprendidos: Variáveis, Condicionais, Listas, Dicionários e Loops.")
    elif opcao == "3":
        print("👋 Saindo do sistema. Bom trabalho nos estudos!")
    else:
        print("❓ Opção inválida! Tente novamente.")