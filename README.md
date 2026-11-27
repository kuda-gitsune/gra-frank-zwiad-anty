# Zwiadowcy: Zasadzka na Trakcie *(nazwa robocza)*

Gra taktyczno-skradankowa w widoku **2D z góry** osadzona w uniwersum *Zwiadowców* (*Ranger's Apprentice*) Johna Flanagana (Python 3.13 + `uv`), w której Will, Halt i Horace pilnują traktu, przygotowują zasadzki oraz odróżniają legalnych podróżnych od bandytów i wrogich żołnierzy.

## Spis treści notatek

| Plik | Zakres notatek |
| --- | --- |
| [01_zalozenia_i_petla_gry.md](notatki/01_zalozenia_i_petla_gry.md) | Widok gry, główny cel, przebieg dnia i warunek przegranej |
| [02_postacie_statystyki_i_sterowanie.md](notatki/02_postacie_statystyki_i_sterowanie.md) | Will, Halt, Horace (statystyki z książek), ekwipunek i pełne sterowanie |
| [03_skradanie_walka_i_pulapki.md](notatki/03_skradanie_walka_i_pulapki.md) | System 5 podejrzeń, pewność, drzewa, cienie, peleryna, walka i pułapki |
| [04_listy_rozpoznanie_i_mikrodialogi.md](notatki/04_listy_rozpoznanie_i_mikrodialogi.md) | Gołąb z listem, meldunki do rycerzy, mikro-dialogi i licznik pomyłek |
| [05_technologia_python_i_uv.md](notatki/05_technologia_python_i_uv.md) | Python 3.13, komendy `uv`, dobór pakietów PyPI oraz struktura katalogów |
| [06_etapy_tworzenia_gry.md](notatki/06_etapy_tworzenia_gry.md) | Plan budowy gry w 6 etapach oraz drobne kwestie do potwierdzenia przed kodem |

## Najważniejsze ustalenia w skrócie

- **Widok**: 2D z góry (lot ptaka) na odcinek drogi z poboczami, drzewami, cieniami i osłonami.
- **Drużyna**: 3 przełączalne postacie (`Shift`) o różnych statystykach — **Will**, **Halt** i **Horace**.
- **Faza przygotowania**: **30 sekund** przed przejazdem na wykopanie dołów obserwacyjnych (10 s) i rozstawienie pułapek (baza 2 s lub 5 s modyfikowana przez postać).
- **Skradanie i wykrycie**: każda postać ma niezależny licznik **5 podejrzeń**; przekroczenie limitu lub atak zamienia podejrzenia w **pewność** tylko dla ujawnionej postaci.
- **Rozpoznanie i pomyłki**: przed przejazdem przylatuje gołąb z listą legalnych wozów; **5 pomyłek** (atak na sojusznika lub przepuszczenie wroga) kończy grę przyjazdem króla i śmiercią drużyny.
- **Technologia**: **Python 3.13** + **`uv`** (bez kodu na tym etapie — wyłącznie dokumentacja projektowa).
