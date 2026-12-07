"""AUTLEN 2026/27 - Práctica 1.

Integrantes: Beatriz Gallo Llorente y Arturo Perez Noves
Completa los patrones y las sustituciones. Añade una explicación breve de cada uno.
Pruebas: python3 -m unittest -v test_p1
"""

#NOTAS GENERALES:
# ?:  para que el parentesis solo sea para agrupar y no capturar
# \  para los caracteres que se utilizan ya para crear expresiones regulares como el punto o el parentesis


# Ejemplo: cadenas no vacías sobre {a,b} que empiezan por a.
RE0 = r"a[ab]*"

# 1. Número impar de ceros.
"""
Izquierda con los "1" que sea
Un "0" obligatorio (0 ceros es par)
Derecha cualquier cantidad de unos y los pares de ceros (impar + par = impar) con los unos que sean
"""
RE1 = r"1*01*(?:01*01*)*"

# 2. Sin dos unos consecutivos; se admite la cadena vacía.
"""
Un "1" opcional pero cualquier cosa que haya detras (si la hay) ha de tener un cero delante 
(o bien un 01 o bien 0) de estos los que sean, asi evitamos el doble "1".
"""
RE2 = r"1?(?:01|0)*"

# 3. Importes con signo opcional y parte decimal opcional de dos cifras.
"""
Un + o un - o nada seguido de cualquier numero que si tiene ceros a la izq sea solo ese "0".
Opcionalmente seguido por una coma siempre acompañada de dos digitos entre 0 y 9
"""
RE3 = r"[+-]?(?:0|[1-9][0-9]*)(?:,[0-9]{2})?"

# 4. Archivos nombre_apellido.txt o .csv, con datos/ opcional.
"""
datos/ al inicio opcional
seguido de cualquier cadena que no este vacia de caracteres de la "a" a la "z"
un guion bajo seguido de otra cadena igual. el punto y luego la extension o bien txt o bien csv
"""
RE4 = r"(?:datos/)?[a-z]+_[a-z]+\.(?:txt|csv)"

# 5. hh:mm:ss; grupos: hora, minutos, segundos.
"""
la hora o bien de 00 a 19h o bien de 20 a 23h, los ":" seguidos de minutos 0 a 59 (por eso
la division entre [0-5][0-9]), los ":" como separador otra vez igual que los mins los seg.
"""
RE5 = r"([01][0-9]|2[0-3]):([0-5][0-9]):([0-5][0-9])"

# 6. rgb(r,g,b); grupos: rojo, verde, azul.
"""
es literalmente rgb(cadena de 0-255, cadena de 0-255, cadena de 0-255)
el 0 a 255 no es tan facil, sirve cualquier numero que empieza por 25 y sigue con 0-5 (para los que van del 250-255) 
2[0-4][0-9] (para los que van del 200-249) 
1[0-9][0-9] (para los que van del 100-199)
[1-9][0-9] (para los que van del 10-99)
[0-9] (para los que van del 0-9)
acotandolo asi tambien impedimos cosas como un 055 o 01
"""
RE6 = r"rgb\((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9][0-9]|[0-9]),(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9][0-9]|[0-9]),(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9][0-9]|[0-9])\)"

# 7. Cada secuencia de espacios/tabuladores se sustituye por un espacio.
"""
cualquier secuencia de 1 o varios (con el +) espacios o tabulaciones
se sustituye por un espacio
"""
RE7 = r"[ \t]+"
SUB7 = r" "

# 8. Cadena completa apellido, nombre -> nombre apellido.
"""
el \\A para inicio de cadena y el otro con la \\Z para cerrar, entre medias cualquier 
cadena de texto en minusculas con uno o mas caracteres de la "a" a la "z", la "," y luego otra vez lo mismo
\\g<2> lo que se coge en el segundo paréntesis y \\g<1> lo del primer parentesis
"""
RE8 = r"\A([a-z]+), ([a-z]+)\Z"
SUB8 = r"\g<2> \g<1>"

