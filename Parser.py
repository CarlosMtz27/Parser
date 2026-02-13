"""analizador_sintactico"""

import SubTipoToken
import AnalizadorLexico
import TipoToken


l = AnalizadorLexico.AnalizadorLexico("programa2.txt")
Tipoxd = []
Identificadorxd = []
codigo = ""


def buscar_elemento(lista, elemento):
    if elemento in lista:
        indice = lista.index(elemento)
        return indice
    else:
        return f"El elemento {elemento} no está en la lista."


def buscar_elemento_con_indice(lista, indice):
    if indice < len(lista):
        return lista[indice]
    else:
        return None  # O puedes manejar el caso cuando el índice está fuera de rango


def obtenerToken(self):
    if len(self.L) > 0:
        return self.L.pop(0)

    return None


class TRADUCCION:
    def __init__(self):
        self.programa = "#include <stdio.h>\n"

    def escribrirCodigo(self):
        self.crearArchivo()
        return self.programa

    def crearArchivo(self):
        try:
            nombre_archivo = "codigo" + ".c"
            archivo = open(nombre_archivo, "w")
            archivo.write(self.programa)
            archivo.close()
        except:
            print("Ha ocurrido un error\n")


traduccion_a_c = TRADUCCION()
l.crearLista()
c_code = {}


def error(t1, t2, line):
    print("Se esperaba ", t1, "en linea ", line, " se recibio ", t2)


# seEspera: Verifica que el tipoToken o subTipoToken  t que se analiza sea igual a
#           preanalisis que es lo que se espera reconocer de acuerdo con la producción.
def seEspera(t, preanalisis):
    if t != None and t == preanalisis:
        return True
    return False


# <programa> ::= <proceso> <listaFunciones> | <proceso>
def PROGRAMA():
    PROCESO()
    t = l.obtenerToken()
    if t != None:
        l.regresarToken(t)
        LISTA_FUNCIONES()
    traduccion_a_c.crearArchivo()
    for elemento in Tipoxd:
        print(elemento)

    for elemento in Identificadorxd:
        print(elemento)


# <proceso>::=PROCESO ID <listaOperaciones> FINPROCESO
def PROCESO():
    t = l.obtenerToken()
    # print(t)
    if not seEspera(t.getSubTipo(), SubTipoToken.PROCESO):
        error(SubTipoToken.PROCESO, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce PROCESO")
        traduccion_a_c.programa += "int main(){ \n"
        # traduccionC.crearArchivo()
    t = l.obtenerToken()
    if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
        error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
    else:
        print("Se reconoce IDENTIFICADOR:", t.getlexema())
        # traduccion_a_c.
    LISTA_OPERACIONES()
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.FINPROCESO):
            error(SubTipoToken.FINPROCESO, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce FINPROCESO")
            traduccion_a_c.programa += "}\n"


def LISTA_OPERACIONES():
    OPERACION()
    t = l.obtenerToken()
    if (
        t != None
        and t.getSubTipo() != SubTipoToken.FINPROCESO
        and t.getSubTipo() != SubTipoToken.FINSI
        and t.getSubTipo() != SubTipoToken.FINMIENTRAS
        and t.getSubTipo() != SubTipoToken.REGRESAR
    ):
        l.regresarToken(t)
        LISTA_OPERACIONES()
    elif t != None and t.getSubTipo() == SubTipoToken.FINPROCESO:
        l.regresarToken(t)
    elif t != None and t.getSubTipo() == SubTipoToken.FINSI:
        l.regresarToken(t)
    elif t != None and t.getSubTipo() == SubTipoToken.FINMIENTRAS:
        l.regresarToken(t)
    elif t != None and t.getSubTipo() == SubTipoToken.REGRESAR:
        l.regresarToken(t)


# <operacion>::= <declaracion> | <leer> | <escribir> | <asignacion> | <si> | ...
def OPERACION():
    t = l.obtenerToken()

    if t != None:
        if t.getSubTipo() == SubTipoToken.SI:
            l.regresarToken(t)
            SI()
        elif t.getSubTipo() == SubTipoToken.LEER:
            l.regresarToken(t)
            LEER()
        elif t.getSubTipo() == SubTipoToken.ESCRIBIR:
            l.regresarToken(t)
            ESCRIBIR()
        elif t.getSubTipo() == SubTipoToken.MIENTRAS:
            l.regresarToken(t)
            MIENTRAS()
        elif t.getSubTipo() == SubTipoToken.ENTERO:
            l.regresarToken(t)
            DECLARACION_ENTERO()
        elif t.getSubTipo() == SubTipoToken.CARACTER:
            l.regresarToken(t)
            DECLARACION_CARACTER()
        elif t.getSubTipo() == SubTipoToken.PARA:
            l.regresarToken(t)
            PARA()
        elif t.getSubTipo() == SubTipoToken.REAL:
            l.regresarToken(t)
            DECLARACION_REAL()
        elif t.getSubTipo() == SubTipoToken.LOGICO:
            l.regresarToken(t)
            DECLARACION_LOGICO()
        elif t.getTipo() == TipoToken.IDENTIFICADOR:
            l.regresarToken(t)
            ASIGNACION()


# <listaFunciones> ::= <funcion> | <funcion> <listaFunciones>
def LISTA_FUNCIONES():
    FUNCION()


# <funcion> ::= <tipo> FUNCION ID (<parametros>) <listaOperaciones> REGRESAR <expresion> PCOMA FINFUNCION
def FUNCION():
    TIPO()
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.FUNCION):
            error(SubTipoToken.FUNCION, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce FUNCION", t.getlexema())
            traduccion_a_c.programa += t.getlexema() + " "

    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
        else:
            # print("Hce cambios xd")
            print("Se reconoce IDENTIFICADOR:", t.getlexema())
            # traduccion_a_c.program
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_IZQUIERDO):
            error(SubTipoToken.PARENTESIS_IZQUIERDO, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce (")
            traduccion_a_c.programa += "( "

    PARAMETROS()

    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_DERECHO):
            error(SubTipoToken.PARENTESIS_DERECHO, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce )")
            traduccion_a_c.programa += "){ \n"

    LISTA_OPERACIONES()

    t = l.obtenerToken()

    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.REGRESAR):
            error(SubTipoToken.REGRESAR, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce REGRESAR")
            traduccion_a_c.programa += "return "

    EXPRESION()

    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
            error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce ;")
            traduccion_a_c.programa += ";\n"

    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.FINFUNCION):
            error(SubTipoToken.FINFUNCION, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce FINFUNCION")
            traduccion_a_c.programa += " } \n"


# <parametros> ::= <hayParametros> |@
def PARAMETROS():
    t = l.obtenerToken()
    if t != None:
        print("Hay parametros")
        if seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            l.regresarToken(t)
            HAY_PARAMETROS()
        else:
            l.regresarToken(t)


# La función HAY_PARAMETROS() implementa las dos reglas de producción:
# <hayParametros> ::= <unParametro> | <masParametros>
# <unParametro> ::= ID
def HAY_PARAMETROS():
    t = l.obtenerToken()
    if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
        error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
    else:  # <unParametro> ::= ID
        print("Se reconoce IDENTIFICADOR:", t.getlexema())
        traduccion_a_c.programa += t.getlexema() + " "
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            HAY_PARAMETROS()
        else:
            l.regresarToken(t)


"""def TIPO():
    t = l.obtenerToken()
    if t != None:
        if (
            not seEspera(t.getSubTipo(), SubTipoToken.ENTERO)
            and not seEspera(t.getSubTipo(), SubTipoToken.REAL)
            and not seEspera(t.getSubTipo(), SubTipoToken.LOGICO)
            and not seEspera(t.getSubTipo(), SubTipoToken.CARACTER)
        ):
            print("Error: Tipo incorecto Linea", t.getnumLinea())
        else:
            print("Se reconoce <TIPO>", t.getlexema())
            traduccion_a_c.programa += t.getlexema()"""


def TIPO():
    t = l.obtenerToken()
    if t != None:
        if seEspera(t.getSubTipo(), SubTipoToken.ENTERO):
            traduccion_a_c.programa += "int "
        elif seEspera(t.getSubTipo(), SubTipoToken.REAL):
            traduccion_a_c.programa += "float "
        elif seEspera(t.getSubTipo(), SubTipoToken.LOGICO):
            traduccion_a_c.programa += "int "
        elif seEspera(t.getSubTipo(), SubTipoToken.CARACTER):
            traduccion_a_c.programa += "char "
        else:
            print("Error: Tipo incorecto Linea", t.getnumLinea())


# <si>::=SI ( <expresion> ) ENTONCES <listaOperaciones> FINSI |
#       SI (<expresion> )ENTONCES <listaOperaciones> SINO <listaOperaciones> FINSI
def SI():
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.SI):
        error(SubTipoToken.SI, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce SI")
        traduccion_a_c.programa += "if "
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_IZQUIERDO):
        error(SubTipoToken.PARENTESIS_IZQUIERDO, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce (")
        traduccion_a_c.programa += "( "
    EXPRESION()
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_DERECHO):
        error(SubTipoToken.PARENTESIS_DERECHO, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce )")
        traduccion_a_c.programa += ") "
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.ENTONCES):
        error(SubTipoToken.ENTONCES, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce ENTONCES")
        traduccion_a_c.programa += "{ \n"

    LISTA_OPERACIONES()

    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.SINO:
            LISTA_OPERACIONES()
            t = l.obtenerToken()
            if not seEspera(t.getSubTipo(), SubTipoToken.FINSI):
                error(SubTipoToken.FINSI, t.getSubTipo(), t.getnumLinea())
            else:
                print("Se reconoce FINSI")
                traduccion_a_c.programa += "} \n"
        else:
            if not seEspera(t.getSubTipo(), SubTipoToken.FINSI):
                error(SubTipoToken.FINSI, t.getSubTipo(), t.getnumLinea())
            else:
                print("Se reconoce FINSI")
                traduccion_a_c.programa += "} \n"


# <leer>::= LEER <listaLeer> PCOMA
def LEER():
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.LEER):
        error(SubTipoToken.LEER, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce LEER")
        # traduccion_a_c.programa += "scanf(" + '"%' + "d" + '"' + ", &"
        traduccion_a_c.programa += 'scanf("%'
        # traduccion_a_c.programa += "d, &", t.getlexema() + " )"

    LISTA_LEER()

    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
        error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce ;")
        traduccion_a_c.programa += ";\n"


def LISTA_LEER():
    t = l.obtenerToken()
    if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
        error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
    else:
        print("Se reconoce IDENTIFICADOR:", t.getlexema())
        # traduccion_a_c.programa += t.getlexema() + " )"
        indicelex = buscar_elemento(Identificadorxd, t.getlexema())
        valorEncontrado = buscar_elemento_con_indice(Tipoxd, indicelex)
        if valorEncontrado == "Entero" or valorEncontrado == "Logico":
            traduccion_a_c.programa += 'd", &' + t.getlexema() + " )"
        elif valorEncontrado == "Real":
            traduccion_a_c.programa += 'f", &' + t.getlexema() + " )"
        elif valorEncontrado == "Caracter":
            traduccion_a_c.programa += 'c", &' + t.getlexema() + " )"
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            LISTA_LEER()
        else:
            l.regresarToken(t)


# <listaLeer>::= ID| ID COMA <listaLeer>
"""def LISTA_LEER():
    t = l.obtenerToken()
    if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
        error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
    else:
        # print(t)
        print("Se reconoce IDENTIFICADOR:", t.getlexema())
        traduccion_a_c.programa += t.getlexema() + " )"
        if seEspera(t.getSubTipo(), SubTipoToken.NUMERO_ENTERO):
            traduccion_a_c.programa += "d, &", t.getlexema() + " )"
        elif seEspera(t.getSubTipo(), SubTipoToken.NUMERO_REAL):
            traduccion_a_c.programa += "f, &", t.getlexema() + " )"
        elif seEspera(t.getSubTipo(), SubTipoToken.CARACTER):
            traduccion_a_c.programa += "c, &", t.getlexema() + " )"
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            LISTA_LEER()
        else:
            l.regresarToken(t)
"""


# <escribir>::= ESCRIBIR <listaValor> PCOMA
def ESCRIBIR():
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.ESCRIBIR):
        error(SubTipoToken.ESCRIBIR, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce ESCRIBIR")
        traduccion_a_c.programa += "printf("
    LISTA_VALOR()

    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
        error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce ;")
        traduccion_a_c.programa += ");\n"


# <listaValor>::= <valor>| <valor> COMA <listaValor>
def LISTA_VALOR():
    VALOR()
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            traduccion_a_c.programa += ","
            LISTA_VALOR()
        else:
            l.regresarToken(t)


# <valor>::= <expresion>| CADENA
def VALOR():
    t = l.obtenerToken()
    if not t.getTipo() == TipoToken.CADENA:
        l.regresarToken(t)
        EXPRESION()
    else:
        print("Se reconoce STRING", t.getlexema())
        traduccion_a_c.programa += t.getlexema()


def ASIGNACION():
    t = l.obtenerToken()
    if t is not None:
        if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
        else:
            print("Se reconoce IDENTIFICADOR:", t.getlexema())
            traduccion_a_c.programa += t.getlexema()
        t = l.obtenerToken()
        if t is not None:
            if not seEspera(t.getTipo(), TipoToken.ASIGNACION):
                error(TipoToken.ASIGNACION, t.getTipo(), t.getnumLinea())
            else:
                print("Se reconoce =")
                traduccion_a_c.programa += " = "

        EXPRESION()

        t = l.obtenerToken()
        if t is not None:
            if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
                error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
            else:
                print("Se reconoce ;")
                traduccion_a_c.programa += ";\n"


def DECLARACION_ENTERO():
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.ENTERO):
            error(SubTipoToken.ENTERO, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce palabra ENTERO")
            Tipoxd.append("Entero")
            traduccion_a_c.programa += "int "
        LISTA_ENTERO()
        t = l.obtenerToken()
        if t != None:
            if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
                error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
            else:
                print("Se reconoce ;")
                traduccion_a_c.programa += ";\n"


def DE():
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
        else:
            print("Se reconoce IDENTIFICADOR:", t.getlexema())
            Identificadorxd.append(t.getlexema())
            traduccion_a_c.programa += t.getlexema()
        t = l.obtenerToken()
        if t != None:
            if t.getTipo() == TipoToken.ASIGNACION:
                print("Se reconoce =")
                traduccion_a_c.programa += " = "
                t = l.obtenerToken()
                if t != None:
                    if not seEspera(t.getSubTipo(), SubTipoToken.NUMERO_ENTERO):
                        error(
                            SubTipoToken.NUMERO_ENTERO, t.getSubTipo(), t.getnumLinea()
                        )
                    else:
                        print("Se reconoce ", t.getlexema())
                        traduccion_a_c.programa += t.getlexema()
                else:
                    print("Error se espera entero")
            else:
                l.regresarToken(t)


def PARA():
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PARA):
        error(SubTipoToken.PARA, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce PARA")
        traduccion_a_c.programa += "for"
    t = l.obtenerToken()
    if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
        error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
    else:
        print("Se reconoce IDENTIFICADOR:", t.getlexema())
        traduccion_a_c.programa += t.getlexema()
    t = l.obtenerToken()
    if t != None:
        if t.getTipo() == TipoToken.ASIGNACION:
            print("Se reconoce =")
            traduccion_a_c.programa += " = "
    t = l.obtenerToken()
    LISTA_OP(t)
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.HASTA):
        error(SubTipoToken.HASTA, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce HASTA")
        traduccion_a_c.programa += "; "
    t = l.obtenerToken()
    LISTA_OP(t)
    t = l.obtenerToken()
    LISTA_AUXPARA(t)
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.FINPARA):
        error(SubTipoToken.FINPARA, t.getSubTipo(), t.getnumLinea())
    else:
        print("Se reconoce FINPARA")
        traduccion_a_c.programa += "}\n"


def LISTA_OP(t):
    if not OPERADOR(t):
        print("Error se esperaba un numero entero o un identificador ", t.getnumLinea)
    else:
        if seEspera(t.getSubTipo(), SubTipoToken.NUMERO_ENTERO):
            print("Se reconoce ", t.getlexema())
            traduccion_a_c.programa += t.getlexema()
        elif seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            print("Se reconoce el IDENTIFICADOR ", t.getlexema())
            traduccion_a_c.programa += t.getlexema()


def OPERADOR(t):
    if seEspera(t.getSubTipo(), SubTipoToken.NUMERO_ENTERO):
        return True
        # l.regresarToken(t)
    elif seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
        return True
    else:
        return False


def AUXPARA(t):
    if seEspera(t.getSubTipo(), SubTipoToken.HACER):
        return True
    elif seEspera(t.getSubTipo(), SubTipoToken.CON):
        return True
    else:
        return False


def LISTA_AUXPARA(t):
    if not AUXPARA(t):
        print("Error se esperaba una palabra reservada HACER o CON ", t.getnumLinea)
    else:
        if seEspera(t.getSubTipo(), SubTipoToken.HACER):
            print("Se reconoce ", t.getlexema())
            traduccion_a_c.programa += t.getlexema()
            LISTA_OPERACIONES()


def LISTA_ENTERO():
    DE()
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            print("Se reconoce ,")
            traduccion_a_c.programa += " , "
            Tipoxd.append("Entero")
            LISTA_ENTERO()
        else:
            l.regresarToken(t)
    else:
        print("Error declaracion")


# <declaracion> ::= <declaracionEntero> | <declaracionReal> | <declaracionCaracter>| <declaracionBoolean>
def DECLARACION():
    t = l.obtenerToken()
    print(t.getlexema())
    if t is not None:
        if t.getSubTipo() == SubTipoToken.ENTERO:
            print("Se reconoce palabra ENTERO")
            traduccion_a_c.programa += "int "
            LISTA_ENTERO()
        elif t.getSubTipo() == SubTipoToken.REAL:
            print("Se reconoce palabra REAL")
            traduccion_a_c.programa += "float "
            LISTA_REAL()
        elif t.getSubTipo() == SubTipoToken.CARACTER:
            print("Se reconoce palabra CARACTER")
            traduccion_a_c.programa += "char "
            LISTA_CARACTER()
        elif t.getSubTipo() == SubTipoToken.LOGICO:
            print("Se reconoce palabra LOGICO")
            traduccion_a_c.programa += "int "
            LISTA_BOOLEAN()
        else:
            error(SubTipoToken.ENTERO, t.getSubTipo(), t.getnumLinea())
    else:
        print("Error declaracion")


def LISTA_BOOLEAN():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getTipo(), TipoToken.OPERADOR_LOGICO):
            print("Se reconoce LOGICO")
            traduccion_a_c.programa += ""
            l.regresarToken(t)
            LISTA_BOOLEAN_P()
        else:
            l.regresarToken(t)
    else:
        print("Error: Falta una declaración de tipo lógico")


def LISTA_BOOLEAN_P():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            print(f"Se reconoce ID: {t.getLexema()}")
            LISTA_BOOLEAN_PP()
        else:
            l.regresarToken(t)
    else:
        print("Error: Falta un identificador después de LOGICO en la declaración")


def LISTA_BOOLEAN_PP():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.COMA):
            print("Se reconoce ,")
            LISTA_BOOLEAN_P()
        else:
            l.regresarToken(t)
    else:
        print(
            "Error: Falta una coma después del identificador en la declaración de tipo lógico"
        )


# <declaracionReal> ::=REAL <listadR> PCOMA
def DECLARACION_REAL():
    t = l.obtenerToken()
    if t is not None:
        if not seEspera(t.getSubTipo(), SubTipoToken.REAL):
            error(SubTipoToken.REAL, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce palabra REAL")
            traduccion_a_c.programa += "float "
            Tipoxd.append("Real")
            LISTA_REAL()
            t = l.obtenerToken()
            if t is not None:
                if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
                    error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
                else:
                    print("Se reconoce ;")
                    traduccion_a_c.programa += ";\n"
    else:
        print("Error declaracion real")


# <dr> ::= ID | ID = REAL
def DR():
    t = l.obtenerToken()
    if t is not None:
        if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
        else:
            print("Se reconoce IDENTIFICADOR:", t.getlexema())
            traduccion_a_c.programa += t.getlexema()
            Identificadorxd.append(t.getlexema())
            t = l.obtenerToken()
            if t is not None:
                if t.getTipo() == TipoToken.ASIGNACION:
                    print("Se reconoce =")
                    traduccion_a_c.programa += " = "
                    t = l.obtenerToken()
                    if t is not None:
                        if not seEspera(t.getSubTipo(), SubTipoToken.NUMERO_REAL):
                            error(
                                SubTipoToken.NUMERO_REAL,
                                t.getSubTipo(),
                                t.getnumLinea(),
                            )
                        else:
                            print("Se reconoce REAL", t.getlexema())
                            traduccion_a_c.programa += t.getlexema()
                    else:
                        print("Error: se espera un número real")
                else:
                    l.regresarToken(t)
    else:
        print("Error: se esperaba un identificador en la declaración de real")


def LISTA_REAL():
    DR()
    t = l.obtenerToken()
    if t is not None:
        if t.getSubTipo() == SubTipoToken.COMA:
            print("Se reconoce ,")
            traduccion_a_c.programa += " , "
            Tipoxd.append("Real")
            LISTA_REAL()
        else:
            l.regresarToken(t)
    else:
        print("Error: declaración de real incompleta")


def DECLARACION_LOGICO():
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.LOGICO):
            error(SubTipoToken.LOGICO, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce palabra LOGICO")
            traduccion_a_c.programa += "int "
            Tipoxd.append("Logico")
        LISTA_LOGICO()
        t = l.obtenerToken()
        if t != None:
            if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
                error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
            else:
                print("Se reconoce ;")
                traduccion_a_c.programa += ";\n"


def DL():
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            error(TipoToken.IDENTIFICADOR, t.getTipo(), t.getnumLinea())
        else:
            print("Se reconoce IDENTIFICADOR:", t.getlexema())
            traduccion_a_c.programa += t.getlexema()
            Identificadorxd.append(t.getlexema())
        t = l.obtenerToken()
        if t != None:
            if t.getTipo() == TipoToken.ASIGNACION:
                print("Se reconoce =")
                traduccion_a_c.programa += " = "
                t = l.obtenerToken()
                if t != None:
                    if not (
                        seEspera(t.getSubTipo(), SubTipoToken.VERDADERO)
                        or seEspera(t.getSubTipo(), SubTipoToken.FALSO)
                    ):
                        error(SubTipoToken.LOGICO, t.getSubTipo(), t.getnumLinea())
                    else:
                        if seEspera(t.getSubTipo(), SubTipoToken.VERDADERO):
                            traduccion_a_c.programa += " 1"
                        elif seEspera(t.getSubTipo(), SubTipoToken.FALSO):
                            traduccion_a_c.programa += " 0"
                        print("Se reconoce ", t.getlexema())
                        # traduccion_a_c.programa += " , "
                else:
                    print("Error se espera logico")
            else:
                l.regresarToken(t)


def LISTA_LOGICO():
    DL()
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            print("Se reconoce ,")
            traduccion_a_c.programa += " , "
            Tipoxd.append("Logico")
            LISTA_LOGICO()
        else:
            l.regresarToken(t)
    else:
        print("Error declaracion")


def DECLARACION_CARACTER():
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.CARACTER):
            error(SubTipoToken.CARACTER, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce CARACTER")
            traduccion_a_c.programa += "char "
            Tipoxd.append("Caracter")
        LISTA_CARACTER()
        t = l.obtenerToken()
        if t != None:
            if not seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
                error(SubTipoToken.PUNTOYCOMA, t.getSubTipo(), t.getnumLinea())
            else:
                print("Se reconoce ;")
                traduccion_a_c.programa += ";\n"


def DC():
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            error(TipoToken.IDENTIFICADOR, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce IDENTIFICADOR:", t.getlexema())
            traduccion_a_c.programa += t.getlexema()
            Identificadorxd.append(t.getlexema())
        t = l.obtenerToken()
        if t != None:
            if t.getTipo() == TipoToken.ASIGNACION:
                print("Se reconoce =")
                traduccion_a_c.programa += " = "
                t = l.obtenerToken()
                if t != None:
                    if not seEspera(t.getTipo(), TipoToken.SIMBOLO):
                        error(SubTipoToken.CARACTER, t.getSubTipo(), t.getnumLinea())
                    else:
                        print("Se reconoce CHAR ", t.getlexema())
                        traduccion_a_c.programa += t.getlexema()

                else:
                    print("Error se espera charater")
            else:
                l.regresarToken(t)


def LISTA_CARACTER():
    DC()
    t = l.obtenerToken()
    if t != None:
        if t.getSubTipo() == SubTipoToken.COMA:
            print("Se reconoce ,")
            traduccion_a_c.programa += ", "
            Tipoxd.append("Caracter")
            LISTA_CARACTER()
        else:
            l.regresarToken(t)
    else:
        print("Error declaracion")


def MIENTRAS():
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.MIENTRAS):
        error(SubTipoToken.MIENTRAS, t.getSubTipo(), t.getnumLinea())
    print("Se reconoce MIENTRAS")
    traduccion_a_c.programa += "while"
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_IZQUIERDO):
        error(SubTipoToken.PARENTESIS_IZQUIERDO, t.getSubTipo(), t.getnumLinea())
    print("Se reconoce (")
    traduccion_a_c.programa += "("
    EXPRESION()
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_DERECHO):
        error(SubTipoToken.PARENTESIS_DERECHO, t.getSubTipo(), t.getnumLinea())
    print("Se reconoce )")
    traduccion_a_c.programa += " )"
    t = l.obtenerToken()
    if not seEspera(t.getSubTipo(), SubTipoToken.HACER):
        error(SubTipoToken.HACER, t.getSubTipo(), t.getnumLinea())
    print("Se reconoce HACER")
    traduccion_a_c.programa += "{\n"
    LISTA_OPERACIONES()
    t = l.obtenerToken()
    if t != None:
        if not seEspera(t.getSubTipo(), SubTipoToken.FINMIENTRAS):
            error(SubTipoToken.FINMIENTRAS, t.getSubTipo(), t.getnumLinea())
        else:
            print("Se reconoce FINMIENTRAS")
            traduccion_a_c.programa += "}\n"


def EXPRESION():
    Y()
    EXPRESIONP()


def Y():
    C()
    YP()


# <C> ::= <C>==<R> | <C>!=<R> | <R>
def C():
    R()
    CP()


# <R> ::= <R> < <ASR> | <R> > <A> | <R> <= <ASR> | <R> >= <ASR> | <ASR>
def R():
    ASR()
    t = l.obtenerToken()
    if t is not None and (
        seEspera(t.getTipo(), TipoToken.OPERADOR_RELACIONAL)
        and (
            t.getlexema() == "<"
            or t.getlexema() == ">"
            or t.getlexema() == "<="
            or t.getlexema() == ">="
        )
    ):
        print(f"Se reconoce el operador relacional '{t.getlexema()}'")
        traduccion_a_c.programa += " " + t.getlexema() + " "
        ASR()
    else:
        l.regresarToken(t)


def ASR():
    AMDM()
    t = l.obtenerToken()
    if t is not None and (
        t.getTipo() == TipoToken.OPERADOR_ARITMETICO
        and (t.getlexema() == "+" or t.getlexema() == "-")
    ):
        print(f"Se reconoce el operador aritmético '{t.getlexema()}'")
        traduccion_a_c.programa += " " + t.getlexema() + " "
        ASR()
    else:
        l.regresarToken(t)


def AMDM():
    N()
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MULTIPLICACION):
            print("Se reconoce *")
            traduccion_a_c.programa += "*"
            N()
            AMDM()
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_DIVISION):
            print("Se reconoce /")
            traduccion_a_c.programa += "/"
            N()
            AMDM()
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MODULO):
            print("Se reconoce %")
            traduccion_a_c.programa += "%"
            N()
            AMDM()
        else:
            l.regresarToken(t)
    else:
        print(
            "Error: Operador de multiplicación, división o módulo esperado en la expresión aritmética"
        )


# <N> ::= !<F> | <F>
def N():
    t = l.obtenerToken()

    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.NEGACION):
            F()
        else:
            l.regresarToken(t)
            F()
    else:
        print("Error: Falta una expresión lógica")


# <F> ::= Entero | Real | Id | (EXPRESION)
def F():
    t = l.obtenerToken()
    if t is not None:
        if (
            seEspera(t.getSubTipo(), SubTipoToken.NUMERO_ENTERO)
            or seEspera(t.getSubTipo(), SubTipoToken.NUMERO_REAL)
            or seEspera(t.getTipo(), TipoToken.IDENTIFICADOR)
        ):
            print(f"Se reconoce {t.getTipo()}: {t.getlexema()}")
            if seEspera(t.getSubTipo(), SubTipoToken.NUMERO_ENTERO):
                traduccion_a_c.programa += t.getlexema()
            elif seEspera(t.getSubTipo(), SubTipoToken.NUMERO_REAL):
                traduccion_a_c.programa += t.getlexema()
            elif seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
                traduccion_a_c.programa += t.getlexema()
        elif seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_IZQUIERDO):
            EXPRESION()
            t = l.obtenerToken()
            if seEspera(t.getSubTipo(), SubTipoToken.PARENTESIS_DERECHO):
                print("Se reconoce )")
                traduccion_a_c.programa += ")\n"
            else:
                print("Error: Falta el paréntesis derecho")
        else:
            l.regresarToken(t)
    else:
        print("Error: Falta una expresión lógica")


def EXPRESIONP():
    t = l.obtenerToken()
    if t != None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_O):
            Y()
            EXPRESIONP()
        else:
            l.regresarToken(t)


def YP():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_Y):
            print("se reconoce &&")
            traduccion_a_c.programa += " && "
            C()
            YP()
        else:
            l.regresarToken(t)
    else:
        print("Error: la expresión lógica no está completa")


def CP():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_IGUAL):
            R()
        elif seEspera(t.getTipo(), TipoToken.COMPARACION):
            print(f"Se reconoce {t.getTipo()}: {t.getlexema()}")
            traduccion_a_c.programa += t.getlexema()
            R()
        else:
            l.regresarToken(t)
    else:
        print("Error: la comparación lógica no está completa")


def RP():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MENOR):
            ASR()
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MAYOR):
            ASR()
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MENOR_IGUAL):
            ASR()
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MAYOR_IGUAL):
            ASR()
        else:
            l.regresarToken(t)
    else:
        print("Error: la relación lógica no está completa")


#


# <E> ::= <E>+<T> | <E>-<T> | <T>
def E():
    T()
    EP()


# <EP> ::= +<T><EP> | -<T><EP> | ε
def EP():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_SUMA):
            T()
            EP()
            print("Se reconoce +")
            traduccion_a_c.programa += "+"
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_RESTA):
            T()
            EP()
            print("Se reconoce -")
            traduccion_a_c.programa += "-"
        else:
            l.regresarToken(t)
    else:
        print("Error: Falta una expresión aritmética")


# <T> ::= <T>*<F> | <T>/<F> | <F>
def T():
    F()
    TP()


# <TP> ::= *<F><TP> | /<F><TP> | ε
def TP():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_MULTIPLICACION):
            F()
            TP()
            print("Se reconoce *")
            traduccion_a_c.programa += "*"
        elif seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_DIVISION):
            F()
            TP()
            print("Se reconoce /")
            traduccion_a_c.programa += "/"
        else:
            l.regresarToken(t)
    else:
        print("Error: Falta una expresión aritmética")


def O():
    t = l.obtenerToken()
    if t is not None:
        if seEspera(t.getTipo(), TipoToken.IDENTIFICADOR):
            id = t.getLexema()
            t = l.obtenerToken()
            if t is not None and seEspera(t.getSubTipo(), SubTipoToken.OPERADOR_IGUAL):
                print(f"Se reconoce la asignación para el identificador '{id}'")
                traduccion_a_c.programa += id
                E()
                t = l.obtenerToken()
                if t is not None and seEspera(t.getSubTipo(), SubTipoToken.PUNTOYCOMA):
                    print("Se reconoce ;")
                    traduccion_a_c.programa += ";\n"
                else:
                    print("Error: Falta ; al final de la asignación")
            else:
                print("Error: Operador de asignación '=' esperado en la asignación")
        else:
            l.regresarToken(t)
    else:
        print("Error: Identificador esperado en la asignación")


PROGRAMA()
