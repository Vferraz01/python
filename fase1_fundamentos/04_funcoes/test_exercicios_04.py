"""Testes do Módulo 04. Não edite este arquivo."""

import exercicios_04 as ex


def espiao(monkeypatch, nome_funcao):
    """Troca uma função do exercício por uma cópia que registra as chamadas.

    A função original continua funcionando: o espião só anota que ela foi
    usada. É assim que os testes conferem os exercícios marcados com "USE".
    """
    original = getattr(ex, nome_funcao)
    chamadas = []

    def funcao_espia(*args, **kwargs):
        chamadas.append(args)
        return original(*args, **kwargs)

    monkeypatch.setattr(ex, nome_funcao, funcao_espia)
    return chamadas


def test_01_area_circulo():
    assert ex.area_circulo(2) == 12.57
    assert ex.area_circulo(1) == 3.14
    assert ex.area_circulo(10) == 314.16
    assert ex.area_circulo(2, pi=3) == 12.0


def test_02_saudacao_formal():
    assert ex.saudacao_formal("Ana") == "Bom dia, Sr(a). Ana!"
    assert ex.saudacao_formal("Ana", titulo="Dra.") == "Bom dia, Dra. Ana!"
    assert ex.saudacao_formal("Carlos", "Prof.") == "Bom dia, Prof. Carlos!"


def test_03_menor_e_maior():
    assert ex.menor_e_maior(4, 9, 1) == (1, 9)
    assert ex.menor_e_maior(1, 4, 9) == (1, 9)
    assert ex.menor_e_maior(9, 1, 4) == (1, 9)
    assert ex.menor_e_maior(5, 5, 5) == (5, 5)
    assert ex.menor_e_maior(0, -3, 2) == (-3, 2)
    menor, maior = ex.menor_e_maior(7, 2, 5)
    assert menor == 2
    assert maior == 7


def test_04_dividir():
    assert ex.dividir(17, 5) == (3, 2)
    assert ex.dividir(10, 2) == (5, 0)
    assert ex.dividir(3, 7) == (0, 3)
    assert ex.dividir(10, 0) is None
    assert ex.dividir(0, 0) is None


def test_05_contar_caractere():
    assert ex.contar_caractere("Banana", "a") == 3
    assert ex.contar_caractere("Banana", "b") == 0
    assert ex.contar_caractere("Banana", "b", ignorar_maiusculas=True) == 1
    assert ex.contar_caractere("Arara", "a") == 2
    assert ex.contar_caractere("Arara", "a", ignorar_maiusculas=True) == 3
    assert ex.contar_caractere("ARARA", "a", ignorar_maiusculas=True) == 3
    assert ex.contar_caractere("", "a") == 0


def test_06_limpar_texto():
    assert ex.limpar_texto("Ame a Ema") == "ameaema"
    assert ex.limpar_texto("  Oi  ") == "oi"
    assert ex.limpar_texto("PYTHON") == "python"
    assert ex.limpar_texto("") == ""


def test_07_eh_palindromo(monkeypatch):
    chamadas = espiao(monkeypatch, "limpar_texto")
    assert ex.eh_palindromo("Ame a ema") is True
    assert ex.eh_palindromo("A torre da derrota") is True
    assert ex.eh_palindromo("ovo") is True
    assert ex.eh_palindromo("Python") is False
    assert ex.eh_palindromo("ab") is False
    assert chamadas, "eh_palindromo deve USAR a função limpar_texto"


def test_08_eh_primo():
    assert ex.eh_primo(2) is True
    assert ex.eh_primo(97) is True
    assert ex.eh_primo(1) is False
    assert ex.eh_primo(0) is False
    assert ex.eh_primo(91) is False


def test_09_proximo_primo(monkeypatch):
    chamadas = espiao(monkeypatch, "eh_primo")
    assert ex.proximo_primo(7) == 11
    assert ex.proximo_primo(1) == 2
    assert ex.proximo_primo(0) == 2
    assert ex.proximo_primo(13) == 17
    assert ex.proximo_primo(89) == 97
    assert chamadas, "proximo_primo deve USAR a função eh_primo"


def test_10_contar_primos_ate(monkeypatch):
    chamadas = espiao(monkeypatch, "eh_primo")
    assert ex.contar_primos_ate(10) == 4
    assert ex.contar_primos_ate(1) == 0
    assert ex.contar_primos_ate(2) == 1
    assert ex.contar_primos_ate(100) == 25
    assert chamadas, "contar_primos_ate deve USAR a função eh_primo"


def test_11_calcular_inss():
    assert ex.calcular_inss(1000) == 75.0
    assert ex.calcular_inss(1500) == 112.5
    assert ex.calcular_inss(2000) == 180.0
    assert ex.calcular_inss(3000) == 270.0
    assert ex.calcular_inss(4500) == 540.0
    assert ex.calcular_inss(5000) == 700.0


def test_12_salario_liquido(monkeypatch):
    chamadas = espiao(monkeypatch, "calcular_inss")
    assert ex.salario_liquido(2000) == 1700.0
    assert ex.salario_liquido(2000, vale_transporte=False) == 1820.0
    assert ex.salario_liquido(5000) == 4000.0
    assert ex.salario_liquido(1000, False) == 925.0
    assert chamadas, "salario_liquido deve USAR a função calcular_inss"
