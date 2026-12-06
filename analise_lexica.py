import re

U = r"[A-ZÁÀÂÃÉÊÍÓÔÕÚÜÇ]"
W = rf"{U}{U}{U}*"
N = rf"{W}( {W})*"
I = rf"{U}[.]"
p = r"(da|de|e)"
P = rf"(({I}|{p}) )*{I}( {p}[.])?"
A = rf"{N}, {P}"
LISTA = rf"{A}( {A})*"
ETAL = rf"{N},? {P} et al[.]"
REGEX = re.compile(rf"({LISTA}|{ETAL})")

VALIDAS = [
    "ALVES FILHO, S. SOUZA, J.",
    "SOUZA, J. da S. e.",
    "SILVA, M. A.",
    "ALVES FILHO S. et al.",
]
INVALIDAS = [
    "ALVES FILHO, S. SOUZA J.",
    "SILVA, m.",
    "A, J.",
    "SOUZA, J. de",
]

def reconhecer(cadeia):
    return REGEX.fullmatch(cadeia) is not None

if __name__ == "__main__":
    for cadeia in VALIDAS + INVALIDAS:
        resultado = "ACEITA" if reconhecer(cadeia) else "REJEITA"
        print(f"{resultado}: {cadeia}")
