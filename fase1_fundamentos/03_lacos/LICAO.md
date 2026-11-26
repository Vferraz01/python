# Módulo 03: Laços de repetição

Imagine que você precisa somar os números de 1 a 1000. Escrever `1 + 2 + 3 + ... + 1000` à mão é impossível na prática.
Um **laço** (ou *loop*) repete um bloco de código quantas vezes for preciso.

Com variáveis, condicionais e laços, você tem as três peças básicas de **qualquer** algoritmo.

## 1. `for` com `range`: repetir um número conhecido de vezes

```python
for i in range(5):
    print(i)
```

Saída:

```
0
1
2
3
4
```

- `range(5)` gera os números de **0 até 4**. O 5 fica de fora.
- A cada volta (chamada de **iteração**), a variável `i` recebe o próximo número.
- O bloco recuado roda uma vez por iteração.

`range` tem três formas:

| Forma | Gera | Exemplo | Resultado |
|---|---|---|---|
| `range(fim)` | de 0 até fim − 1 | `range(4)` | 0, 1, 2, 3 |
| `range(inicio, fim)` | de inicio até fim − 1 | `range(2, 6)` | 2, 3, 4, 5 |
| `range(inicio, fim, passo)` | pulando de `passo` em `passo` | `range(0, 10, 3)` | 0, 3, 6, 9 |

**Atenção:** o `fim` nunca entra. Para ir de 1 até 10 **incluindo** o 10, use `range(1, 11)`. Esse detalhe causa muitos erros.

Também dá para contar de trás para frente com passo negativo: `range(5, 0, -1)` gera 5, 4, 3, 2, 1.

## 2. O padrão acumulador

É o padrão mais importante deste módulo. Para somar vários valores:

1. Crie uma variável **antes** do laço, com o valor inicial.
2. **Dentro** do laço, atualize essa variável.
3. **Depois** do laço, use o resultado.

```python
def soma_de_1_a_100():
    total = 0                      # 1. começa em zero
    for numero in range(1, 101):
        total = total + numero     # 2. acumula
    return total                   # 3. usa o resultado (fora do laço!)
```

Repare no recuo do `return`: ele está **fora** do `for`. Se estivesse dentro, a função devolveria o resultado já na primeira volta, e o laço pararia.

Atalhos úteis para atualizar variáveis:

```python
total += numero    # o mesmo que: total = total + numero
contador += 1      # o mesmo que: contador = contador + 1
produto *= 2       # o mesmo que: produto = produto * 2
```

**Qual deve ser o valor inicial?** Depende da operação:
- para **somar**, comece com `0` (somar 0 não muda nada);
- para **multiplicar**, comece com `1` (multiplicar por 0 zeraria tudo);
- para **montar um texto**, comece com `""` (texto vazio).

## 3. O padrão contador

Igual ao acumulador, mas soma 1 só quando uma condição é verdadeira. É aqui que laços e condicionais se encontram:

```python
def contar_multiplos_de_3(limite):
    contador = 0
    for numero in range(1, limite + 1):
        if numero % 3 == 0:
            contador += 1
    return contador

print(contar_multiplos_de_3(10))   # 3  (são o 3, o 6 e o 9)
```

## 4. `for` em textos

O `for` também percorre um texto, letra por letra:

```python
for letra in "Ana":
    print(letra)
# A
# n
# a
```

Duas ferramentas úteis com textos:

```python
"Olá".lower()          # "olá"  (tudo em minúsculas)
"Olá".upper()          # "OLÁ"  (tudo em maiúsculas)

"a" in "aeiou"         # True:  "a" aparece dentro de "aeiou"
"b" in "aeiou"         # False
```

Montando um texto aos poucos:

```python
resultado = ""
for letra in "abc":
    resultado = resultado + letra.upper()
print(resultado)       # ABC
```

Para quebrar linha dentro de um texto, use `\n`:

```python
print("linha 1\nlinha 2")
# linha 1
# linha 2
```

## 5. `while`: repetir enquanto uma condição for verdadeira

Use `while` quando você **não sabe** quantas voltas o laço vai dar, apenas quando ele deve parar.

```python
saldo = 1000
meses = 0
while saldo > 0:
    saldo -= 300
    meses += 1
print(meses)   # 4
```

O Python testa a condição **antes de cada volta**. Quando ela fica falsa, o laço termina.

**Cuidado com o laço infinito.** Se nada dentro do `while` muda a condição, ele nunca para:

```python
contador = 0
while contador < 5:
    print(contador)
    # esqueceu do: contador += 1  -> roda para sempre!
```

Se o seu programa travar, aperte **`Ctrl+C`** no terminal para interromper.

Lembra do `% 10` e do `// 10` do módulo 01? Com `while`, dá para percorrer um número dígito por dígito:

```python
numero = 2026
while numero > 0:
    print(numero % 10)    # mostra o último dígito
    numero = numero // 10 # remove o último dígito
# 6
# 2
# 0
# 2
```

## 6. `break`: sair do laço antes da hora

```python
for numero in range(2, 100):
    if numero % 7 == 0:
        print(f"Primeiro múltiplo de 7: {numero}")
        break     # para o laço aqui
```

Dentro de uma função, um `return` dentro do laço também encerra tudo, e muitas vezes é mais claro:

```python
def tem_letra_a(texto):
    for letra in texto:
        if letra == "a":
            return True    # achou: nem precisa olhar o resto
    return False           # percorreu tudo e não achou
```

Esse padrão ("procure; se achar, devolva logo; se terminar o laço sem achar, devolva o contrário") vai te ajudar no exercício do número primo.

## 7. Teste de mesa: a ferramenta mais poderosa para treinar lógica

Quando um laço não fizer o que você espera, **simule à mão**. Faça uma tabela com uma coluna por variável e anote o valor a cada volta.

Exemplo para `soma_de_1_a_100`, olhando só as 4 primeiras voltas:

| Volta | `numero` | `total` (depois da linha) |
|---|---|---|
| antes | – | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 6 |
| 4 | 4 | 10 |

Outra opção é colocar um `print` dentro do laço para ver os valores mudando:

```python
for numero in range(1, 5):
    total += numero
    print(f"numero={numero}, total={total}")
```

Remova os `print` de depuração quando terminar.

Programadores experientes fazem testes de mesa o tempo todo, inclusive em entrevistas técnicas, onde é comum programar no quadro branco sem computador.

## Exercícios

Os exercícios estão em `exercicios_03.py`. Para conferir:

```bash
pytest fase1_fundamentos/03_lacos -v
```

Os exercícios 1 a 6 usam `for`, do 7 ao 10 o `while` é mais natural, e o 11 e o 12 juntam tudo.
