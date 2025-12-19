menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[u] Criar Usuário
[c] Criar Conta Corrente
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

AGENCIA = "0001"
usuarios = []
contas = []


def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato, numero_saques


def deposito(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato


def visualizar_historico(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário: ")
    cpf = ''.join(filter(str.isdigit, cpf))

    usuario = None
    # Busca o usuário pelo CPF
    for u in usuarios:
        if u["cpf"] == cpf:
            usuario = u  # 'usuario' só é criada AQUI
            break

    if usuario:
        conta = {
            "agencia": agencia,
            "numero_conta": numero_conta,
            "usuario": usuario
        }
        print("\n=========== CONTA CRIADA COM SUCESSO ===========")
        print(f"Agência: {agencia}")
        print(f"Número da Conta: {numero_conta}")
        print(f"Titular: {usuario['nome']}")
        print("=================================================\n")
        return conta

    print("\nErro! Usuário não encontrado. Crie um usuário primeiro.")
    return None


def criar_usuario(usuarios):
    nome = input("Nome: ")
    data_nascimento = input("Data em que nasceu (DD/MM/YYYY): ")

    # Filtra apenas numeros da data
    data_nascimento = ''.join(filter(str.isdigit, data_nascimento))

    cpf = input("CPF: ")

    # Filtra apenas numeros do CPF
    cpf = ''.join(filter(str.isdigit, cpf))

    # Verifica se o CPF já existe
    for u in usuarios:
        if u["cpf"] == cpf:
            print("Erro! CPF já cadastrado.")
            return

    logradouro = input("Logradouro: ")
    numero = input("Numero: ")
    bairro = input("Bairro: ")
    cidade = input("Cidade: ")
    sigla_estado = input("Sigla do seu estado: ")

    # formata o logradouro
    endereco = f"{logradouro}, {numero} - {bairro} - {cidade}/{sigla_estado}"

    usuario = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf,
        "endereco": endereco,
    }

    usuarios.append(usuario)

    # Printa os dados do usuário criado
    print("\n=========== USUÁRIO CRIADO COM SUCESSO ===========")
    print(f"Nome: {nome}")
    print(f"Data de Nascimento: {data_nascimento}")
    print(f"CPF: {cpf}")
    print(f"Endereço: {endereco}")
    print("==================================================\n")


while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))

        saldo, extrato = deposito(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        saldo, extrato, numero_saques = saque(saldo=saldo, valor=valor,
                                              extrato=extrato, limite=limite,
                                              numero_saques=numero_saques, limite_saques=LIMITE_SAQUES)

    elif opcao == "e":
        visualizar_historico(saldo, extrato=extrato)

    elif opcao == "u":
        criar_usuario(usuarios)

    elif opcao == "c":
        numero_conta = len(contas) + 1
        conta = criar_conta(AGENCIA, numero_conta, usuarios)

        if conta:
            contas.append(conta)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
