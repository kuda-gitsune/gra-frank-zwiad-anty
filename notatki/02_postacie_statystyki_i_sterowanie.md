# 02. Postacie, statystyki i sterowanie

## Drużyna

Gracz przełącza się pomiędzy trzema bohaterami klawiszem `Shift`:

- **Will (Will Treaty)** — główny bohater, młody zwiadowca: nosi **pelerynę zwiadowcy** (bez zbroi), walczy zestawem **saksa + nóż do rzucania** (traktowanym jako jedność) oraz łukiem; nie posiada sztyletu. Najszybszy, najzwinniejszy, świetny w wspinaczce i szybkim przemieszczaniu się między osłonami.
- **Halt (Halt O'Carrick)** — mentor Willa i mistrz zwiadowców: nosi **pelerynę zwiadowcy** (bez zbroi), walczy zestawem **saksa + nóż do rzucania** (traktowanym jako jedność) oraz łukiem; nie posiada sztyletu. Niezrównany łucznik, najlepiej wykorzystuje cień i pelerynę, najszybciej rozstawia pułapki.
- **Horace (Horace Altman)** — rycerz / uczeń Szkoły Rycerskiej (nie jest zwiadowcą): **nie ma peleryny**, za to nosi **zbroję** (wysoka ochrona kosztem skradania i uników). Domyślnie **nie ma łuku ani noża do rzucania** — walczy **mieczem rycerskim** oraz **sztyletem** (którym można rzucać).

## Statystyki na podstawie książek *Zwiadowcy*

Skala poglądowa **1–10** (1 = bardzo słabo, 10 = poziom mistrzowski):

| Cecha | Will | Halt | Horace | Wpływ na rozgrywkę |
| --- | :---: | :---: | :---: | --- |
| Szybkość poruszania | **9** | 7 | 6 | Prędkość biegu po terenie i zajmowania pozycji |
| Walka z łuku (celność i skupianie) | 8 | **10** | 3 | Tempo zwężania rozrzutu przy naciąganiu i rozrzut bazowy |
| Walka wręcz (saksa / miecz / sztylet) | 7 | 8 | **10** | Obrażenia w zwarciu (Horace ma wyraźny bonus) |
| Obrona / parowanie i zdrowie | 6 | 6 | **10** | Rola zbroi Horace'a vs brak zbroi u zwiadowców; skuteczność parowania `PPM` |
| Skradanie i peleryna | 9 | **10** | 3 | Tylko Will i Halt mają pelerynę; brak peleryny i ciężka zbroja utrudniają skradanie Horace'owi |
| Uniki i turlanie (`E` / `PPM`) | **10** | 8 | 4 | Zasięg i czas odnowienia uniku/turlania |
| Wspinaczka na drzewa | **10** | 8 | 3 | Czas wejścia/zejścia z drzewa |
| Czas stawiania pułapki (mnożnik) | `x1,0` | **`x0,7`** | `x1,5` | Modyfikator czasu bazowego pułapki (2 s lub 5 s) |
| Biegłość w typie broni | Saksa / łuk | Saksa / łuk | Miecz / sztylet | Każda postać ma inną sprawność z danym orężem (np. Halt z mieczem Horace'a radzi sobie słabiej niż z saksą) |

## Ekwipunek startowy, pancerz i limity

| Przedmiot | Will | Halt | Horace | Uwagi |
| --- | :---: | :---: | :---: | --- |
| Ochrona / maskowanie | Peleryna zwiadowcy *(brak zbroi)* | Peleryna zwiadowcy *(brak zbroi)* | Zbroja rycerska *(brak peleryny)* | Peleryna ukrywa w bezruchu/wolnym ruchu; zbroja zmniejsza otrzymywane obrażenia |
| Broń główna (biała) | Zestaw noży: **saksa + nóż do rzucania** *(jedność)* | Zestaw noży: **saksa + nóż do rzucania** *(jedność)* | **Miecz rycerski** | Atak wręcz kliknięciem `LPM`; ograniczona liczba użyć na dzień |
| Broń dodatkowa | Brak sztyletu *(nóż jest częścią zestawu z saksą)* | Brak sztyletu *(nóż jest częścią zestawu z saksą)* | **Sztylet** *(brak domyślnego noża do rzucania)* | Sztyletem można rzucać pod `F` |
| Broń dystansowa | Łuk (12 strzał na przejazd) | Łuk (12 strzał na przejazd) | **Brak domyślnie** | Horace może założyć zdobyczny lub przekazany łuk, ale ma karę do celności (`3/10`) |
| Łopata | 5 użyć | 5 użyć | 5 użyć | Wykopanie punktu obserwacyjnego trwa 10 s |
| Pułapki | 3 użycia | 3 użycia | 3 użycia | Każda pułapka jest jednorazowa |

### Użycia broni na dzień i przekazywanie broni

- **Dzienne użycia broni**: każda broń ma określoną **liczbę użyć na dzień** (każdy cios, parowanie, strzał lub rzut zużywa użycie). Po wyczerpaniu użyć w trakcie dnia trzeba zmienić broń na zapasową, wymienić ją po przejeździe na zdobyczną po pokonanych wrogach albo zwiększyć limit użyć poprzez ulepszenie za monety. Użycia odnawiają się kolejnego dnia.
- **Podnoszenie rzuconej broni**: rzucony nóż do rzucania, saksę lub sztylet można podnieść z ziemi po rzucie (`Spacja`).
- **Przekazywanie broni pod koniec dnia**: między członkami drużyny można przekazywać oręż (np. oddać miecz Horace'a Haltowi), ale skuteczność w walce zawsze zależy od biegłości danej postaci w danym typie broni.

## Sterowanie

| Klawisz / Mysz | Działanie |
| --- | --- |
| `W` `A` `S` `D` | Poruszanie się aktywną postacią |
| `Mysz` | Celowanie (kierunek patrzenia, celownik łuku, kierunek rzutu i ciosu) |
| `LPM` *(przytrzymanie → puszczenie)* z łukiem | Naciąganie cięciwy i zmniejszanie rozrzutu; puszczenie oddaje strzał |
| `LPM` *(kliknięcie)* z bronią białą / bez broni | Atak wręcz (cios saksą, mieczem, sztyletem lub walka pięściami po wyrzuceniu ostrzy) |
| `PPM` | Zawsze unik lub parowanie |
| `E` | Turlanie (szybkie przemieszczenie między osłonami) |
| `F` | Z zestawem noży zwiadowcy: rzut nożem do rzucania (szybki); przy samej saksie: wolniejszy rzut saksą; ze sztyletem Horace'a: rzut sztyletem; z łukiem: szybki strzał |
| `G` | Gwizdanie — sygnał dla pozostałych towarzyszy (Willa / Halta / Horace'a) do ataku |
| `Q` | Zmiana broni (Will i Halt: zestaw noży ↔ łuk; Horace domyślnie: miecz rycerski ↔ sztylet oraz ew. zdobyczna/przekazana broń) |
| `Shift` | Przełączanie aktywnej postaci (Will ↔ Halt ↔ Horace; poprzednia kończy w tle rozpoczęte kopanie/pułapkę) |
| `Spacja` | Używanie / interakcja (wspinaczka na drzewo, zejście/zeskok z drzewa, wejście/wyjście z dołka, kopanie punktu obserwacyjnego z łopatą, rozstawienie pułapki, podniesienie rzuconej broni, pomoc towarzyszowi z wilczego dołu) |
| `1` | Szybki powrót do aktualnej broni po użyciu `2` (pułapka) lub `3` (łopata) |
| `2` | Wybór trybu przygotowywania pułapki |
| `3` | Wybór łopaty (przygotowywanie punktu obserwacyjnego) |
| `C` | Narzucenie lub zdjęcie peleryny zwiadowcy *(wyłącznie Will i Halt; Horace nie ma peleryny)* |
| `Tab` | Otwarcie / schowanie listu od gołębia z wykazem legalnych wozów |
| `R` | Wysłanie gołębia z meldunkiem do rycerzy (na wskazaną rozpoznaną grupę na drodze) |
| `Kółko myszy` lub `X` | Przełączanie rodzaju pułapki podczas aktywnego trybu `2` |
