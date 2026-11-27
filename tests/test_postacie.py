"""Testy jednostkowe dla bohaterów: szybkość, ruch po skosie, granice i celowanie."""

import math

import pytest

from zwiadowcy.postacie import Bohater, utworz_druzyne


def test_predkosci_bohaterow_zgodnie_z_ksiazkami() -> None:
    """Will powinien być najszybszy, Halt pośrodku, a opancerzony Horace najwolniejszy."""
    druzyna = utworz_druzyne()
    will = druzyna[0]
    halt = druzyna[1]
    horace = druzyna[2]

    assert will.imie == "Will"
    assert halt.imie == "Halt"
    assert horace.imie == "Horace"
    assert will.predkosc_px() > halt.predkosc_px() > horace.predkosc_px()


def test_ruch_w_prawo_zalezy_od_czasu_klatki() -> None:
    """Ruch w prawo przez pół sekundy przesuwa X o połowę prędkości na sekundę."""
    will = utworz_druzyne()[0]
    start_x = will.x
    start_y = will.y

    will.porusz(1.0, 0.0, 0.5, 1200.0, 720.0)

    oczekiwany_x = start_x + will.predkosc_px() * 0.5
    assert will.x == pytest.approx(oczekiwany_x)
    assert will.y == pytest.approx(start_y)


def test_ruch_po_skosie_ma_te_sama_predkosc_co_prosto() -> None:
    """Wyrównanie przez math.hypot sprawia, że ruch W + D nie przyspiesza postaci."""
    will = utworz_druzyne()[0]
    start_x = will.x
    start_y = will.y

    will.porusz(1.0, 1.0, 1.0, 1200.0, 720.0)

    przesuniecie_x = will.x - start_x
    przesuniecie_y = will.y - start_y
    przebyty_dystans = math.hypot(przesuniecie_x, przesuniecie_y)

    assert przebyty_dystans == pytest.approx(will.predkosc_px())


def test_bohater_nie_wychodzi_poza_granice_mapy() -> None:
    """Długi ruch poza krawędzie zatrzymuje środek bohatera w odległości promienia."""
    bohater = Bohater(
        imie="Testowy",
        rola="Zwiadowca",
        x=100.0,
        y=100.0,
        szybkosc_statystyka=9,
        promien=18.0,
        kolor=(40, 125, 72),
        ksztalt="kolo",
    )

    bohater.porusz(-1.0, -1.0, 10.0, 1200.0, 720.0)
    assert bohater.x == pytest.approx(18.0)
    assert bohater.y == pytest.approx(18.0)

    bohater.porusz(1.0, 1.0, 10.0, 1200.0, 720.0)
    assert bohater.x == pytest.approx(1200.0 - 18.0)
    assert bohater.y == pytest.approx(720.0 - 18.0)


def test_celowanie_mysza_ustawia_poprawny_kat() -> None:
    """Kąt patrzenia wyznaczony przez math.atan2 zgadza się we wszystkich czterech kierunkach."""
    will = utworz_druzyne()[0]

    will.ustaw_kierunek_patrzenia(will.x + 100.0, will.y)
    assert will.kat_patrzenia == pytest.approx(0.0)

    will.ustaw_kierunek_patrzenia(will.x, will.y + 100.0)
    assert will.kat_patrzenia == pytest.approx(math.pi / 2.0)

    will.ustaw_kierunek_patrzenia(will.x - 100.0, will.y)
    assert will.kat_patrzenia == pytest.approx(math.pi)

    will.ustaw_kierunek_patrzenia(will.x, will.y - 100.0)
    assert will.kat_patrzenia == pytest.approx(-math.pi / 2.0)
