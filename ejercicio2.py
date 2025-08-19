#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 26 08:57:18 2021

@author: juanandresariasvillabona
"""

# convertir de pulgadas a centímetros
print("8 pulgadas son " + str(8*2.54) + " centímetros") # Acá se usa concatenación de strings (+)
# convertir de pies a centímetros y metros
# Acá se usa print con varios parámetros separados con ,
print("10 pies son", (10 * 30.48), "centímetros y", (10*0.3048), "metros")
# convertir de millas a kilómetros y viceversa print("1 milla es", (1*1.609), "kilómetros") print("2 kilómetros son", (2/1.609), "millas")
# convertir de kilogramos a libras
print("80 kilogramos son", (80 / 0.454), "libras")
# convertir de libras a kilogramos
print("10 libras son", (10 * 0.454), "kilogramos") 
# convertir de litros a galones
print("10 litros son", (10/3.785), "galones")
# convertir de galones a litros
print("10 galones son", (10 * 3.785), "litros")
# convertir de grados Celsius a Fahrenheit
print("10 grados Celsius son", (10 * 9/5 + 32), "grados Fahrenheit")
# convertir de grados Fahrenheit a Celsius
print("50 grados Fahrenheit son", (50 - 32) * 5/9, "grados Celsius")