#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import AnalizadorLexico

l = AnalizadorLexico.AnalizadorLexico("programa3.txt")

l.crearLista()

t = l.obtenerToken()
while t != None:
    print("Token: ", t)
    t = l.obtenerToken()
