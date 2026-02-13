import Identificador


class TablaSimbolos:
    def __init__(self):
        self.l = []
        self.codigo = ""
        self.variables = ""

    def agregar(self, nombre, tipo):
        t = Identificador.Identificador(nombre, tipo)
        self.l.append(t)
        print(self.getTipo)

    def getTipo(self, nombre):
        i = 0
        while i <= len(self.l):
            t = self.l.pop(0)
            if t.getNombre() == nombre:
                self.l.append(t)
                return t.getTipo()
            else:
                self.l.append(t)
                i = i + 1

    def imprimir(self):
        print(self.getTipo)

    def generarCodigo(self):
        return '"' + self.codigo + '"' + self.variables

    def agregarCodigo(self, t, v):
        self.codigo = self.codigo + "%" + t + " "
        self.variables = self.variables + ", &" + v

    def limpiarCodigo(self):
        self.codigo = ""
        self.variables = ""
