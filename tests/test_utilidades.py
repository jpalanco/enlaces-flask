import pytest

from app.utilidades.acentos import sin_acentos
from app.utilidades.agrupar import agrupar_por
from app.utilidades.aplanar import aplanar
from app.utilidades.bytes import formatear_bytes
from app.utilidades.camel import camel_a_snake, snake_a_camel
from app.utilidades.clamp import clamp
from app.utilidades.conjuntos import interseccion, union
from app.utilidades.contar import contar_palabras, contar_vocales
from app.utilidades.diferencia import diferencia, diferencia_simetrica
from app.utilidades.duracion import duracion_legible
from app.utilidades.pares import es_par
from app.utilidades.fibonacci import fibonacci
from app.utilidades.iniciales import iniciales
from app.utilidades.invertir import invertir
from app.utilidades.mediana import mediana
from app.utilidades.palindromo import es_palindromo
from app.utilidades.particion import particion
from app.utilidades.porcentaje import porcentaje
from app.utilidades.primos import es_primo
from app.utilidades.recorte import recortar
from app.utilidades.repeticiones import contar_repeticiones
from app.utilidades.slug import slug
from app.utilidades.titulo import capitalizar_titulo
from app.utilidades.trozos import en_trozos
from app.utilidades.unicos import unicos


@pytest.mark.parametrize("texto, esperado", [
    ("hola mundo", "hola-mundo"),
    ("¿Qué es un embedding?", "que-es-un-embedding"),
    ("  espacios  ", "espacios"),
])
def test_slug(texto, esperado):
    assert slug(texto) == esperado


def test_recortar():
    assert recortar("hola", 10) == "hola"
    assert recortar("hola mundo", 4) == "hola…"
    assert recortar("hola mundo", 4, sufijo="") == "hola"


def test_camel():
    assert snake_a_camel("mi_variable_larga") == "miVariableLarga"
    assert camel_a_snake("miVariableLarga") == "mi_variable_larga"


def test_contar():
    assert contar_palabras("uno dos tres") == 3
    assert contar_vocales("Murciélago") == 5


def test_palindromo():
    assert es_palindromo("Anita lava la tina")
    assert not es_palindromo("hola mundo")


def test_iniciales():
    assert iniciales("José Ramón Palanco") == "J. R. P."
    assert iniciales("") == ""


def test_sin_acentos():
    assert sin_acentos("canción") == "cancion"


def test_clamp():
    assert clamp(15, 0, 10) == 10
    assert clamp(-3, 0, 10) == 0
    assert clamp(5, 0, 10) == 5


def test_porcentaje():
    assert porcentaje(1, 4) == 25.0
    assert porcentaje(3, 0) == 0.0


def test_primos():
    assert [n for n in range(2, 20) if es_primo(n)] == [2, 3, 5, 7, 11, 13, 17, 19]


def test_mediana():
    assert mediana([3, 1, 2]) == 2
    assert mediana([4, 1, 3, 2]) == 2.5


def test_fibonacci():
    assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_listas():
    assert unicos([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert aplanar([[1, 2], [3], []]) == [1, 2, 3]
    assert en_trozos([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert agrupar_por(["ana", "luis", "antonio"], len) == {3: ["ana"], 4: ["luis"], 7: ["antonio"]}
    assert particion([1, 2, 3, 4], es_par) == ([2, 4], [1, 3])


def test_conjuntos():
    assert interseccion([1, 2, 3], [2, 3, 4]) == [2, 3]
    assert union([1, 2], [2, 3]) == [1, 2, 3]
    assert diferencia([1, 2, 3], [2]) == [1, 3]
    assert diferencia_simetrica([1, 2], [2, 3]) == [1, 3]


def test_texto():
    assert capitalizar_titulo("hola mundo cruel") == "Hola Mundo Cruel"
    assert invertir("hola") == "aloh"
    assert contar_repeticiones("aab") == {"a": 2, "b": 1}


def test_formato():
    assert formatear_bytes(0) == "0 B"
    assert formatear_bytes(1536) == "1.5 KB"
    assert duracion_legible(3723) == "1 h 2 min 3 s"
