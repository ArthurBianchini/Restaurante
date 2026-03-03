from modelos.avaliacao import Avaliacao

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome
        self.categoria = categoria
        self.cardapio = []
        self.avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f"{self.nome} | {self.categoria}"
    
    def buscar_usuario(nome):
        nome = nome.strip().title()

        for i in Restaurante.restaurantes:
            if i.nome == nome:
                return i
        return None

    @classmethod
    def listar_restaurantes(cls):
        print(f'{'Nome do restaurante'.ljust(25)} | {'Categoria' .ljust(25)} | {'Avaliação' .ljust(25)}')
        for i in cls.restaurantes:
            print(f'{i.nome.ljust(25)} | {i.categoria.ljust(25)} | {i.media_avaliacao}')

            
    def receber_avaliacao(self, cliente, nota):
        avaliacao = Avaliacao(cliente, nota)
        self.avaliacao.append(avaliacao) 

    @property
    def media_avaliacao(self):
        if not self.avaliacao:
            return 0
        
        soma_das_notas = 0
        for i in self.avaliacao:
            soma_das_notas = soma_das_notas + i.nota
        quantidade_de_notas = len(self.avaliacao)
        media = soma_das_notas / quantidade_de_notas
        return media