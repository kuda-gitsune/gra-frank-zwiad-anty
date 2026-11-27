# 06. Etapy tworzenia gry

Podział prac na **6 małych etapów** pozwala po każdym kroku uruchomić grę i sprawdzić działanie jednej konkretnej grupy mechanik.

| Etap | Nazwa i cel | Po czym poznać, że etap działa |
| :---: | --- | --- |
| **1** | **Fundament (droga i ruch)**<br>Uruchomienie projektu `uv` + Python 3.13, widok 2D z góry, odcinek traktu | Will, Halt i Horace są na mapie, poruszają się `WSAD`, celują myszą i przełączają pod `Shift` |
| **2** | **Przygotowanie i teren**<br>Faza 30 s, drzewa, cienie, osłony, turlanie, peleryna, doły i stawianie pułapek | Działa licznik 30 s, wspinaczka `Spacją`, turlanie `E`, peleryna, kopanie dołu (10 s pod `3` + `Spacja`) oraz rozkładanie pułapek (2/5 s z mnożnikiem postaci pod `2` + `Spacja`) |
| **3** | **Przejazd, podejrzenia i rozpoznanie**<br>Wozy na drodze, 5 podejrzeń na postać, pewność, list poranny i mikro-dialogi | Widać list od gołębia; każda postać ma osobne 5 podejrzeń; odkrycie Horace'a nie zdradza Halta; wyświetlają się mikro-dialogi podsłuchiwane i po wykryciu |
| **4** | **Walka i towarzysze**<br>Łuk (12 strzał), saksa/miecz, nóż do rzucania (1 szt.), unik/parowanie i gwizdek `G` | Naciąganie `LPM` zmniejsza rozrzut; `F` daje szybki strzał/rzut nożem; `PPM` paruje/unika; strzał z drzewa wywołuje formację obronną; `G` uruchamia atak towarzyszy |
| **5** | **Pułapki w akcji i rozliczanie dnia**<br>4 typy pułapek, gołąb do rycerzy, licznik 5 pomyłek i finał z królem | Człowiek leży losowo 1–4 s, koń upada na stałe, u wszystkich bohaterów rośnie podejrzenie; można zgłosić wroga listem; 5 pomyłek uruchamia scenę przyjazdu króla |
| **6** | **Progresja i dopracowanie**<br>Wydłużanie traktu z każdym dniem, więcej dialogów, grafika/dźwięk i testy `pytest` | Kolejne dni mają dłuższą drogę i trudniejsze warianty przejazdów; testy logiki przechodzą bez błędów |

## Otwarte drobiazgi do ustalenia przed startem kodowania

1. **Klawisze pomocnicze** *(propozycja w notatce 02)*: czy pasują skróty `1` (broń), `C` (peleryna), `Tab` (list poranny), `R` (gołąb do rycerzy), `Kółko myszy`/`X` (wybór pułapki)?
2. **Nóż do rzucania (1 szt.)**: czy po rzucie można go podnieść z ziemi w trakcie walki, czy wraca dopiero przy kolejnym przejeździe?
3. **Przełączanie w trakcie kopania/pułapki**: czy po wciśnięciu `Shift` poprzednia postać sama kończy zaczęty dół (10 s) lub pułapkę w tle?
4. **Limit listów do rycerzy**: czy w jednym dniu można wysłać gołębia dowolną liczbę razy (po rozpoznaniu wroga), czy np. maksymalnie 1–2 razy na dzień?
