import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    input("\nPressione ENTER para voltar ao menu...")

def painel():
    limpar_tela()
    print("===== CONTROLE DE DESPESAS =====\n")
    print("1 - Cadastrar despesa")
    print("2 - Listar despesas")
    print("3 - Excluir despesa")
    print("4 - Calcular total")
    print("0 - Sair\n")

valores = []
descricao = []

while True:
    painel()
    opcao = input("Escolha uma opção: ").strip()
    print() 

    if opcao == "1":
        while True:
            try:
                valor = float(input("Informe o valor da despesa: R$ "))
                if valor <= 0:
                    print("O valor deve ser maior que zero.")
                    continue
                valores.append(valor)
                break
            except ValueError:
                print("Valor inválido. Por favor, informe um número.")

        desc = input("Informe a descrição da despesa: ").strip()
        descricao.append(desc)
        print("\nDespesa cadastrada com sucesso!")
        pausar()

    elif opcao == "2":
        print("--- LISTA DE DESPESAS ---")
        quantidade = len(valores)

        if quantidade == 0:
            print("Nenhuma despesa cadastrada.")
        else:
            for i in range(quantidade):
                print(f"Despesa {i+1}: R$ {valores[i]:.2f} - {descricao[i]}")
        
        pausar()

    elif opcao == "3":
        print("--- EXCLUIR DESPESA ---")
        quantidade = len(valores)

        if quantidade == 0:
            print("Não há despesas cadastradas para excluir.")
            pausar()
            continue # Volta direto para o início do menu principal

        for i in range(quantidade):
            print(f"Despesa {i+1}: R$ {valores[i]:.2f} - {descricao[i]}")

        while True:
            try:
                indice = int(input("\nInforme o número da despesa que deseja excluir (ou 0 para cancelar): ")) - 1
                
                if indice == -1: # Usuário digitou 0
                    print("Operação cancelada.")
                    break
                    
                if 0 <= indice < quantidade:
                    removido_desc = descricao.pop(indice)
                    removido_val = valores.pop(indice)
                    print(f"\nDespesa '{removido_desc}' (R$ {removido_val:.2f}) excluída com sucesso!")
                    break
                else:
                    print(f"Índice inválido. Escolha um número entre 1 e {quantidade}.")
            
            except ValueError:
                print("Entrada inválida. Digite apenas números inteiros.")
        
        pausar()

    elif opcao == "4":
        total = sum(valores)
        print(f"O total das despesas é: R$ {total:.2f}")
        pausar()

    elif opcao == "0":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")
        pausar()