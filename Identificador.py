class Identificador:
    def __init__(self, token, t):
        self.t = token
        self.tipo = t

    def getTipo(self):
        return self.tipo

    def getNombre(self):
        return self.t
