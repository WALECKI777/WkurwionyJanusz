# Wkurwiony Janusz: Lewy Pas

Gra 3D na telefon, dwa tryby. **Jazda**: przesuwasz palcem, długie walą same, wszyscy na prawy. **Napierdalanka**: bijatyka 1 na 1 na parkingu, Janusz strzela długimi z oczu.
Dla dorosłych uszu. Uwaga, migające światła.

## Jak odpalić u siebie

Gra musi iść przez serwer, samo kliknięcie w `index.html` nie zadziała:

    python3 -m http.server 8000

i wchodzisz na http://localhost:8000. Edycję sylwestrową włączysz adresem z `#sylwester` na końcu.

## Co gdzie leży

- `index.html` - cała gra: wygląd, zasady, bossowie, grafika 3D
- `bijatyka.js` - cała Napierdalanka: postacie, ciosy, rywale
- `testy/test.py` - testy w prawdziwej przeglądarce, GitHub odpala je sam przy każdej zmianie
- `modele.json` - modele aut i postaci
- `g/` - głosy, `r/` - ryje, muzyka: `techno.mp3` (jeden numer), `rap_*.mp3` i `m_*.mp3` (po cztery warstwy); wszystko 150 BPM, równe pętle
- `vendor/` - three.js i czcionka, razem z licencjami
- `narzedzia/numer.py` i `narzedzia/rap.py` - skrypty, które składają muzykę

## Układ drogi i trudność

- `uklad()` ustawia pasy (`L`), poszerzenie drogi (`P`) i lustro dla Anglii (`S = -1`). Nowe rzeczy na drodze licz od tych trzech
- `TR` to poziomy trudności: `k` kasa, `d` twardość aut, `b` życie bossów, `v` prędkość. Od Harda twardość liczy się od siły wozu na starcie

## Ściana chwały (ranking)

- Baza: darmowy Supabase, całość w `baza/ranking.sql` (SQL Editor, wklej, Run)
- W `index.html` stała `RKC`: adres projektu i klucz **publishable**. Ten klucz jest jawny i tak ma być. Klucza `secret` / `service_role` ani hasła do bazy nigdy nie wrzucaj do repo
- Puste `RKC` = gra działa bez rankingu
- Wyprawa (5.0): modele krajów, bossów i przyczep są w `europa.js` (Czechy, Niemcy, Austria) i `zachod.js` (od Włoch do Portugalii), zasady krajów w `index.html` (szukaj `TRASA` i `kraje(`)
- Gra 4.0: tabela `spychania` trzyma przez 30 dni, kto kogo wyprzedził. Mikrofon działa tylko w telefonie, do bazy nic z niego nie idzie
- Ktoś nabroił: w tabeli `gracze` ustaw `ban` na `true`. Zakazane słowa w nickach: tabela `zakazane`

## Jak zmieniamy

1. Nowa rzecz = nowa gałąź, np. `miasto`.
2. `python testy/test.py` i sprawdzenie na telefonie.
3. Pull request do `main`. Testy muszą być zielone. To, co jest w `main`, widzą gracze.
4. Nowa wersja: numer w `index.html` (`#wer` i `bijatyka.js?v=`), wpis w `CHANGELOG.md`, potem Releases na GitHubie.

Coś się wysypało? Na GitHubie otwierasz ostatni pull request i klikasz Revert.

Nie zmieniaj klucza zapisu `janusz-lewy-pas` ani id ulepszeń, bo gracze stracą kasę i artefakty.

## Podziękowania i licencje

three.js (MIT), Barlow Condensed (OFL). Głosy wygenerowało AI (Supertonic 3). Marki w grze są zmyślone.

## Sterowanie w Napierdalance

| Co | Telefon | Komputer |
|---|---|---|
| Chodzenie, skok, garda | strzałki po lewej | strzałki albo WASD |
| Plaskacz, 3x = hak | Plaskacz | J |
| Z dyńki, przebija gardę | przód + Plaskacz | przód + J |
| Kop, z dołem podcinka | Kop | K |
| Długie z oczu | Długie | L albo spacja |
