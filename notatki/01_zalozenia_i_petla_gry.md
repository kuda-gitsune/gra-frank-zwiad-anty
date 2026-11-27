# 01. Założenia i pętla gry

## Koncept i widok

- **Widok**: **2D z góry** (lot ptaka) obejmujący pas traktu oraz leśne pobocza po obu stronach.
- **Elementy terenu na mapie**:
  - **Droga (trakt)**: główny pas przejazdu wozów, konnych i pieszych; miejsce na rozstawianie pułapek.
  - **Drzewa**: punkty obserwacji i ostrzału z góry.
  - **Strefy cienia**: zacienione obszary pod koronami drzew i skałami spowalniające wykrycie.
  - **Osłony terenowe**: głazy, krzaki, zwalone pnie, za którymi można się chować i między którymi można się turlać.
  - **Punkty obserwacyjne (doły)**: wykopane ręcznie kryjówki na poboczu drogi.

## Główny cel gry

Zadaniem gracza jest kontrola ruchu na wyznaczonym odcinku drogi:

- **Sojuszników** (zwykli obywatele, legalni handlarze/kupcy, rycerze Araluenu) należy **przepuścić**.
- **Wrogów** (bandyci, wrodzy żołnierze, fałszywe konwoje) należy **zatrzymać** poprzez zasadzkę (walka + pułapki) albo **zgłosić** gołębiem do rycerzy Araluenu.

## Przebieg jednego dnia (etapu)

1. **Przylot gołębia z listem**
   - Na początku dnia przylatuje gołąb z wykazem **wszystkich legalnych wozów i grup** zaplanowanych na ten dzień (np. 5 legalnych wozów).
   - Na liście **nigdy nie ma bandytów ani wrogich żołnierzy** — ich przejazdy pojawiają się jako nadmiarowe lub niezgodne z opisem w liście.
2. **Faza przygotowania (30 sekund)**
   - Gracz rozstawia Willa, Halta i Horace'a wzdłuż traktu.
   - Kopie punkty obserwacyjne (każdy trwa **10 s**) oraz zakłada pułapki na drodze i poboczu.
   - *(propozycja)* Po przełączeniu postaci klawiszem `Shift` towarzysz może dokończyć w tle rozpoczęte już kopanie dołu albo rozstawianie pułapki zamiast przerywać pracę.
3. **Faza przejazdu i obserwacji**
   - Kolejne grupy (wozy, piesi, jeźdźcy) wjeżdżają na odcinek drogi.
   - Gracz obserwuje je z cienia, drzew lub dołów, czyta mikro-dialogi i porównuje wygląd oraz liczbę wozów z listem od gołębia.
4. **Faza decyzji / starcia**
   - Jeśli przejeżdżający to sojusznik — drużyna pozostaje w ukryciu i pozwala mu przejechać.
   - Jeśli to wróg — gracz rozpoczyna zasadzkę (pułapki, łuk, nóż do rzucania, walka wręcz, sygnał `G` dla towarzyszy) albo wysyła gołębia z meldunkiem do rycerzy.
5. **Podsumowanie dnia i skalowanie traktu**
   - Po zakończeniu wszystkich przejazdów gra podlicza trafne decyzje i ewentualne pomyłki.
   - W kolejnych dniach **droga staje się coraz dłuższa**, rośnie liczba przejazdów i trudniej odróżnić przebranych wrogów od legalnych podróżnych.

## Warunek przegranej

- Gra zlicza **pomyłki** (zaatakowanie lub złapanie w pułapkę sojusznika albo przepuszczenie wroga bez ataku i bez wysłania listu do rycerzy).
- Po osiągnięciu **5 pomyłek** na trakt przyjeżdża **król (Duncan)** wraz ze świtą i **zabija Horace'a, Halta oraz Willa** — następuje natychmiastowy koniec gry.
