# Análise Léxica e Sintática Descendente

Trabalhos da segunda unidade da disciplina de **Compiladores e Paradigmas de Programação**, desenvolvidos em Python durante o semestre letivo 2026.2, na Universidade do Estado do Rio Grande do Norte (UERN).

O repositório reúne duas implementações voltadas ao estudo dos fundamentos da construção de compiladores: o reconhecimento de cadeias por expressões regulares e a análise sintática descendente recursiva.

## Identificação acadêmica

- **Instituição:** Universidade do Estado do Rio Grande do Norte (UERN)
- **Faculdade:** Faculdade de Ciências Exatas e Naturais (FANAT)
- **Departamento:** Departamento de Informática (DI)
- **Disciplina:** Compiladores e Paradigmas de Programação
- **Professor:** Sebastião Emidio Alves Filho
- **Semestre:** 2026.2

## Integrantes

- Miguel Silvano Gomes Junior
- Daniel Holanda de Lira
- Reginaldo Batista Da Silva Junior
- Edvan Leite Souza
- Igor Gaudêncio Medeiros

## Estrutura do repositório

```text
.
├── analise_lexica_revisada.py
├── analise_sintatica_revisada.py
└── README.md
```

## 1. Análise léxica

O analisador léxico utiliza o módulo `re` da biblioteca padrão do Python para reconhecer listas de autores em referências bibliográficas, conforme a especificação do trabalho.

A expressão regular foi dividida em definições menores para representar:

- Sobrenomes em letras maiúsculas, com pelo menos duas letras por palavra;
- Sobrenomes compostos e sufixos, como FILHO e JÚNIOR;
- Iniciais maiúsculas seguidas de ponto;
- Partículas nominais `da`, `de` e `e`;
- Listas com um ou mais autores separados por espaço;
- Referências com um único autor seguido de `et al.`.

A função `reconhecer(cadeia)` utiliza `fullmatch()` para verificar se toda a cadeia corresponde ao padrão, retornando `True` quando aceita e `False` quando rejeitada.

Na forma com `et al.`, a vírgula após o sobrenome é opcional, de acordo com o exemplo apresentado no enunciado. As partículas intermediárias são admitidas sem ponto; a partícula final, quando presente, deve terminar em ponto.

### Execução

```bash
python3 analise_lexica_revisada.py
```

### Saída

```text
ACEITA: ALVES FILHO, S. SOUZA, J.
ACEITA: SOUZA, J. da S. e.
ACEITA: SILVA, M. A.
ACEITA: ALVES FILHO S. et al.
REJEITA: ALVES FILHO, S. SOUZA J.
REJEITA: SILVA, m.
REJEITA: A, J.
REJEITA: SOUZA, J. de
```

## 2. Análise sintática descendente

O analisador sintático foi implementado pelo método descendente recursivo, utilizando um símbolo de antecipação (*lookahead*) para selecionar as produções da gramática LL(1).

### Gramática original

```text
S → S[A] | a[A]
A → B | S
B → C:C | C
C → c | λ
```

Após a eliminação da recursão à esquerda em `S` e a fatoração à esquerda em `B`, obtém-se a seguinte gramática:

```text
S  → a[A]S'
S' → [A]S' | λ
A  → B | S
B  → CB'
B' → :C | λ
C  → c | λ
```

O símbolo `λ` representa a cadeia vazia.

A implementação utiliza a classe `Analisador`, com um método para cada não terminal. A seleção das produções segue os conjuntos FIRST e FOLLOW e a tabela preditiva construída no trabalho.

O reconhecimento começa pelo símbolo inicial `S`. A cadeia é aceita quando todas as produções necessárias são processadas e a entrada é consumida integralmente. Em caso de erro, uma exceção `SyntaxError` informa a posição, o símbolo encontrado e os símbolos esperados.

### Execução

```bash
python3 analise_sintatica_revisada.py
```

### Saída

```text
a[a[]][]: ACEITA
a[a[]:[]: REJEITA (posição 6: esperado [ ou ] ou fim, encontrado ':')
```

Ambas as cadeias possuem oito caracteres. A segunda apresenta um erro sintático no sexto caractere.

## Requisitos e utilização

- Python 3.6 ou superior;
- Nenhuma dependência externa.

Após baixar ou clonar o repositório, abra um terminal na pasta dos arquivos e execute os comandos apresentados nas seções anteriores. No Windows, caso o comando `python3` não esteja disponível, utilize `python` ou `py`.

Os exemplos já estão definidos nos respectivos arquivos e podem ser modificados para testar outras cadeias.

## Referências

- AHO, Alfred V. et al. *Compilers: Principles, Techniques, and Tools*. 2. ed. Addison-Wesley, 2007.
- THOMPSON, Ken. Regular Expression Search Algorithm. *Communications of the ACM*, v. 11, n. 6, p. 419–422, 1968. DOI: [10.1145/363347.363387](https://doi.org/10.1145/363347.363387).
- PYTHON SOFTWARE FOUNDATION. [Documentação do módulo `re`](https://docs.python.org/3/library/re.html).
- JFLAP. [Tutorial oficial](https://jflap.org/tutorial/frameindex.html).
