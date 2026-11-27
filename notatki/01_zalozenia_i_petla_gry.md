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
   - Po przełączeniu postaci klawiszem `Shift` poprzedni bohater sam kończy w tle rozpoczęte kopanie dołu albo rozstawianie pułapki.
3. **Faza przejazdu i obserwacji**
   - Kolejne grupy (wozy, piesi, jeźdźcy) wjeżdżają na odcinek drogi.
   - Gracz obserwuje je z cienia, drzew lub dołów, czyta mikro-dialogi i porównuje wygląd oraz liczbę wozów z listem od gołębia.
4. **Faza decyzji / starcia**
   - Jeśli przejeżdżający to sojusznik — drużyna pozostaje w ukryciu i pozwala mu przejechać.
   - Jeśli to wróg — gracz rozpoczyna zasadzkę (pułapki, łuk, nóż do rzucania/saksa/sztylet, walka wręcz, sygnał `G` dla towarzyszy) albo wysyła gołębia z meldunkiem do rycerzy.
5. **Przerwa po każdym przejeździe (wymiana i ulepszanie broni)**
   - Po zakończeniu pojedynczego przejazdu gracz może **wymienić broń** bohaterów na broń zdobytą z pokonanych wrogów.
   - Może również **ulepszyć posiadaną broń** za zgromadzone **monety** (otrzymywane na koniec dnia).
6. **Podsumowanie dnia, monety, przekazywanie broni i skalowanie traktu**
   - Po zakończeniu wszystkich przejazdów w dniu gra podlicza trafne decyzje i ewentualne pomyłki oraz przyznaje **monety**.
   - Pod koniec dnia można **przekazywać broń pomiędzy członkami drużyny** (np. dać miecz Horace'a Haltowi — przy zachowaniu różnej biegłości postaci w poszczególnych rodzajach broni).
   - Dzienne użycia broni odnawiają się na kolejny dzień, a z każdym kolejnym dniem **droga staje się coraz dłuższa**, rośnie liczba przejazdów i trudność rozróżnienia wrogów od sojuszników.

## Warunek przegranej

- Gra zlicza **pomyłki** (zaatakowanie lub zranienie sojusznika albo przepuszczenie wroga bez ataku i bez wysłania listu do rycerzy).
- Po osiągnięciu **5 pomyłek** na trakt przyjeżdża **król (Duncan)** wraz ze świtą i **zabija Horace'a, Halta oraz Willa** — następuje natychmiastowy koniec gry.
