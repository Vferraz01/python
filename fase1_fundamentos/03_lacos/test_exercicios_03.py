"""Testes do Módulo 03. Não edite este arquivo."""

from exercicios_03 import (
    contar_pares,
    contar_vogais,
    eh_primo,
    fatorial,
    fizzbuzz,
    inverter_texto,
    mdc,
    meses_para_meta,
    potencia,
    soma_ate,
    soma_digitos,
    tabuada,
)


def test_01_soma_ate():
    assert soma_ate(5) == 15
    assert soma_ate(1) == 1
    assert soma_ate(0) == 0
    assert soma_ate(100) == 5050


def test_02_fatorial():
    assert fatorial(5) == 120
    assert fatorial(1) == 1
    assert fatorial(0) == 1
    assert fatorial(10) == 3628800


def test_03_contar_pares():
    assert contar_pares(1, 10) == 5
    assert contar_pares(2, 2) == 1
    assert contar_pares(3, 3) == 0
    assert contar_pares(0, 4) == 3
    assert contar_pares(7, 12) == 3


def test_04_contar_vogais():
    assert contar_vogais("BANANA") == 3
    assert contar_vogais("Python") == 1
    assert contar_vogais("Engenharia de IA") == 8
    assert contar_vogais("") == 0
    assert contar_vogais("xyz") == 0


def test_05_inverter_texto():
    assert inverter_texto("python") == "nohtyp"
    assert inverter_texto("Ana") == "anA"
    assert inverter_texto("a") == "a"
    assert inverter_texto("") == ""


def test_06_tabuada():
    esperado = (
        "3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n3 x 5 = 15\n"
        "3 x 6 = 18\n3 x 7 = 21\n3 x 8 = 24\n3 x 9 = 27\n3 x 10 = 30"
    )
    assert tabuada(3) == esperado
    assert tabuada(7).startswith("7 x 1 = 7\n")
    assert tabuada(7).endswith("7 x 10 = 70")


def test_07_soma_digitos():
    assert soma_digitos(2026) == 10
    assert soma_digitos(7) == 7
    assert soma_digitos(0) == 0
    assert soma_digitos(999) == 27
    assert soma_digitos(1000) == 1


def test_08_potencia():
    assert potencia(2, 10) == 1024
    assert potencia(3, 3) == 27
    assert potencia(5, 0) == 1
    assert potencia(7, 1) == 7


def test_09_eh_primo():
    assert eh_primo(2) is True
    assert eh_primo(3) is True
    assert eh_primo(7) is True
    assert eh_primo(97) is True
    assert eh_primo(1) is False
    assert eh_primo(0) is False
    assert eh_primo(9) is False
    assert eh_primo(25) is False
    assert eh_primo(100) is False


def test_10_mdc():
    assert mdc(12, 18) == 6
    assert mdc(18, 12) == 6
    assert mdc(17, 5) == 1
    assert mdc(100, 75) == 25
    assert mdc(7, 7) == 7


def test_11_fizzbuzz():
    assert fizzbuzz(1) == "1"
    assert fizzbuzz(5) == "1, 2, Fizz, 4, Buzz"
    assert fizzbuzz(15) == (
        "1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, FizzBuzz"
    )


def test_12_meses_para_meta():
    assert meses_para_meta(100, 0, 1000) == 10
    assert meses_para_meta(1000, 1, 5000) == 5
    assert meses_para_meta(500, 0.5, 500) == 1
    assert meses_para_meta(300, 2, 10000) == 26
