# 03. Skradanie, walka i pułapki

## System podejrzeń i pewności

- **Licznik na postać**: każda postać (Will, Halt, Horace) ma własny, niezależny licznik **5 podejrzeń** (`0` do `5`).
- **Niezależność wykrycia**: ujawnienie jednej postaci **nie zdradza** pozostałych.
  - *Przykład*: jeśli Horace zaatakuje lub wyczerpie swoje 5 podejrzeń, przejeżdżający mają **pewność** co do Horace'a, ale nadal nie wiedzą o istnieniu ukrytego Halta ani Willa.
- **Przejście podejrzeń w pewność** następuje, gdy:
  1. licznik podejrzeń danej postaci osiągnie lub przekroczy **5**, albo
  2. dana postać **zaatakuje** (również strzelając z ukrycia na drzewie).
- **Reakcja przejeżdżających po osiągnięciu pewności**:
  - **Wrogowie**: atakują ujawnioną postać albo przechodzą w **formację obronną** (np. zasłaniają się tarczami lub kryją za wozem, gdy ostrzał idzie z drzewa i nie widzą strzelca z ziemi).
  - **Niejednoznaczne spotkania / sojusznicy**: uruchamia się **mikro-dialog** (ostrzeżenie, pytanie o cel postoju albo próba blefu ze strony przebranych bandytów).

## Ukrywanie się i teren (2D z góry)

- **Drzewa (`Spacja`)**: wejście na koronę drzewa i zejście/zeskok. Strzelając z drzewa, postać nie zostaje bezpośrednio zauważona wzrokiem ani zaatakowana wręcz z ziemi, ale sam strzał zmienia jej podejrzenia w **pewność** i wymusza u wrogów **formację obronną**.
- **Punkty obserwacyjne — doły (`3` + `Spacja`)**: wykopanie trwa **10 sekund**. Dołek mocno ukrywa postać (można w nim umieścić np. Halta, czekającego na sygnał gwizdkiem `G`).
- **Osłony i turlanie (`E`)**: głazy, krzaki i pnie blokują linię wzroku. Klawisz `E` pozwala szybko przeturlać się z jednej osłony za drugą.
- **Cienie**: przebywanie w cieniu spowalnia przyrost punktów podejrzeń.
- **Peleryna zwiadowcy**: działa wtedy, gdy postać **stoi w miejscu lub porusza się bardzo wolno** — znacząco obniża szansę zauważenia. U Willa i Halta daje bardzo silny kamuflaż; u Horace'a bonus jest minimalny lub żaden.

## Walka i zachowanie towarzyszy

- **Łuk (12 strzał na przejazd)**:
  - Przytrzymanie `LPM` naciąga cięciwę i zwęża rozrzut strzału (u Halta najszybciej, u Horace'a najwolniej i z dużym rozrzutem bazowym); puszczenie `LPM` oddaje strzał.
  - Klawisz `F` z wybranym łukiem oddaje **szybki strzał** z większym rozrzutem.
- **Broń biała i nóż do rzucania**:
  - `LPM` z bronią białą wykonuje cios (saksa lub miecz Horace'a).
  - `F` z wybranym nożem rzuca jedynym nożem do rzucania.
  - `PPM` zawsze wykonuje **unik** (premiowany u Willa i Halta) lub **parowanie** (premiowane u Horace'a).
- **Sygnał gwizdkiem (`G`)**: ukryci towarzysze (sterowani przez grę, gdy gracz kontroluje inną postać) przerywają czekanie w zasadzce i ruszają do ataku na wykrytych wrogów.

## Pułapki

- **Limit i trwałość**: każda postać ma **3 pułapki** na przejazd/etap; każda pułapka jest **jednorazowa**.
- **Czas rozstawiania (`2` + `Spacja`)**:
  - Czas bazowy jest **losowany jako 2 s albo 5 s**.
  - Mnożnik postaci: **Halt** stawia najkrócej (`x0,7`, czyli ok. `1,4 s` lub `3,5 s`), **Will** standardowo (`x1,0`, czyli `2 s` lub `5 s`), **Horace** najdłużej (`x1,5`, czyli `3 s` lub `7,5 s`).
- **Efekt po wejściu w pułapkę**:
  - **Człowiek**: przewraca się i leży przez **losowo od 1 do 4 sekund**; **podejrzenie u każdego bohatera wzrasta** (alarm w grupie na drodze).
  - **Koń**: upada i **nie wstaje** (zatrzymuje jeźdźca lub wóz); **podejrzliwość u bohaterów również wzrasta**.

### Rodzaje pułapek *(propozycja zestawu do zaimplementowania)*

| Pułapka | Gdzie stawiać | Działanie na człowieka | Działanie na konia / wóz |
| --- | --- | --- | --- |
| **Linka w poprzek drogi** | W poprzek traktu | Przewraca na 1–4 s | Powala konia na stałe, zatrzymuje wóz |
| **Zamaskowany dołek (wilczy dół)** | Pas przejazdu wozów i koni | Przewraca na 1–4 s | Powala konia na stałe, blokuje koło wozu |
| **Sidła z liną (pętla)** | Pobocze lub wąskie przejście | Przewraca i unieruchamia bliżej 3–4 s | Zatrzymuje konia prowadzonego poboczem |
| **Ukryte kolce (kaltropy)** | Szeroki fragment drogi | Przewraca/spowalnia na 1–4 s | Natychmiast powala konie wchodzące na pas kolców |
