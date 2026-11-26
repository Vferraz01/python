"""
Módulo 03: Laços de repetição

Instruções:
- Leia LICAO.md antes de começar.
- Em cada função, apague o `pass` e escreva seu código.
- Depois de cada exercício, rode:
      pytest fase1_fundamentos/03_lacos -v
  Ou só um exercício, pelo nome:
      pytest fase1_fundamentos/03_lacos -v -k fatorial
- Não altere o nome das funções nem os parâmetros.
- Não use funções prontas que resolvam o problema sozinhas, como sum(),
  math.factorial(), pow(), math.gcd() ou texto[::-1]. O objetivo é
  treinar os laços.
- Se o programa travar, provavelmente é um laço infinito: aperte Ctrl+C.
"""


# ---------------------------------------------------------------------------
# Exercício 1: Soma até n
# Devolva a soma de todos os inteiros de 1 até n (incluindo n).
# Se n for 0, devolva 0.
# Exemplo: soma_ate(5) -> 15   (1 + 2 + 3 + 4 + 5)
# ---------------------------------------------------------------------------
def soma_ate(n):
    pass


# ---------------------------------------------------------------------------
# Exercício 2: Fatorial
# O fatorial de n (escrito n!) é o produto de 1 até n.
# Por definição, 0! = 1.
# Exemplo: fatorial(5) -> 120   (1 * 2 * 3 * 4 * 5)
# Dica: qual deve ser o valor inicial do acumulador numa multiplicação?
# ---------------------------------------------------------------------------
def fatorial(n):
    pass


# ---------------------------------------------------------------------------
# Exercício 3: Contar pares
# Devolva quantos números pares existem entre inicio e fim (os dois
# incluídos).
# Exemplo: contar_pares(1, 10) -> 5   (2, 4, 6, 8, 10)
# ---------------------------------------------------------------------------
def contar_pares(inicio, fim):
    pass


# ---------------------------------------------------------------------------
# Exercício 4: Contar vogais
# Devolva quantas vogais (a, e, i, o, u, sem acento) existem no texto.
# Maiúsculas também contam.
# Exemplo: contar_vogais("BANANA") -> 3
# Dica: seção 4 da lição (.lower() e o operador in).
# ---------------------------------------------------------------------------
def contar_vogais(texto):
    pass


# ---------------------------------------------------------------------------
# Exercício 5: Inverter texto
# Devolva o texto de trás para frente.
# Exemplo: inverter_texto("python") -> "nohtyp"
# Dica: ao montar o resultado, a ordem da soma de textos importa.
#       "a" + "b" é diferente de "b" + "a".
# ---------------------------------------------------------------------------
def inverter_texto(texto):
    pass


# ---------------------------------------------------------------------------
# Exercício 6: Tabuada
# Devolva a tabuada de n, de 1 a 10, em um único texto, uma linha por
# multiplicação, separadas por "\n". A última linha NÃO termina com "\n".
# Exemplo: tabuada(3) devolve o texto que, com print, aparece assim:
#   3 x 1 = 3
#   3 x 2 = 6
#   ...
#   3 x 10 = 30
# Dica: o "\n" vai ENTRE as linhas. Como evitar colocar um depois da última?
# ---------------------------------------------------------------------------
def tabuada(n):
    pass


# ---------------------------------------------------------------------------
# Exercício 7: Soma dos dígitos
# Devolva a soma dos dígitos de um inteiro positivo (ou zero).
# Exemplo: soma_digitos(2026) -> 10   (2 + 0 + 2 + 6)
# Dica: use while com % 10 e // 10 (seção 5 da lição).
# ---------------------------------------------------------------------------
def soma_digitos(numero):
    pass


# ---------------------------------------------------------------------------
# Exercício 8: Potência
# Devolva base elevada ao expoente, usando um laço (sem ** e sem pow()).
# O expoente é sempre um inteiro maior ou igual a zero.
# Exemplo: potencia(2, 10) -> 1024
# ---------------------------------------------------------------------------
def potencia(base, expoente):
    pass


# ---------------------------------------------------------------------------
# Exercício 9: Número primo
# Um número primo é maior que 1 e só é divisível por 1 e por ele mesmo.
# Devolva True se o número for primo e False caso contrário.
# Exemplos: eh_primo(7) -> True, eh_primo(9) -> False, eh_primo(1) -> False
# Dica: teste se algum número entre 2 e numero - 1 divide o numero.
#       Se encontrar um, já sabe a resposta (seção 6 da lição).
# ---------------------------------------------------------------------------
def eh_primo(numero):
    pass


# ---------------------------------------------------------------------------
# Exercício 10: MDC (máximo divisor comum), pelo algoritmo de Euclides
# O maior número que divide a e b ao mesmo tempo.
# O algoritmo, criado há mais de 2.000 anos:
#   enquanto b for diferente de 0:
#       calcule o resto de a dividido por b
#       a passa a valer b
#       b passa a valer esse resto
#   no final, a resposta está em a
# Exemplo: mdc(12, 18) -> 6
# Faça um teste de mesa com mdc(12, 18) antes de programar.
# ---------------------------------------------------------------------------
def mdc(a, b):
    pass


# ---------------------------------------------------------------------------
# Exercício 11: FizzBuzz (um clássico de entrevistas)
# Para cada número de 1 até n:
#   divisível por 3 e por 5: "FizzBuzz"
#   divisível só por 3:      "Fizz"
#   divisível só por 5:      "Buzz"
#   senão:                   o próprio número
# Devolva tudo em um único texto, separado por ", ".
# Exemplo: fizzbuzz(5) -> "1, 2, Fizz, 4, Buzz"
# Dica: a ordem das condições importa. E, como na tabuada, o separador
#       vai ENTRE os itens.
# ---------------------------------------------------------------------------
def fizzbuzz(n):
    pass


# ---------------------------------------------------------------------------
# Exercício 12 (desafio): Meta de investimento
# Você começa com saldo 0. A cada mês, nesta ordem:
#   1. o saldo rende `taxa_mensal` por cento (juros sobre o saldo atual);
#   2. você deposita `deposito_mensal`.
# Devolva quantos meses são necessários para o saldo chegar à meta
# (saldo maior ou igual à meta).
# Exemplos:
#   meses_para_meta(100, 0, 1000) -> 10   (sem juros: 10 depósitos de 100)
#   meses_para_meta(1000, 1, 5000) -> 5
# Dica: você não sabe quantos meses serão. Qual laço usar?
# ---------------------------------------------------------------------------
def meses_para_meta(deposito_mensal, taxa_mensal, meta):
    pass
