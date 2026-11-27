# 05. Technologia: Python 3.13, `uv` i pakiety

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
| **`pydantic`** | Walidacja (pilnowanie poprawności) statystyk Willa, Halta i Horace'a, parametrów pułapek oraz konfiguracji dni |
| **`pyyaml`** | Przechowywanie tekstów listów od gołębia, mikro-dialogów i scenariuszy dni w czytelnych plikach `.yaml` poza kodem |
| **`pytmx`** | Wczytywanie map drogi 2D (warstwy traktu, drzew, cieni i osłon) przygotowanych w darmowym edytorze Tiled |
| **`pytest`** *(tylko `--dev`)* | Automatyczne testy logiki gry (np. 5 podejrzeń na postać, czasy pułapek, rozrzut łuku, licznik 5 pomyłek) |
| **`ruff`** *(tylko `--dev`)* | Automatyczne sprawdzanie błędów i spójnego stylu kodu |

## Proponowana struktura folderów *(na etap pisania kodu)*

```text
antyFrank/
├── README.md
├── notatki/                # Dokumentacja projektu (*.md)
├── dane/                   # Pliki .yaml (postacie, pułapki, listy dni, mikro-dialogi)
├── zasoby/                 # Grafiki 2D z góry, mapy Tiled (.tmx), dźwięki (gwizdek, cięciwa)
├── src/
│   └── zwiadowcy/          # Kod gry: logika (podejrzenia, walka, listy) oddzielona od rysowania
└── tests/                  # Testy logiki gry w pytest
```
