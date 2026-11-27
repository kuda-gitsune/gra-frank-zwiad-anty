"""Główna pętla gry, obsługa klawiatury WSAD, myszy i przełączania Shift."""

import pygame

from zwiadowcy.rysowanie import rysuj_gre
from zwiadowcy.swiat import utworz_swiat
from zwiadowcy.ustawienia import (
    DOCELOWE_FPS,
    MAKS_CZAS_KLATKI,
    SZEROKOSC_OKNA,
    TYTUL_OKNA,
    WYSOKOSC_OKNA,
)


def odczytaj_kierunek_ruchu(klawisze: pygame.key.ScancodeWrapper) -> tuple[float, float]:
    """Zamienia wciśnięte klawisze WSAD na kierunek ruchu w osiach X i Y."""
    kierunek_x = 0.0
    kierunek_y = 0.0

    if klawisze[pygame.K_a]:
        kierunek_x -= 1.0
    if klawisze[pygame.K_d]:
        kierunek_x += 1.0
    if klawisze[pygame.K_w]:
        kierunek_y -= 1.0
    if klawisze[pygame.K_s]:
        kierunek_y += 1.0

    return kierunek_x, kierunek_y


def uruchom_gre() -> None:
    """Inicjuje okno pygame-ce i uruchamia główną pętlę Etapu 1."""
    pygame.init()
    ekran = pygame.display.set_mode((SZEROKOSC_OKNA, WYSOKOSC_OKNA))
    pygame.display.set_caption(TYTUL_OKNA)
    zegar = pygame.time.Clock()

    czcionka = pygame.font.SysFont("dejavusans,segoeui,arial", 20)
    czcionka_mala = pygame.font.SysFont("dejavusans,segoeui,arial", 15)
    swiat = utworz_swiat()

    dziala = True
    while dziala:
        # Czas klatki w sekundach (dt), ograniczony przed zbyt dużym skokiem.
        czas_klatki = zegar.tick(DOCELOWE_FPS) / 1000.0
        czas_klatki = min(czas_klatki, MAKS_CZAS_KLATKI)

        for zdarzenie in pygame.event.get():
            if zdarzenie.type == pygame.QUIT:
                dziala = False
            elif zdarzenie.type == pygame.KEYDOWN:
                if zdarzenie.key == pygame.K_ESCAPE:
                    dziala = False
                elif zdarzenie.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                    # Przełączamy aktywną postać (Will -> Halt -> Horace).
                    swiat.przelacz_bohatera()

        klawisze = pygame.key.get_pressed()
        kierunek_x, kierunek_y = odczytaj_kierunek_ruchu(klawisze)
        mysz_x, mysz_y = pygame.mouse.get_pos()

        swiat.aktualizuj(kierunek_x, kierunek_y, float(mysz_x), float(mysz_y), czas_klatki)
        rysuj_gre(ekran, swiat, (mysz_x, mysz_y), czcionka, czcionka_mala)
        pygame.display.flip()

    pygame.quit()
