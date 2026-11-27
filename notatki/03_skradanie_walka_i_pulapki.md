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
- **Peleryna zwiadowcy (`C`)**: mają ją wyłącznie **Will i Halt**; działa wtedy, gdy postać **stoi w miejscu lub porusza się bardzo wolno** — znacząco obniża szansę zauważenia. **Horace nie ma peleryny** (nosi zbroję, co daje mu ochronę, ale utrudnia ukrywanie się).

## Walka i zachowanie towarzyszy

- **Zestaw noży zwiadowcy — saksa i nóż do rzucania jako jedność (Will i Halt)**:
  - Gdy bohater trzyma komplet (saksa + nóż do rzucania), naciśnięcie `F` rzuca **nożem do rzucania** (zawsze szybszym w rzucie niż saksa).
  - Po rzucie nożem w ręku zostaje **sama saksa**, przez co **spada szybkość ataku** i **maleje skuteczność parowania**.
  - Kolejne naciśnięcie `F` pozwala **rzucić samą saksą** (rzut saksą jest wolniejszy niż rzut nożem do rzucania).
  - Po wyrzuceniu obu ostrzy postać **walczy wręcz pięściami**: zadaje **mniej obrażeń (HP)**, a wrogowi **łatwiej obronić cios z pięści** niż cios bronią.
  - Rzucony nóż lub saksę można podnieść z ziemi (`Spacja`).
- **Horace (miecz + sztylet + zbroja)**:
  - Domyślnie nie ma łuku ani noża do rzucania — walczy **mieczem rycerskim** i **sztyletem**.
  - **Sztyletem można rzucać** pod klawiszem `F` (i podnieść go po rzucie).
  - Zbroja rycerska daje wysoką odporność na ciosy w zwarciu.
- **Łuk (domyślnie Will i Halt; 12 strzał na przejazd)**:
  - Przytrzymanie `LPM` naciąga cięciwę i zwęża rozrzut strzału (u Halta najszybciej, u Willa bardzo sprawnie, u Horace'a z dużym rozrzutem i wolno, jeśli założy zdobyczny łuk); puszczenie `LPM` oddaje strzał.
  - Klawisz `F` z wybranym łukiem oddaje **szybki strzał** z większym rozrzutem.
- **Unik i parowanie (`PPM`)**: `PPM` zawsze wykonuje unik (premiowany u Willa i Halta) lub parowanie (premiowane u Horace'a i zależne od posiadanej broni/zbroi).
- **Dzienne użycia broni**: każda broń ma określoną liczbę użyć na cały dzień; po wyczerpaniu trzeba zmienić oręż na zapasowy, wymienić go po przejeździe na zdobyczną broń wroga albo wcześniej ulepszyć limit za monety.
- **Sygnał gwizdkiem (`G`)**: ukryci towarzysze (sterowani przez grę, gdy gracz kontroluje inną postać) przerywają czekanie w zasadzce i ruszają do ataku na wykrytych wrogów.

## Wymiana, ulepszanie i przekazywanie broni

- **Po każdym przejeździe**:
  - **Wymiana za broń z pokonanych wrogów**: gracz może przejrzeć broń pozostawioną przez pokonanych przeciwników i wymienić oręż wybranej postaci (świeże dzienne użycia, inne parametry, np. łuk dla Horace'a lub mocniejszy miecz).
  - **Ulepszanie za monety**: za **monety otrzymywane na koniec dnia** można ulepszać posiadaną broń (np. większe obrażenia, mniejszy rozrzut/szybsze skupianie łuku, wyższa liczba użyć na dzień).
- **Pod koniec dnia**:
  - **Przekazywanie broni między bohaterami**: broń można oddać innemu członkowi drużyny (np. dać miecz Horace'a Haltowi). Każda postać zachowuje jednak własną biegłość w danym typie broni — Halt z mieczem nie będzie walczył tak sprawnie jak ze swoją saksą.

## Pułapki

- **Limit i trwałość**: każda postać ma **3 pułapki** na przejazd/etap; każda pułapka jest **jednorazowa**.
- **Pułapki działają także na gracza**: **w rozstawioną pułapkę może wejść również bohater gracza** — skutki są dokładnie takie same jak dla wrogów i podróżnych (bez ulg).
- **Czas rozstawiania (`2` + `Spacja`)**:
  - Czas bazowy jest **losowany jako 2 s albo 5 s**.
  - Mnożnik postaci: **Halt** stawia najkrócej (`x0,7`, czyli ok. `1,4 s` lub `3,5 s`), **Will** standardowo (`x1,0`, czyli `2 s` lub `5 s`), **Horace** najdłużej (`x1,5`, czyli `3 s` lub `7,5 s`).
- **Ogólny efekt wejścia w pułapkę**:
  - **Człowiek**: przewraca się i leży **losowo od 1 do 4 sekund** (z wyjątkiem wilczego dołu opisanego niżej); **podejrzenie u każdego bohatera wzrasta** (alarm w grupie na drodze).
  - **Koń**: upada i **nie wstaje** (zatrzymuje jeźdźca lub wóz); **podejrzliwość u bohaterów również wzrasta**.

### Rodzaje pułapek

| Pułapka | Gdzie stawiać | Działanie na człowieka (w tym gracza) | Działanie na konia / wóz |
| --- | --- | --- | --- |
| **Linka w poprzek drogi** | W poprzek traktu | Przewraca i leży losowo 1–4 s; podejrzenia rosną | Powala konia na stałe, zatrzymuje wóz; podejrzenia rosną |
| **Zamaskowany wilczy dół** | Pas przejazdu wozów, koni lub pobocze | **Leży 1 sekundę**, po czym **wstaje wewnątrz dołu i bez pomocy nie wyjdzie** — **sojusznicy idą mu pomóc wyjść**; podejrzenia rosną | Powala konia na stałe, blokuje koło wozu; podejrzenia rosną |
| **Sidła z liną (pętla)** | Pobocze lub wąskie przejście | Przewraca i unieruchamia bliżej 3–4 s; podejrzenia rosną | Zatrzymuje konia prowadzonego poboczem; podejrzenia rosną |
| **Ukryte kolce (kaltropy)** | Szeroki fragment drogi | **Zabiera życie (HP)**, przewraca/spowalnia (1–4 s); podejrzenia rosną | Natychmiast powala konie wchodzące na pas kolców; podejrzenia rosną |
