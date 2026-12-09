# Integrantes: Bea Gallo y Arturo Perez Noves. Grupo 1322, pareja 15.
"""Ejercicio 6: JSON simplificado, construido mediante atributos sintetizados."""
import sys
from .json_lexer import tokens, literals, new_lexer
from .parser_support import Parser, syntax_error


def p_value_string(p):
    'value : STRING'
    # Ejemplo resuelto: el lexer ya ha retirado las comillas.
    p[0] = p[1]


def p_value_number(p):
    'value : NUMBER'
    p[0] = p[1]


def p_value_boolean(p):
    """value : TRUE
             | FALSE"""
    p[0] = p[1] == "true"


def p_value_null(p):
    'value : NULL'
    p[0] = None


def p_value_container(p):
    """value : object
             | array"""
    p[0] = p[1]


def p_object(p):
    """object : '{' '}'
              | '{' members '}'"""
    p[0] = {} if len(p) == 3 else p[2]


def p_members(p):
    """members : pair
               | members ',' pair"""
    if len(p) == 2:
        key, value = p[1]
        p[0] = {key: value}
    else:
        key, value = p[3]
        if key in p[1]:
            raise ValueError(f"Clave duplicada: {key!r}")
        p[1][key] = value
        p[0] = p[1]


def p_pair(p):
    "pair : STRING ':' value"
    p[0] = (p[1], p[3])


def p_array(p):
    """array : '[' ']'
             | '[' elements ']'"""
    p[0] = [] if len(p) == 3 else p[2]


def p_elements(p):
    """elements : value
                | elements ',' value"""
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[1].append(p[3])
        p[0] = p[1]


def p_error(token):
    syntax_error(token)


# Infraestructura suministrada: no modificar.
parser = Parser(sys.modules[__name__], new_lexer, 'value')
