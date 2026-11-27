"""
Módulo 04: Funções

Instruções:
- Leia LICAO.md antes de começar.
- Em cada função, apague o `pass` e escreva seu código.
- Depois de cada exercício, rode:
      pytest fase1_fundamentos/04_funcoes -v
- Não altere nomes, parâmetros nem valores padrão das funções.
- Não use min(), max(), divmod() nem texto[::-1].
- Exercícios marcados com "USE" devem CHAMAR a função indicada, e não
  repetir a lógica dela. Os testes verificam isso.
- Uma regra extra: não dê a nenhuma variável o mesmo nome da função em
  que ela está.
"""


# ---------------------------------------------------------------------------
# Exercício 1: Área do círculo (valor padrão)
# Fórmula: área = pi * raio * raio
# Devolva a área arredondada para 2 casas.
# Exemplos:
#   area_circulo(2)        -> 12.57   (usa o pi padrão)
#   area_circulo(2, pi=3)  -> 12.0
# ---------------------------------------------------------------------------
def area_circulo(raio: float, pi: float = 3.14159) -> float:
    """Devolve a área de um círculo, arredondada para 2 casas."""
    pass


# ---------------------------------------------------------------------------
# Exercício 2: Saudação formal (valor padrão)
# Devolva "Bom dia, <titulo> <nome>!".
# Exemplos:
#   saudacao_formal("Ana")                -> "Bom dia, Sr(a). Ana!"
#   saudacao_formal("Ana", titulo="Dra.") -> "Bom dia, Dra. Ana!"
# ---------------------------------------------------------------------------
def saudacao_formal(nome: str, titulo: str = "Sr(a).") -> str:
    """Devolve uma saudação formal com título e nome."""
    pass


# ---------------------------------------------------------------------------
# Exercício 3: Menor e maior (mais de um valor no return)
# Devolva DOIS valores: o menor e o maior entre a, b e c, nessa ordem.
# Não use min() nem max().
# Exemplo: menor_e_maior(4, 9, 1) -> (1, 9)
# Dica: você já resolveu "maior de três" no módulo 02. O menor é parecido.
#       Ou: comece supondo que `a` é o menor e o maior, e vá comparando.
# ---------------------------------------------------------------------------
def menor_e_maior(a: float, b: float, c: float) -> tuple[float, float]:
    """Devolve (menor, maior) entre três números."""
    pass


# ---------------------------------------------------------------------------
# Exercício 4: Divisão segura (None)
# Devolva (quociente_inteiro, resto) da divisão de a por b.
# Se b for 0, a divisão não existe: devolva None.
# Exemplos:
#   dividir(17, 5) -> (3, 2)
#   dividir(10, 0) -> None
# ---------------------------------------------------------------------------
def dividir(a: int, b: int) -> tuple[int, int] | None:
    """Devolve (quociente, resto), ou None se b for zero."""
    pass


# ---------------------------------------------------------------------------
# Exercício 5: Contar caractere (parâmetro opcional do tipo bool)
# Devolva quantas vezes `caractere` aparece em `texto`.
# Se ignorar_maiusculas for True, "A" e "a" contam como iguais.
# Exemplos:
#   contar_caractere("Banana", "b")                          -> 0
#   contar_caractere("Banana", "b", ignorar_maiusculas=True) -> 1
#   contar_caractere("Banana", "a")                          -> 3
# ---------------------------------------------------------------------------
def contar_caractere(
    texto: str, caractere: str, ignorar_maiusculas: bool = False
) -> int:
    """Conta as ocorrências de um caractere no texto."""
    pass


# ---------------------------------------------------------------------------
# Exercício 6: Limpar texto
# Devolva o texto em minúsculas e sem nenhum espaço.
# Exemplo: limpar_texto("Ame a Ema") -> "ameaema"
# Não use .replace(): percorra o texto com um laço.
# ---------------------------------------------------------------------------
def limpar_texto(texto: str) -> str:
    """Devolve o texto em minúsculas e sem espaços."""
    pass


# ---------------------------------------------------------------------------
# Exercício 7: Palíndromo
# Um palíndromo é lido igual nos dois sentidos, ignorando espaços e
# maiúsculas. Devolva True ou False.
# Exemplos:
#   eh_palindromo("Ame a ema")          -> True
#   eh_palindromo("A torre da derrota") -> True
#   eh_palindromo("Python")             -> False
# USE: limpar_texto
# Dica: você inverteu textos no módulo 03.
# ---------------------------------------------------------------------------
def eh_palindromo(texto: str) -> bool:
    """Verifica se o texto é um palíndromo, ignorando espaços e maiúsculas."""
    pass


# ---------------------------------------------------------------------------
# Exercício 8: Número primo
# O mesmo do módulo 03. Pode copiar a sua solução de lá: ela vai ser a
# "peça" dos próximos dois exercícios.
# ---------------------------------------------------------------------------
def eh_primo(numero: int) -> bool:
    """Devolve True se o número for primo."""
    pass


# ---------------------------------------------------------------------------
# Exercício 9: Próximo primo
# Devolva o menor número primo que seja MAIOR que n.
# Exemplos: proximo_primo(7) -> 11, proximo_primo(1) -> 2
# USE: eh_primo
# Dica: você não sabe quantos números vai precisar testar. Qual laço usar?
# ---------------------------------------------------------------------------
def proximo_primo(n: int) -> int:
    """Devolve o menor primo estritamente maior que n."""
    pass


# ---------------------------------------------------------------------------
# Exercício 10: Contar primos
# Devolva quantos números primos existem de 1 até n (incluindo n).
# Exemplos: contar_primos_ate(10) -> 4   (2, 3, 5 e 7)
# USE: eh_primo
# ---------------------------------------------------------------------------
def contar_primos_ate(n: int) -> int:
    """Conta os primos entre 1 e n, incluindo n."""
    pass


# ---------------------------------------------------------------------------
# Exercício 11: Desconto do INSS (versão simplificada)
# O percentual depende do salário bruto e vale sobre o salário inteiro:
#   até 1.500 (inclusive):   7,5%
#   até 3.000 (inclusive):   9%
#   até 4.500 (inclusive):  12%
#   acima de 4.500:         14%
# Devolva o desconto arredondado para 2 casas.
# Exemplo: calcular_inss(2000) -> 180.0
# Observação: o INSS de verdade é progressivo (cada faixa do salário tem
# um percentual), como no Imposto de Renda. Aqui simplificamos.
# ---------------------------------------------------------------------------
def calcular_inss(salario_bruto: float) -> float:
    """Devolve o desconto de INSS (regra simplificada)."""
    pass


# ---------------------------------------------------------------------------
# Exercício 12: Salário líquido
# salário líquido = bruto - INSS - vale-transporte
# O vale-transporte desconta 6% do bruto, mas só se vale_transporte for True.
# Devolva o resultado arredondado para 2 casas.
# Exemplos:
#   salario_liquido(2000)                         -> 1700.0
#   salario_liquido(2000, vale_transporte=False)  -> 1820.0
# USE: calcular_inss
# ---------------------------------------------------------------------------
def salario_liquido(salario_bruto: float, vale_transporte: bool = True) -> float:
    """Devolve o salário líquido após INSS e vale-transporte."""
    pass
