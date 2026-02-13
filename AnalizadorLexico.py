#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analizador Lexico
"""
import TipoToken
import SubTipoToken
import Token


class AnalizadorLexico:
    numLinea = 1
    L = []
    codigo = ""
    palabras_reservadas = [
        "let",
        "in",
        "if",
        "then",
        "else",
        "endif",
        "endlet",
        "Proceso",
        "FinProceso",
        "Funcion",
        "FinFuncion",
        "Regresar",
        "Entero",
        "Real",
        "Logico",
        "Caracter",
        "Falso",
        "Verdadero",
        "Leer",
        "Escribir",
        "Si",
        "Entonces",
        "Sino",
        "FinSi",
        "Segun",
        "FinSegun",
        "Romper",
        "Omision",
        "Mientras",
        "Hacer",
        "FinMientras",
        "Para",
        "Con",
        "Hasta",
        "Paso",
        "FinPara",
        "Repetir",
        "Que",
    ]

    def __init__(self, programa):
        archivo = open(programa, "r")
        lineas = archivo.readlines()
        for linea in lineas:
            self.codigo = self.codigo + linea

    def obtenerToken(self):
        if len(self.L) > 0:
            return self.L.pop(0)

        return None

    def regresarToken(self, t):
        self.L.insert(0, t)

    def esPalabraReservada(self, lexema):
        for i in self.palabras_reservadas:
            if lexema == i:
                return Token.Token(
                    TipoToken.PALABRA_RESERVADA, lexema, lexema, self.numLinea
                )
        return Token.Token(
            TipoToken.IDENTIFICADOR, SubTipoToken.NINGUNO, lexema, self.numLinea
        )

    def crearLista(self):
        index = 0
        nombreIden = ""
        numero = ""
        c = self.codigo[index]
        while index < len(self.codigo):
            c = self.codigo[index]

            if c.isspace():
                if c == "\n":
                    self.numLinea = self.numLinea + 1

                index = index + 1
                f = True
                while index < len(self.codigo) and f:
                    c = self.codigo[index]
                    if c.isspace():
                        if c == "\n":
                            self.numLinea = self.numLinea + 1
                        index = index + 1
                    else:
                        f = False

            elif c == "-" or c == "+" or c == "/" or c == "*" or c == "%":
                if c == "-":
                    t = Token.Token(
                        TipoToken.OPERADOR_ARITMETICO,
                        SubTipoToken.OPERADOR_RESTA,
                        "-",
                        self.numLinea,
                    )
                    self.L.append(t)
                if c == "+":
                    t = Token.Token(
                        TipoToken.OPERADOR_ARITMETICO,
                        SubTipoToken.OPERADOR_SUMA,
                        "+",
                        self.numLinea,
                    )
                    self.L.append(t)
                if c == "*":
                    t = Token.Token(
                        TipoToken.OPERADOR_ARITMETICO,
                        SubTipoToken.OPERADOR_MULTIPLICACION,
                        "*",
                        self.numLinea,
                    )
                    self.L.append(t)
                if c == "/":
                    t = Token.Token(
                        TipoToken.OPERADOR_ARITMETICO,
                        SubTipoToken.OPERADOR_DIVISION,
                        "/",
                        self.numLinea,
                    )
                    self.L.append(t)
                if c == "%":
                    t = Token.Token(
                        TipoToken.OPERADOR_ARITMETICO,
                        SubTipoToken.OPERADOR_MODULO,
                        "*",
                        self.numLinea,
                    )
                    self.L.append(t)

                index = index + 1

            elif c == ">" or c == "<":
                if c == ">":
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                        if c == "=":
                            index = index + 1
                            t = Token.Token(
                                TipoToken.OPERADOR_RELACIONAL,
                                SubTipoToken.OPERADOR_MAYOR_IGUAL,
                                ">=",
                                self.numLinea,
                            )
                            self.L.append(t)
                        else:
                            t = Token.Token(
                                TipoToken.OPERADOR_RELACIONAL,
                                SubTipoToken.OPERADOR_MAYOR,
                                ">",
                                self.numLinea,
                            )
                            self.L.append(t)
                    else:
                        print("Fin de archivo")
                else:
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                        if c == "=":
                            t = Token.Token(
                                TipoToken.OPERADOR_RELACIONAL,
                                SubTipoToken.OPERADOR_MENOR_IGUAL,
                                "<=",
                                self.numLinea,
                            )
                            self.L.append(t)
                            index = index + 1
                        else:
                            t = Token.Token(
                                TipoToken.OPERADOR_RELACIONAL,
                                SubTipoToken.OPERADOR_MENOR,
                                "<",
                                self.numLinea,
                            )
                            self.L.append(t)
                    else:
                        print("Fin de archivo")
            elif c == "(" or c == ")":
                if c == "(":
                    t = Token.Token(
                        TipoToken.PARENTESIS,
                        SubTipoToken.PARENTESIS_IZQUIERDO,
                        c,
                        self.numLinea,
                    )
                    self.L.append(t)
                else:
                    t = Token.Token(
                        TipoToken.PARENTESIS,
                        SubTipoToken.PARENTESIS_DERECHO,
                        c,
                        self.numLinea,
                    )
                    self.L.append(t)
                index = index + 1

            elif c == "&" or c == "|" or c == "!":
                if c == "&":
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                        if c == "&":
                            t = Token.Token(
                                TipoToken.OPERADOR_LOGICO,
                                SubTipoToken.OPERADOR_Y,
                                "&&",
                                self.numLinea,
                            )
                            index = index + 1
                            self.L.append(t)
                        else:
                            print("Error!, Sintaxis incorrecta!, falta &")
                    else:
                        print("Fin de archivo")
                elif c == "|":
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                        if c == "|":
                            t = Token.Token(
                                TipoToken.OPERADOR_LOGICO,
                                SubTipoToken.OPERADOR_O,
                                "||",
                                self.numLinea,
                            )
                            index = index + 1
                            self.L.append(t)
                        else:
                            print("Error!, Sintaxis incorrecta!, falta |")
                    else:
                        print("Fin de archivo")
                else:
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                        if c == "=":
                            t = Token.Token(
                                TipoToken.COMPARACION,
                                SubTipoToken.DIFERENTE,
                                "!=",
                                self.numLinea,
                            )
                            index = index + 1
                        else:
                            t = Token.Token(
                                TipoToken.OPERADOR_LOGICO,
                                SubTipoToken.NEGACION,
                                "!",
                                self.numLinea,
                            )
                    self.L.append(t)

            elif c.isalpha() or c == "_":
                nombreIden = c
                index = index + 1
                f = True
                while index < len(self.codigo) and f:
                    c = self.codigo[index]
                    if c.isalpha() or c == "_" or c.isdigit():
                        nombreIden = nombreIden + c
                        index = index + 1
                    else:
                        f = False
                t = self.esPalabraReservada(nombreIden)
                self.L.append(t)

            elif c.isdigit():
                index = index + 1
                if index < len(self.codigo):
                    numero = c
                    real = c
                    c = self.codigo[index]
                    while (index < len(self.codigo)) and (c.isdigit()):
                        numero = numero + c
                        index = index + 1
                        c = self.codigo[index]
                    if index < len(self.codigo):
                        if c == ".":
                            real = numero + c
                            index = index + 1
                            if index < len(self.codigo):
                                c = self.codigo[index]
                                if index < len(self.codigo) and (c.isdigit()):
                                    while (index < len(self.codigo)) and (c.isdigit()):
                                        real = real + c
                                        index = index + 1
                                        if index < len(self.codigo):
                                            c = self.codigo[index]
                                    t = Token.Token(
                                        TipoToken.NUMERO,
                                        SubTipoToken.NUMERO_REAL,
                                        real,
                                        self.numLinea,
                                    )
                                    self.L.append(t)
                                else:
                                    print("Secuencia incorrecta, no es real: " + real)
                            else:
                                print("Secuencia incorrecta")
                        else:
                            t = Token.Token(
                                TipoToken.NUMERO,
                                SubTipoToken.NUMERO_ENTERO,
                                numero,
                                self.numLinea,
                            )
                            self.L.append(t)

            elif c == "'":
                index = index + 1
                if index < len(self.codigo):
                    car = self.codigo[index]
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                        if c == "'":
                            t = Token.Token(
                                TipoToken.SIMBOLO,
                                SubTipoToken.NINGUNO,
                                car,
                                self.numLinea,
                            )
                            self.L.append(t)
                        else:
                            print("Simbolo extranio char")
                        index = index + 1
            elif c == "=":
                index = index + 1
                if index < len(self.codigo):
                    c = self.codigo[index]
                    if c == "=":
                        index = index + 1
                        t = Token.Token(
                            TipoToken.COMPARACION,
                            SubTipoToken.IGUALDAD,
                            "==",
                            self.numLinea,
                        )
                        self.L.append(t)
                    else:
                        t = Token.Token(
                            TipoToken.ASIGNACION,
                            SubTipoToken.NINGUNO,
                            "=",
                            self.numLinea,
                        )
                        self.L.append(t)
            elif c == "," or c == ";" or c == ":":
                if c == ",":
                    t = Token.Token(
                        TipoToken.SIGNO_DE_PUNTUACION,
                        SubTipoToken.COMA,
                        c,
                        self.numLinea,
                    )
                    self.L.append(t)
                if c == ";":
                    t = Token.Token(
                        TipoToken.SIGNO_DE_PUNTUACION,
                        SubTipoToken.PUNTOYCOMA,
                        c,
                        self.numLinea,
                    )
                    self.L.append(t)
                if c == ":":
                    t = Token.Token(
                        TipoToken.SIGNO_DE_PUNTUACION,
                        SubTipoToken.DOSPUNTOS,
                        c,
                        self.numLinea,
                    )
                    self.L.append(t)
                index = index + 1

            elif c == '"':
                cadena = ""
                cadena = cadena + c
                index = index + 1
                if index < len(self.codigo):
                    c = self.codigo[index]
                while index < len(self.codigo) and c != '"':
                    cadena = cadena + c
                    index = index + 1
                    if index < len(self.codigo):
                        c = self.codigo[index]
                if c == '"':
                    cadena = cadena + c
                    index = index + 1
                    t = Token.Token(
                        TipoToken.CADENA, SubTipoToken.NINGUNO, cadena, self.numLinea
                    )
                    self.L.append(t)
                    cadena = ""
                else:
                    print(" error, falta el cierre de la cadena ( ' )", cadena)

            else:
                print("Error, simbolo extranio " + c, c)
                index = index + 1

        print("Elementos: ", len(self.L))
