class Usuario:

    usuarios = []

    def __init__(self, nome, cpf):
        self.nome = nome.title()
        self.cpf = cpf
        Usuario.usuarios.append(self)

    def __str__(self):
        return f'Usuario: {self.nome}, CPF: {self.cpf}'

    def buscar_usuario(nome):
        nome = nome.strip().title()
        contador = -1
        for i in Usuario.usuarios:
            contador += 1
            if i.nome == nome:
                return i, contador
        return None