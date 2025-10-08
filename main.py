# Entrega desafio: https://web.dio.me/lab/otimizando-o-sistema-bancario-com-funcoes-python/learning/undefined

# Código Resolvido: https://github.com/digitalinnovationone/trilha-python-dio/blob/main/01%20-%20Estrutura%20de%20dados/desafio.py

# Resolver questão de exibir novo usuário criado.


import textwrap
import os
from time import sleep


def menu():
    menu = f"""\n
    ================ MENU ================
    [1]\tDepositar
    [2]\tSacar
    [3]\tExtrato
    [4]\tNova conta
    [5]\tListar contas
    [6]\tNovo usuário
    {"=" * 40}
    [99]\tLimprar tela
    [0]\tSair
    {"=" * 40}

    Selecione uma opção => """
    print('')
    return input(textwrap.dedent(menu))


def submenu():
    submenu = '''\n
    [1]\tVerificar saldo
    [2]\tExibir extrato

    Selecione uma opção (Pressiona ENTER para retornar) => '''
    print('')
    return input(textwrap.dedent(submenu))


# Função que realiza depósito nas contas
def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f'Depósito:\tR$ {valor:.2f}\n'
        print(f'\n => Depósito no valor de R$ {valor:.2f} realizado com sucesso')
    else:
        print('Erro ao realizar depósito. Verifique as informações e tente novamente')

    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    # Verifica se excedua algum dos limites
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    # Valor saque maior que saldo
    if excedeu_saldo:
        print('Erro ao realizar Saque (Saldo insuficiente para realizar operação)')
        sleep(2)
    elif excedeu_limite:
        print('Erro ao realizar Saque (Excede limite de saques)')
        sleep(2)
    elif excedeu_saques:
        print('Erro ao realizar Saque (Excede quantidade máxima de saques)')
        sleep(2)
    elif valor > 0:
        saldo -= valor
        extrato += f'Saque:\t\tR$ {valor:.2f}\n'
        numero_saques += 1
        print(numero_saques)
        print(limite_saques)
        print(f' => Saque no valor de {valor} realizado com sucesso')
        sleep(2)
    else:
        print('Erro ao realizar Saque (Valor para saque inválido)')

    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\t\tR$ {saldo:.2f}")
    print("==========================================")


def filtrar_usuarios(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario['cpf'] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None


def criar_usuario(usuarios):
    # Solicita CPF para criar usuário
    cpf = input('Informe o CPF (Somente numeros): ')
    # Verifica se CPF tem numero mínimo de digitos
    if len(cpf) < 3:
        print('CPF deve conter o mínimo de 3 digitos')
        sleep(2)
        return
    # Converte CPF para inteiros
    try:
        cpf = int(cpf)
    except Exception as e:
        print(f'Erro ao verificar CPF para criar usuário | {Exception} | {e}')
        sleep(2)
        return

    # Verifica se usuário já exite no sistema
    usuario = filtrar_usuarios(cpf, usuarios)
    if usuario:
        print(' => Já existe usuário com o CPF informado')
        sleep(2)
        return
    else:
        nome = input('Informe o nome Completo: ')
        data_nascimento = input('Informe a data de nascimento (dd-mm-aaaa): ')
        endereco = input('Informe o endereço (logradouro, nº - bairro - cidade/sigla estado): ')
        usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})
        print("=== Usuário criado com sucesso! ===")
        # Exibe dados do usuário que foi criado
        dados_usuario(cpf, usuarios)
        input('Pressionae ENTER para continuar...')


# Exibe dados do usuário cadastrado
def dados_usuario(cpf, usuarios):
    usuario = filtrar_usuarios(cpf, usuarios)
    if usuario is not None:
        for chave, valor in usuario.items():
            print(f'{chave}\t\t{valor}')


# Cria Conta do usuário:
def criar_conta(agencia, numero_conta, usuarios):
    if len(usuarios) <= 0:
        print('Não exitem usuários cadastrados para abertura de conta.')
        opcao = input('Digite [1] para criar um usuário: ')
        if opcao == '1':
            criar_usuario(usuarios)
            return

    cpf = input('Informe o CPF do usuário: ')

    try:
        cpf = int(cpf)
        # Verifica se temos um usuário com o CPF para prosseguir
        usuario = filtrar_usuarios(cpf, usuarios)
        # Caso o usuário seja None encerra a criação da conta
        if usuario is None:
            print('Usuário não encontrado. Verifique os dados e tente novamente')
            sleep(2)
            return
        # Exibe dados do usuário
        print('=== CONFIRA OS DADOS ANTES DE CRIAR CONTA ===')
        dados_usuario(cpf, usuarios)
        prosseguir = input('Digite [1] para prosseguir ou enter para cancelar: ')
        if prosseguir == '1':
            print("\n=== Conta criada com sucesso! ===")
            return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}
        else:
            print('\nAção cancelada pelo agente.')
            sleep(2)
            return
    except Exception as e:
        print(f'CPF informado incorreto. Verifique os dados tente novamente | {Exception} | {e}')
        sleep(2)
        return


# Listar contas
def listar_contas(contas):
    for conta in contas:
        dados = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print('-*-' * 20)
        print(textwrap.dedent(dados))


def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 10
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []
    erro = ''

    # Loop menu (opções)
    while True:
        # Exibe menu
        opcao = menu()
        # Tenta converter opção informada em int
        try:
            opcao = int(opcao)
        except Exception as e:
            erro = e

        # Opção de Depositar
        if opcao == 1:
            print('\n### DEPOSITAR ###')
            sleep(1)
            valor = input('\nInofrme o valor a ser depositado: ')
            try:
                valor = float(valor)
                saldo, extrato = depositar(saldo, valor, extrato)
                sleep(2)
            except Exception as e:
                print(f'Erro: {Exception} | {e}')
                sleep(1)
        # Opção de Saque
        elif opcao == 2:
            # Caso saldo seja maior que 0
            if saldo > 0:
                print('\n### SACAR ###')
                valor = input('\nInforme o valor para Saque: ')
                try:
                    valor = float(valor)
                    saldo, extrato, numero_saques = sacar(
                        saldo=saldo,
                        valor=valor,
                        extrato=extrato,
                        limite=limite,
                        numero_saques=numero_saques,
                        limite_saques=LIMITE_SAQUES
                    )
                except Exception as e:
                    print(f'Erro: {Exception} | {e}')
                sleep(1)
            else:
                print('=> Saldo insuficiente para realizar operação de saque')
                sleep(2)
        # Opção de extrato
        elif opcao == 3:
            print('')
            exibir_extrato(saldo, extrato=extrato)
            input('\nPressione ENTER para retornar ao menu...')
        # Opção de criar nova conta
        elif opcao == 4:
            print('\n### NOVA CONTA ###')
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)
                print(f'\nAgencia: {AGENCIA}')
                print(f'\nNumero Conta: {numero_conta}')
                print(f'\nUsuário: {conta['usuario']['nome']}')
                input('\nPrssione ENTER para retornar ao Menu...')

        # Opção de listar contas cadastradas
        elif opcao == 5:
            if len(contas) > 0:
                print('\n### LISTAR CONTAS ###')
                print()
                listar_contas(contas)
                input('\nPrssione ENTER para retornar ao Menu...')
            else:
                print('\nNão existem contas a serem exibidas...')
                sleep(2)
        # Opção de cadastrar novo usuário
        elif opcao == 6:
            print('\n### NOVO USUÁRIO ###')
            print()
            criar_usuario(usuarios)

        # Opção de encerrar aplicação
        elif opcao == 0:
            print('### APLICAÇÃO ENCERRADA COM SUCESSO ###')
            sleep(2)
            os.system('cls')
            break
        # Opção para limpar tela
        elif opcao == 99:
            os.system('cls')
        # Opção padrão para erros de digitação do menu
        else:
            print('### OPÇÃO INVÁLIDA. VERIFIQUE AS INFORMAÇÕES E TENTE NOVAMENTE ###')
            print(f'Erro: {Exception} | {erro}')
            sleep(2)


main()
