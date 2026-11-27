# 05. Technologia: Python 3.13, `uv` i zasady projektu

## Środowisko wykonawcze

- **Język**: **Python 3.13**
- **Narzędzie do projektu i pakietów**: **`uv`** (szybko tworzy środowisko wirtualne i instaluje pakiety z PyPI kompatybilne z `pip`).

### Komendy `uv` na moment startu kodowania *(tylko notatka — jeszcze ich nie uruchamiamy)*

```powershell
uv init --python 3.13
uv add pygame-ce pydantic pyyaml pytmx
uv add --dev pytest ruff
uv run python -m gra
```

## Dobór silnika 2D (kompatybilność z Pythonem 3.13)

| Pakiet | Rola | Zalety w tym projekcie | Uwagi |
| --- | --- | --- | --- |
| **`pygame-ce`** *(zalecany)* | Główny silnik 2D | Prosty start, bardzo dobra wydajność 2D z góry, gotowe pakiety pod Pythona 3.13, łatwe rysowanie stożków wzroku, cienia i celownika | Do map z edytora Tiled warto dobrać `pytmx` |
| `arcade` (3.x) *(alternatywa)* | Silnik 2D na OpenGL | Szybsze rysowanie dużych map i efektów świetlnych przez kartę graficzną, wbudowana kamera i obsługa Tiled | Większa złożoność na start niż `pygame-ce` |

## Proponowane pakiety PyPI (`pip` / `uv add`)

| Pakiet | Zastosowanie w grze |
| --- | --- |
| **`pygame-ce`** | Okno gry, pętla klatek, grafika 2D z góry, dźwięk, obsługa `WSAD`, myszy i klawiszy akcji |
| **`pydantic`** | Walidacja (pilnowanie poprawności) statystyk Willa, Halta i Horace'a, parametrów broni (w tym dziennych użyć), pancerza/peleryny, ulepszeń za monety, łupów po wrogach, pułapek oraz dni |
| **`pyyaml`** | Przechowywanie tekstów listów od gołębia, mikro-dialogów, definicji broni, listy ulepszeń za monety, łupów z pokonanych wrogów i scenariuszy dni w prostych plikach `.yaml` poza kodem |
| **`pytmx`** | Wczytywanie map drogi 2D (warstwy traktu, drzew, cieni i osłon) przygotowanych w darmowym edytorze Tiled |
| **`pytest`** *(tylko `--dev`)* | Automatyczne sprawdzanie logiki gry (np. 5 podejrzeń na postać, czasy pułapek, rozrzut łuku, dzienne użycia broni, licznik 5 pomyłek) |
| **`ruff`** *(tylko `--dev`)* | Automatyczne sprawdzanie błędów i spójnego stylu kodu |

## Proponowana struktura folderów *(na etap pisania kodu)*

```text
antyFrank/
├── README.md
├── notatki/                # Dokumentacja projektu (*.md)
├── dane/                   # Pliki .yaml (postacie, broń, ulepszenia, pułapki, listy dni, mikro-dialogi)
├── zasoby/                 # Grafiki 2D z góry, mapy Tiled (.tmx), dźwięki (gwizdek, cięciwa)
├── src/
│   └── zwiadowcy/          # Kod gry: małe, osobne moduły (logika oddzielona od rysowania)
└── tests/                  # Testy logiki gry w pytest
```

## Zasady prowadzenia projektu (edukacja, kod i Git)

- **Projekt edukacyjny — zawsze pytać przed techniką**: przed użyciem jakiejkolwiek nowej techniki (składni Pythona, wzorca projektowego, algorytmu itp.) należy najpierw krótko ją omówić i zapytać użytkownika o zgodę.
- **Prosta i czytelna składnia**: kod piszemy jasno i bezpośrednio, tak aby był zrozumiały dla początkującego programisty amatora (bez zbędnych skrótów i skomplikowanych sztuczek).
- **Budowa modułowa**: podział programu na małe, łatwe do przyszłych zmian moduły (np. osobno postacie, bronie i ulepszenia, pułapki, skradanie/podejrzenia, listy/dialogi, rysowanie ekranu).
- **Praca z Git i commity**: każdy commit opatrujemy czytelną notatką po polsku:
  - **przy projektowaniu (`*.md`)**: commity tworzymy **rzadziej** (po większych paczkach zmian w dokumentacji),
  - **przy kodowaniu**: commity tworzymy **częściej** (po małych, działających zmianach, aby łatwo śledzić postęp w kodzie).

- **Testowanie** - na każdym etapie pośrednim twórz grywalne demo do zatwierdzenia oraz zestaw testów potwierdzający dziłanie akutlanych mechanik(kolizje, widoczność elementów. itp)
