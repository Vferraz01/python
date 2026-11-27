# Módulo 04: Funções

Você já escreveu mais de 30 funções sem estudar o assunto a fundo. Neste módulo você vai entender **por que** elas existem e aprender os recursos que faltam: valores padrão, devolver mais de um valor, `None`, escopo, documentação e tipos.

O módulo também treina uma habilidade nova: **resolver um problema grande juntando funções pequenas**.

## 1. Por que funções existem

Imagine calcular o desconto do INSS em dez lugares diferentes de um sistema. Se a regra mudar, você precisa achar e alterar os dez lugares, e basta esquecer um para ter um bug.

Com uma função `calcular_inss`, a regra fica em **um lugar só**. Funções servem para:

- **Reaproveitar** código, em vez de copiar e colar.
- **Dar nome** a uma ideia: `calcular_inss(salario)` diz o que acontece sem que você precise ler a conta.
- **Testar em partes:** cada função pode ser testada sozinha, como você faz com o pytest.
- **Dividir um problema grande** em problemas pequenos.

## 2. Revisão: anatomia de uma função

```python
def calcular_desconto(preco, percentual):   # nome e parâmetros
    desconto = preco * percentual / 100     # corpo
    return preco - desconto                 # valor devolvido

valor = calcular_desconto(200, 10)          # chamada, com argumentos
print(valor)                                # 180.0
```

- **Parâmetros** são os nomes na definição (`preco`, `percentual`).
- **Argumentos** são os valores enviados na chamada (`200`, `10`).
- O `return` **encerra** a função na hora. Nada depois dele, no mesmo caminho, é executado.

## 3. `print` versus `return`

Essa é a confusão mais comum de quem está começando, então vale reforçar:

```python
def dobro_com_print(n):
    print(n * 2)

def dobro_com_return(n):
    return n * 2

x = dobro_com_print(5)    # mostra 10 na tela...
print(x)                  # ...mas x vale None!

y = dobro_com_return(5)   # não mostra nada...
print(y + 1)              # ...mas y vale 10, e dá para usar: 11
```

- `print` **mostra** um valor para uma pessoa ler.
- `return` **entrega** um valor para o resto do programa usar.

Uma regra prática: funções que **calculam** algo devem usar `return`. Deixe o `print` para a parte do programa que conversa com o usuário.

## 4. `None`: o valor "nada"

Uma função sem `return` (ou com `return` sozinho) devolve `None`. Foi o que apareceu nos seus testes quando o arquivo não estava salvo: a função ainda tinha só o `pass`.

`None` também é útil de propósito, para dizer "não há resposta válida":

```python
def buscar_telefone(nome):
    if nome == "Ana":
        return "1199999-0000"
    return None   # não encontrado

telefone = buscar_telefone("Carlos")
if telefone is None:
    print("Contato não encontrado")
```

Para comparar com `None`, use `is None` ou `is not None`, e não `==`.

## 5. Parâmetros com valor padrão

Um parâmetro pode ter um valor padrão, usado quando a chamada não envia nada para ele:

```python
def calcular_gorjeta(conta, percentual=10):
    return conta * percentual / 100

print(calcular_gorjeta(200))       # 20.0  (usou o padrão: 10%)
print(calcular_gorjeta(200, 15))   # 30.0  (usou o 15)
```

Regra: parâmetros **com** valor padrão vêm **depois** dos que não têm.

```python
def f(a=1, b):    # ERRO: parâmetro sem padrão depois de um com padrão
```

## 6. Argumentos nomeados

Na chamada, dá para dizer **o nome** do parâmetro. Isso deixa o código mais claro, principalmente com valores `True` ou `False`:

```python
calcular_frete(150, True)              # o que é esse True?
calcular_frete(150, expresso=True)     # muito mais claro
```

Com nomes, a ordem não importa:

```python
calcular_desconto(percentual=10, preco=200)   # funciona
```

## 7. Devolvendo mais de um valor

Separe os valores por vírgula no `return`:

```python
def dividir_conta(total, pessoas):
    por_pessoa = total // pessoas
    sobra = total % pessoas
    return por_pessoa, sobra

valor, resto = dividir_conta(100, 3)
print(valor)   # 33
print(resto)   # 1
```

Na prática, o Python devolve uma **tupla**: um grupo de valores entre parênteses, como `(33, 1)`. Na linha `valor, resto = ...`, ele "desempacota" a tupla em duas variáveis. Vamos estudar tuplas a fundo no módulo 05; por enquanto, basta saber que:

```python
print(dividir_conta(100, 3))   # (33, 1)
```

## 8. Funções chamando funções

É aqui que funções mostram sua força: resolver um problema grande juntando funções pequenas, cada uma testada e confiável.

```python
def eh_vogal(letra):
    return letra.lower() in "aeiou"

def contar_vogais(texto):
    total = 0
    for letra in texto:
        if eh_vogal(letra):     # usa a outra função
            total += 1
    return total
```

`contar_vogais` não precisa saber **como** se descobre se uma letra é vogal: ela confia em `eh_vogal`. Se a regra mudar (por exemplo, para aceitar vogais com acento), só `eh_vogal` precisa mudar.

Repare também que `if eh_vogal(letra):` se lê quase como português. Funções com bons nomes tornam o código autoexplicativo.

## 9. Escopo: onde uma variável existe

Uma variável criada **dentro** de uma função só existe lá dentro. Ela é **local**:

```python
def calcular():
    resultado = 42
    return resultado

calcular()
print(resultado)   # ERRO: NameError, resultado não existe aqui fora
```

Por isso, para usar o resultado de uma função, você precisa do `return`, e de guardar o valor em uma variável na chamada:

```python
resultado = calcular()   # agora sim
```

Uma consequência boa: duas funções podem ter variáveis com o mesmo nome sem nenhum conflito, porque cada uma tem o seu espaço.

**Sobre o hábito de dar a uma variável o nome da própria função:** dentro de `def soma(a, b):`, a linha `soma = a + b` cria uma variável **local** chamada `soma`, que esconde a função `soma` dali em diante, dentro dela. Num exemplo pequeno não quebra nada, mas, quando uma função precisar chamar a si mesma (recursão, na fase 2), isso causa um erro difícil de entender.

## 10. Documentando funções: docstrings e tipos

Código profissional é escrito para **pessoas** lerem. Duas ferramentas ajudam muito.

**Docstring:** um texto entre três aspas logo abaixo do `def`, explicando o que a função faz:

```python
def calcular_gorjeta(conta, percentual=10):
    """Devolve o valor da gorjeta sobre o total da conta."""
    return conta * percentual / 100
```

**Dicas de tipo (type hints):** indicam o tipo esperado de cada parâmetro e do resultado:

```python
def calcular_gorjeta(conta: float, percentual: float = 10) -> float:
    """Devolve o valor da gorjeta sobre o total da conta."""
    return conta * percentual / 100
```

- `conta: float` quer dizer "espero um número decimal".
- `-> float` quer dizer "esta função devolve um número decimal".

O Python **não verifica** esses tipos ao rodar: eles servem como documentação, e o VS Code os usa para avisar de erros e completar código. Ao passar o mouse sobre uma função com docstring e tipos, o VS Code mostra tudo isso.

Por que isso importa para a sua meta: em engenharia de IA, os tipos são usados o tempo todo. Bibliotecas como **Pydantic** e **FastAPI** usam essas dicas para validar dados, e é com elas que se descreve para um modelo de linguagem quais ferramentas ele pode usar. A partir deste módulo, todos os exercícios vêm com tipos.

Tipos que você vai ver neste módulo:

| Dica | Significado |
|---|---|
| `int`, `float`, `str`, `bool` | os tipos que você já conhece |
| `tuple[int, int]` | uma tupla com dois inteiros |
| `tuple[int, int] \| None` | uma tupla de dois inteiros **ou** `None` |

## Exercícios

Os exercícios estão em `exercicios_04.py`. Para conferir:

```bash
pytest fase1_fundamentos/04_funcoes -v
```

Este módulo tem uma regra nova: alguns exercícios **precisam** usar funções de exercícios anteriores. Os testes verificam isso: se você copiar a lógica em vez de chamar a função, o teste falha.
