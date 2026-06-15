# Conhecendo a Linguagem Python

## Por que usamos tipos?

Os tipos de dados são utilizados para definir a natureza das informações armazenadas em uma variável. Eles determinam quais operações podem ser realizadas sobre os dados e como esses dados serão armazenados e manipulados pelo Python.

Por exemplo, podemos realizar operações matemáticas com números, mas não com textos da mesma forma. Por isso, é importante que a linguagem saiba qual é o tipo de cada valor.

---

## Tipos Built-in do Python

Os principais tipos nativos (built-in) do Python são:

### Texto

* `str`

### Numéricos

* `int`
* `float`
* `complex`

### Sequências

* `list`
* `tuple`
* `range`

### Mapeamento

* `dict`

### Coleções

* `set`
* `frozenset`

### Booleano

* `bool`

### Binários

* `bytes`
* `bytearray`
* `memoryview`

---

## Tipos Numéricos

Os tipos numéricos são utilizados para representar valores matemáticos.

### Inteiros (`int`)

Números inteiros são representados pela classe `int`. Eles não possuem casas decimais.

Exemplos:

```python
idade = 30
ano = 2026
temperatura = -5
```

---

### Ponto Flutuante (`float`)

Números de ponto flutuante são representados pela classe `float` e são utilizados para armazenar valores com casas decimais.

Exemplos:

```python
altura = 1.75
peso = 82.5
pi = 3.14159
```

O nome "ponto flutuante" vem da forma como o computador representa números decimais internamente.

---

## Booleanos (`bool`)

O tipo booleano é utilizado para representar apenas dois estados possíveis:

* `True` (Verdadeiro)
* `False` (Falso)

Esse tipo é muito utilizado em comparações e estruturas condicionais.

Exemplos:

```python
maior_de_idade = True
aprovado = False
```

```python
idade = 18

print(idade >= 18)
```

Saída:

```python
True
```

---

## Strings (`str`)

Strings são utilizadas para representar textos. Elas podem ser definidas utilizando aspas simples ou duplas.

Exemplos:

```python
nome = "Thiago"
cidade = 'Olinda'
```

Também podemos manipular textos:

```python
nome = "Thiago"

print(nome.upper())
print(nome.lower())
print(len(nome))
```

Saída:

```python
THIAGO
thiago
6
```

---

## O que aprendi até aqui

* Tipos de dados definem a natureza das informações armazenadas em uma variável.
* Python possui diversos tipos built-in para diferentes necessidades.
* O tipo `int` representa números inteiros.
* O tipo `float` representa números com casas decimais.
* O tipo `bool` possui apenas dois valores possíveis: `True` e `False`.
* O tipo `str` é utilizado para armazenar textos.
