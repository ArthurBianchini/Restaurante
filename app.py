from modelos.restaurantes import Restaurante
from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida
from modelos.usuario import Usuario

while True:
        try:
            nome = input('Qual o seu nome? ')
            cpf = int(input('Qual o seu CPF? '))
            usuario = Usuario(nome, cpf)

        except:
            print('\nOpção inválida. Tente novamente.\n')
            continue
        else:
            print('\nCadastro realizado com sucesso!\n')
            print(usuario)
            break

while True:

    opcao = input('''Qual das seguintes opções te descreve?:
    1 - Cliente
    2 - Administrador
    3 - Sair
    . ''')

    if opcao == '1':
        def menu_cliente(nome, cpf):
            while True:
                cliente = input(
    '''\n
    O que deseja?
    1 - Ver restaurantes
    2 - Ver cardápio
    3 - Avaliar restaurante
    4 - Ver perfil
    5 - Sair
    . ''')
        
                if cliente == '1':
                    if Restaurante.restaurantes == []:
                        print('\nNenhum restaurante cadastrado.\n')
                        input('Pressione Enter para continuar.\n')
                    else:
                        Restaurante.listar_restaurantes()

                elif cliente == '2':
                    if ItemCardapio.cardapio == []:
                        print('\nNenhum item no cardápio.\n')
                        input('Pressione Enter para continuar.\n')
                    else:
                        ItemCardapio.listar_itens()

                elif cliente == '3':
                    nota = input('Por favor, sua contribuição é muito importante! Nos avalie de (0 a 5): ')
                    avaliacao = Avaliacao(nome, nota)
                    print(avaliacao)

                elif cliente == '4':
                    buscar_nome = input('Digite seu nome para acessar seu perfil: ')
                    contador = 0
                    usuario_encontrado, contador = Usuario.buscar_usuario(buscar_nome)
                    encontrado = False

                    if usuario_encontrado != None:
                        print(usuario_encontrado.nome.title())
                        print(usuario_encontrado.cpf)
                        encontrado = True
                        print("---------")

                    else:
                        print('Usuário não encontrado.')
                        print(usuario_encontrado)

                    if encontrado == True:
                        editar_usuario = input('Deseja editar suas informações? (Sim/Não):  ')
                        if editar_usuario.strip().capitalize() == 'Sim':
                            novo_nome = input('Novo nome: ')
                            novo_cpf = input('Novo CPF: ')
                            usuario_encontrado.nome = novo_nome
                            usuario_encontrado.cpf = novo_cpf
                            Usuario.usuarios[contador] = usuario_encontrado
                            print(Usuario.usuarios[contador])
                            print('\nInformações alteradas com sucesso.\n')
                    else:
                        print('\nInformações não foram alteradas.\n')
                        break

                elif cliente == '5':
                    print('\n.............................')
                    print('Voltando ao menu principal...')
                    print('.............................\n')
                    break

                
    if opcao == '2':
        def menu_administrador():
            while True:
                adicionar = input('''\nO que gostaria de fazer?
    1 - Adicionar restaurante
    2 - Adicionar prato
    3 - Adicionar bebida
    4 - sair
    . ''')

                if adicionar == '1':
                    adicionar_restaurante = input('Digite o nome do restaurante: ')
                    adicionar_categoria = input('Digite a categoria do restaurante: ')
                    Restaurante(adicionar_restaurante, adicionar_categoria)
                    print('\nRestaurante adicionado com sucesso!\n')
                    input('Pressione Enter para continuar.\n')

                elif adicionar == '2':
                    nome_prato = input('Digite o nome do prato: ')
                    preco_prato = input('Digite o preço do prato: ')
                    descricao_prato = input('Digite a descrição do prato: ')
                    ItemCardapio(nome_prato, preco_prato, descricao_prato)
                    print('\nPrato adicionado com sucesso!\n')
                    input('Pressione Enter para continuar.\n')

                elif adicionar == '3':
                    adicionar_bebida = input('Digite o nome da bebida: ')
                    preco_bebida = input('Digite o preço da bebida: ')
                    descricao_bebida = input('Digite a descrição da bebida: ')
                    ItemCardapio(adicionar_bebida, preco_bebida, descricao_bebida)
                    print('\nBebida adicionada com sucesso!\n')
                    input('Pressione Enter para continuar.\n')

                elif adicionar == '4':
                    print('\n.............................')
                    print('Voltando ao menu principal...')
                    print('.............................\n')
                    break
                else:
                    print('\nOpção inválida. Tente novamente.\n')

    if opcao == '3':
        print('\nSaindo do sistema, volte sempre!')
        break

    if opcao == '1':
        menu_cliente(nome, cpf)
    elif opcao == '2':
        menu_administrador()

