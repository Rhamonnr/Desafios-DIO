menu = """
    ==================== MENU ====================
      [1] Depositar
      [2] Sacar
      [3] Extrato
      [0] Sair
    ==============================================
    => """

saldo = 0
limite_por_saque = 500
extrato = "" 
numero_saques = 0
LIMITE_SAQUES_DIARIOS = 3

while True:
    opcao = input(menu)

    if opcao == "1":
        print("Opção escolhida: Depósito")
        
        valor_deposito = float(input("Informe o valor que deseja depositar: "))

        if valor_deposito > 0:
            saldo += valor_deposito
            extrato += f"Depósito: R$ {valor_deposito:.2f}\n" 
            print(f"Depósito de R$ {valor_deposito:.2f} realizado com sucesso!")
        else:
            print("Operação falhou! O valor informado é inválido. Deposite apenas valores positivos.")

    elif opcao == "2":
        print("Opção escolhida: Saque")

        valor_saque = float(input("Informe o valor que deseja sacar: "))

        excedeu_saldo = valor_saque > saldo
        excedeu_limite_por_saque = valor_saque > limite_por_saque
        excedeu_limite_diario = numero_saques >= LIMITE_SAQUES_DIARIOS

        if excedeu_saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite_por_saque:
            print(f"Operação falhou! O valor do saque excede o limite de R$ {limite_por_saque:.2f} por operação.")

        elif excedeu_limite_diario:
            print("Operação falhou! Número máximo de saques diários excedido.")

        elif valor_saque > 0:
            saldo -= valor_saque 
            extrato += f"Saque:    R$ {valor_saque:.2f}\n"
            numero_saques += 1 
            print(f"Saque de R$ {valor_saque:.2f} realizado com sucesso!")

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "3":
        print("\n==================== EXTRATO ====================")

        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo atual: R$ {saldo:.2f}")
        print("===============================================")

    elif opcao == "0":
        print("Obrigado por utilizar nosso sistema. Até logo!")
        break

    else:
        print("Opção inválida, por favor selecione a opção desejada novamente!")
