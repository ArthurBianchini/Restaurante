from item_cardapio import ItemCardapio

pratos = []

class Prato(ItemCardapio):
    def __init__(self, nome, preco, descricao):
        super().__init__(nome, preco)
        self.descricao = descricao

    def __str__(self):
        return f'{self.nome} | {self.preco} | {self.descricao}'