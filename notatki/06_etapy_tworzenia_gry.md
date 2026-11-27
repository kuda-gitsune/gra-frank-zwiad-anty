# 06. Etapy tworzenia gry

Podział prac na **6 małych etapów** pozwala po każdym kroku uruchomić grę i sprawdzić działanie jednej konkretnej grupy mechanik. Przy kodowaniu każdy mały krok utrwalamy czytelnym commitem w Git, a przed użyciem nowej techniki pytamy o zgodę.

| Etap | Nazwa i cel | Po czym poznać, że etap działa |
| :---: | --- | --- |
| **1** | **Fundament (droga i ruch)**<br>Uruchomienie projektu `uv` + Python 3.13, widok 2D z góry, odcinek traktu | Will, Halt i Horace są na mapie, poruszają się `WSAD`, celują myszą i przełączają pod `Shift` |
| **2** | **Przygotowanie i teren**<br>Faza 30 s, drzewa, cienie, osłony, turlanie, peleryna (`C`), doły i pułapki | Działa licznik 30 s, wspinaczka `Spacją`, turlanie `E`, peleryna tylko u Willa/Halta, kopanie dołu (10 s pod `3` + `Spacja`), rozkładanie pułapek (2/5 s z mnożnikiem postaci pod `2` + `Spacja`) i kończenie prac w tle po `Shift` |
| **3** | **Przejazd, podejrzenia i rozpoznanie**<br>Wozy na drodze, 5 podejrzeń na postać, pewność, list poranny (`Tab`) i mikro-dialogi | Widać list od gołębia; każda postać ma osobne 5 podejrzeń; odkrycie Horace'a nie zdradza Halta; wyświetlają się mikro-dialogi podsłuchiwane i po wykryciu |
| **4** | **Walka, pancerz i broń**<br>Zestaw saksa+nóż (jedność), sztylet i zbroja Horace'a, łuk (12 strzał), pięści, użycia na dzień i gwizdek `G` | Po rzucie nożem (`F`) zostaje saksa z niższą szybkością/parowaniem; po rzucie saksą walka pięściami; Horace walczy mieczem i rzucanym sztyletem; rzuconą broń można podnieść; działają dzienne użycia broni i gwizdek `G` |
| **5** | **Pułapki w akcji, ekonomia i rozliczanie dnia**<br>4 pułapki (także dla gracza), wymiana łupów, monety na koniec dnia, ulepszenia, przekazywanie broni, gołąb `R` i 5 pomyłek | Wilczy dół unieruchamia po 1 s aż pomogą sojusznicy; kolce zabierają HP; po przejeździe działa wymiana na broń pokonanych wrogów i ulepszenia za monety; pod koniec dnia można przekazać broń; 5 pomyłek wzywa króla |
| **6** | **Progresja i dopracowanie**<br>Wydłużanie traktu z każdym dniem, więcej dialogów, grafika/dźwięk i testy `pytest` | Kolejne dni mają dłuższą drogę i trudniejsze warianty przejazdów; testy logiki przechodzą bez błędów |

## Zatwierdzone ustalenia szczegółowe

- **Pełny zestaw klawiszy pomocniczych**: `1` (powrót do broni), `C` (peleryna tylko dla Willa i Halta), `Tab` (list poranny), `R` (gołąb z meldunkiem do rycerzy), `Kółko myszy` lub `X` (wybór pułapki w trybie `2`).
- **Przełączanie przez `Shift` w trakcie pracy**: poprzednia postać sama kończy w tle rozpoczęte kopanie dołu lub rozstawianie pułapki.
- **Podnoszenie rzuconej broni**: rzucony nóż do rzucania, saksę lub sztylet można podnieść z ziemi (`Spacja`).
- **Limit gołębi do rycerzy**: 1–2 gołębie dziennie po rozpoznaniu grupy na drodze.
- **Zestaw 4 pułapek**: linka w poprzek drogi, zamaskowany wilczy dół, sidła z liną (pętla), ukryte kolce (kaltropy) — wszystkie działają także na postacie gracza.
- **Zasady edukacyjne i Git**: modułowa, prosta składnia; pytanie o zgodę przed każdą nową techniką (składnia, wzorzec, algorytm); częste, czytelnie opisane commity podczas kodowania i rzadsze przy notatkach `*.md`.

## Parametry liczbowe do ustalenia przed startem kodu *(opcjonalnie)*

1. **Dzienne użycia broni**: konkretna liczba użyć na dzień dla saksy, noża do rzucania, miecza, sztyletu i łuku. - miecz ok. 100, saksy 250, nóż 250
2. **Wartości obrażeń (HP)**: ile HP zabierają kolce, cios pięścią, sztylet, saksa, miecz i strzała z łuku. - na razie przyjmij zasadę że im borń można rzadziej urzyć ze wględu na dostępną ilość tym więcej bazowo HP zadaje, uwzględnij zużywalność broni , na razie losowo dobierz wartości, które poprawimy w testach
3. **Ekonomia monet i ulepszeń**: ile monet wpada za dzień/przejazd i ile kosztują kolejne poziomy ulepszeń broni. - progresja ma stopniowo zwalniać, aby aktywizować gracza do poprawiania stylu gry i budowania "skilla"
4. Zurzycie broni jest stopniowe/etapo co 20% zurzycia zmienia się przymiotnik np"wyszczerbiony" i spada skokowo ilość DMG
