"""Główna pętla gry i obsługa sterowania w Etapie 1."""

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
    """Zamienia wciśnięte klawisze WSAD na parę wartości od -1.0 do 1.0."""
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
    """Uruchamia okno pygame i główną pętlę dema Etapu 1."""
    pygame.init()
    ekran = pygame.display.set_mode((SZEROKOSC_OKNA, WYSOKOSC_OKNA))
    pygame.display.set_caption(TYTUL_OKNA)

    zegar = pygame.time.Clock()
    czcionka = pygame.font.SysFont("dejavusans,segoeui,arial", 20)
    czcionka_mala = pygame.font.SysFont("dejavusans,segoeui,arial", 15)

    swiat = utworz_swiat()
    dziala = True

    while dziala:
        # Czas od poprzedniej klatki w sekundach (dt), ograniczony do bezpiecznego maksimum.
        czas_klatki = zegar.tick(DOCELOWE_FPS) / 1000.0
        czas_klatki = min(czas_klatki, MAKS_CZAS_KLATKI)

        for zdarzenie in pygame.event.get():
            if zdarzenie.type == pygame.QUIT:
                dziala = False
            elif zdarzenie.type == pygame.KEYDOWN:
                if zdarzenie.key == pygame.K_ESCAPE:
                    dziala = False
                elif zdarzenie.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                    # Klawisz Shift przełącza sterowanie pomiędzy Willem, Haltem i Horacem.
                    swiat.przelacz_bohatera()

        klawisze = pygame.key.get_pressed()
        kierunek_x, kierunek_y = odczytaj_kierunek_ruchu(klawisze)
        mysz_x, mysz_y = pygame.mouse.get_pos()

        swiat.aktualizuj(kierunek_x, kierunek_y, mysz_x, mysz_y, czas_klatki)
        rysuj_gre(ekran, swiat, (mysz_x, mysz_y), czcionka, czcionka_mala)
        pygame.display.flip()

    pygame.quit()
