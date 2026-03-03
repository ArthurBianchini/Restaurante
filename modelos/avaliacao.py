class Avaliacao:
    avaliacoes = []

    def __init__(self, usuario, nota):
        self.usuario = usuario
        self.nota = nota
        Avaliacao.avaliacoes.append(self)

    def __str__(self):
        return f'Usuário: {self.usuario}, Nota: {self.nota}'

    @classmethod
    def listar_avaliacoes(cls):
        if not cls.avaliacoes:
            print('\nNenhuma avaliação encontrada.\n')
        for avaliacao in cls.avaliacoes:
            print(avaliacao)