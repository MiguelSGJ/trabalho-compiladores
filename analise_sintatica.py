class Analisador:
    def __init__(self, texto):
        self.texto = texto
        self.i = 0

    def atual(self):
        if self.i == len(self.texto):
            return None  # fim da entrada
        return self.texto[self.i]

    def erro(self, esperado):
        raise SyntaxError(
            f"posição {self.i + 1}: esperado {esperado}, "
            f"encontrado {self.atual()!r}"
        )

    def casa(self, terminal):
        if self.atual() != terminal:
            self.erro(terminal)
        self.i += 1

    def S(self):                # S -> a [ A ] S'
        self.casa('a')
        self.casa('[')
        self.A()
        self.casa(']')
        self.S_linha()

    def S_linha(self):          # S' -> [ A ] S' | lambda
        if self.atual() == '[':
            self.casa('[')
            self.A()
            self.casa(']')
            self.S_linha()
        elif self.atual() not in (']', None):
            self.erro("[ ou ] ou fim")

    def A(self):                # A -> B | S
        if self.atual() == 'a':
            self.S()
        elif self.atual() in ('c', ':', ']'):
            self.B()
        else:
            self.erro("a, c, : ou ]")

    def B(self):                # B -> C B'
        self.C()
        self.B_linha()

    def B_linha(self):          # B' -> : C | lambda
        if self.atual() == ':':
            self.casa(':')
            self.C()
        elif self.atual() != ']':
            self.erro(": ou ]")

    def C(self):                # C -> c | lambda
        if self.atual() == 'c':
            self.casa('c')
        elif self.atual() not in (':', ']'):
            self.erro("c, : ou ]")

    def analisar(self):
        self.S()
        if self.atual() is not None:
            self.erro("fim da entrada")


if __name__ == '__main__':
    for cadeia in ('a[a[]][]', 'a[a[]:[]'):
        try:
            Analisador(cadeia).analisar()
            print(f"{cadeia}: ACEITA")
        except SyntaxError as e:
            print(f"{cadeia}: REJEITA ({e})")
