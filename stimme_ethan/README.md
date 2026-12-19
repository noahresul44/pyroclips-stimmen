# Stimme B ("Ethan")

Rechte: laut Resul liegt die Erlaubnis des Sprechers vor. Quelle: TikTok-Video, isolierte Stimme in `ethan_isoliert.flac`.

## Aufruf
Im Ordner mit `m/` (kokoro, whisper-small, zipformer-small-en-2023-06-26), `zv/` (zipvoice + zipvoice-distill, vocos_24khz), `spk/` (wespeaker resnet34):

    MODEL=full python3 stimme_ethan/ethan_tts.py texte.py ausgabe 3 5

`texte.py`: `C=[("Satz. Satz.", pause_s), ...]`

## Stand v2 (probe_B_v2_10s.mp3)
- Prompt `prompt_Bc` (35,19 bis 41,87 s, arnndn 0.7 + highpass 70).
- Großes ZipVoice-Modell (guidance 1.0, 24 Schritte): klarer als distill (CPPS Abschnitt 1: 6,0 bis 6,9 statt 5,6 bis 5,8), etwa 100 s pro Take.
- Ganze Abschnitte am Stück, Füller-Trick am Ende.
- Doppelte Wortprüfung: Whisper und strenger zipformer-small (erkennt z. B. "turtle" als "turt").
- `tailfix.py`: Das Modell bricht Wortenden vor Pausen abrupt ab ("town." fiel um 47 bis 60 dB in 5 ms). Das Wortende wird periodisch fortgesetzt und natürlich ausgeblendet, statt es wegzublenden.
- `studio.sh` v2: Matching-EQ zu Ethan (`eq.npy`), Präsenz +2 dB bei 3,2 kHz, kein Rauschfilter und kein De-Esser (beide fressen Wortenden), −14 LUFS.

## Verworfen
Sprechtempo 0,9 (undeutlicher), längerer Prompt 10,8 s (nicht besser), Satz-Splitten, PSOLA-Betonung (senkt Klarheit), WORLD-Vocoder, laute Hook.

## Stand v3 (probe_B_v3_regie.mp3)
- Guidance 1,6 statt 1,0 (`GS=1.6`): klarer (CPPS bis 7,5), Ähnlichkeit gleich.
- Take-Auswahl: 2·CPPS + 12·Ähnlichkeit + 2,5·Melodie, Strafe bei Tonhöhe weit weg von Ethan (~172 Hz).
- `regieE.py`: Pausen und Betonung nach Inhalt per Markup (`wort{450}`, `*wort*`, `_wort_`), Beispiel in `beispiel_regie_texte.py`.
  Ethan pausiert zwischen Satzteilen 160 bis 200 ms, das Modell nur 40 bis 65 ms.
  Pausen nur an Stellen, wo die Stimme ohnehin absetzt: Stille mitten in "In my town" machte aus "town" "account".
  Betonung nur über Lautstärke; Tonhöhen-Eingriff (PSOLA) senkte die Klarheit von 6,7 auf 5,2.
- Ähnlichkeit immer nur über Sprachanteile messen: eingefügte Stille drückt den Wert sonst künstlich.
- Aufruf: `MODEL=full GS=1.6 python3 stimme_ethan/ethan_tts.py texte.py ausgabe 3 6`

## Stand v4 (probe_B_v4.mp3)
- Guidance 2,0 (`GS=2.0`): klarer und ähnlicher (0,87).
- Hook "In my town." als eigene kurze Phrase (Tempo 0,9), Take von Hand gewählt: tiefer, ruhiger Ansatz, Anstieg auf "town", kaum Knarren am Ende.
- Pausen wie bei Ethan (65 bis 475 ms, meist um 280): Satzübergänge 0,17 s, Regie-Pausen 120 bis 220 ms, zu lange Modell-Pausen werden gekürzt.
  Resul: Pausen sollen nur Luftholen sein, nicht dramatisch.
- `tailfix.cleanpauses`: Pausen ohne Rausch-, Klick- und Atemreste, Wortausklang bleibt erhalten.
- Aufruf: `MODEL=full GS=2.0 python3 stimme_ethan/ethan_tts.py texte.py ausgabe 4 6`

## Stand v5 (probe_B_v5.mp3)
Resul zu v4: Pausen gut, aber jedes Wort gleich betont, und ein roboterhafter Nachklang im Hintergrund.
- Nachklang: tailfix hat Wortenden als gleichförmige Periodenschleife verlängert (summt). Jetzt werden die letzten 50 ms
  des echten Wortendes per PSOLA gedehnt und klingen weich aus.
- Betonung: nur noch ein Akzentwort pro Satz (Pointe). `melodie.py` verstärkt die vorhandene Satzmelodie (Hochpunkte
  ×1,4, nie tiefer), PSOLA nur dort eingeblendet, wo sich die Tonhöhe ändert. Melodie 6,35 HT (Ethan 5,5 bis 6,8).
- Ellipsen vor Pointen im Text ("eagle... It's a chicken") bringen lebendigere Takes.
- Aufruf: `MODEL=full GS=2.0 MELK=1.4 python3 stimme_ethan/ethan_tts.py texte.py ausgabe 5 6`

## Stand v6 (probe_B_v6_A.mp3, probe_B_v6_B_tiefer8.mp3)
Akustischer Vergleich mit Ethan (`messen.py`), Ethan / v5 / v6 A:
- F0 172 / 176 / 177 Hz. Rastersuche Tonhöhe (Ähnlichkeit): unverändert 0,847, −5 % 0,842, −8 % 0,819. B ist trotzdem −8 % zum Hörvergleich.
- Formanten F1 463 / 481 / 470 Hz. Rastersuche Formantverschiebung ±3 bis 6 %: Ähnlichkeit fällt immer (bis 0,62), Resonanz passt bereits.
- Spektrum-Abweichung (RMS 100 bis 8000 Hz): v5 1,83 dB, v6 0,94 dB. Die alte Kette hob 3,5 bis 7,5 kHz um 3 bis 5 dB zu stark an (künstlich, hell).
- Dynamik (Crest): 23 / 16,7 / 20,6 dB, keine Kompression mehr.
- Hüllkurve: zu abgehackt (Intensitätsspitzen 11,5 statt 7,9 pro s Sprechzeit), `post6.legato` glättet auf 9,2.
- Tempo gleich (Silben pro s Sprechzeit 5,6 gegen 4,9 bis 5,7). Ethans Aufnahme hat keine hörbaren Einatmer, daher keine eingefügt.
- Jitter und Shimmer wie bei Ethan.
- `post6.py` ersetzt `studio.sh`: iteratives Matching-EQ (Präsenz 1,2 bis 5 kHz nie absenken, sonst leiden Konsonanten), keine Kompression, Lautheit −14 LUFS.
- Aufruf: `MODEL=full GS=2.0 MELK=1.4 PITCH=1.0 LEGATO=0.5 python3 stimme_ethan/ethan_tts.py texte.py ausgabe 5 6`

## Stand v7 (probe_B_v7.mp3), Standard
Resul: v6 A besser als B (8 % tiefer), aber der Roboterklang nervt.
- Roboterklang begann mit v4 (Guidance 2,0). Messung CPPS (Periodizität): Ethan 4,45, GS 1,0: 5,0, GS 1,6: 5,6, GS 2,0: 5,7.
  Zu hohe Bindung macht die Stimme überglatt. Jetzt GS 1,3, Auswahl belohnt Klarheit nur bis CPPS 5 und bestraft über 6.
- Keine PSOLA-Tonhöhen-Eingriffe mehr (`MELK=1`): Melodie und Betonung kommen nur aus der Take-Auswahl.
- `post6`: Höhen über 6 kHz nie anheben (dort sitzen metallische Vocoder-Reste), Hüllkurven-Glättung 0,25.
- Fehler behoben: Bei kurzen Phrasen blieb ein Rest des Hilfsworts "And" am Ende (100 ms), die Wortprüfung merkte es nicht.
  `tailfix.cut_island` schneidet kurze Inseln nach ≥0,18 s Stille am Take-Ende ab.
- Ergebnis: Ähnlichkeit 0,880 (v6 0,847), F0 170 Hz (Ethan 172), Jitter/Shimmer wie Ethan.
- Aufruf: `MODEL=full GS=1.3 python3 stimme_ethan/ethan_tts.py texte.py ausgabe 5 8`

## Stand v8 (probe_B_v8.mp3), Standard
Resul zu v7: sehr gut, Roboterklang weg, nur noch etwas mehr Klarheit.
- Klarheit objektiv gemessen (`verstaendlichkeit.py`): Stimme unter Ethans Musik-Stem bei −8 bis −14 dB SNR, strenger Erkenner.
  Wortgenauigkeit Mittel: v7 0,919, Präsenz +1,5/Dröhnen −1: 0,934, +2,5/−1,5: 0,949 (gewählt), +3,5/−2: 0,955.
- `post6`: CLAR=2,5 dB bei 3 kHz (halb bei 1,8 kHz), MUD=1,5 dB weniger bei 300 Hz. Höhen 4,5 bis 7,5 kHz bleiben niedrig
  (+1,1/+0,7/−2,4 dB zu Ethan, v5 hatte dort +2,7 bis +3,4 dB und klang blechern).
- Ähnlichkeit 0,881. Aufruf wie v7.

## Hearts-Geschichte (hearts_texte.py, geschichten/hearts_stimme_B.mp3)
Stand v8, 44 Abschnitte, 2:37 min. Neu in der Pipeline:
- Notloesung, wenn kein Take fehlerfrei ist: Take mit den wenigsten Erkennerfehlern (Lautwoerter wie "boing" kennt der Erkenner nicht).
- strict.merge: Schreibvarianten wie "some one" = "someone" zaehlen nicht als Fehler.
- PHFIX in ethan_tts.py: "Fashion" kam immer als "Fash" heraus, mit gedehntem a (fˈæːʃən) vollstaendig.
- "Splash" klappt nur am Satzende, nicht am Satzanfang.

## Stimme N "lebhaft" (probe_N_lebhaft.mp3), neuer Standard ab 2026-12-19
Geklont aus Resuls zweitem Beispielvideo (Sprecher aehnlich Ethan, Aehnlichkeit 0,76, aber lebhafter: Melodie 6,3 HT, Pausen ~110 ms).
- Prompt: prompt_N (7,4 s, "Last Sunday, I went fishing ... Leave me alone!"), Stimme per UVR-MDX-NET-Voc_FT von der Musik getrennt.
- Zielstimme fuer Take-Auswahl und Klang-EQ: REF=stimme_ethan/n_isoliert.flac (neu: Umgebungsvariable REF).
- Klarheit CLAR=3.5. Keine *Betonungs*-Markierungen, die Sprechweise kommt aus dem Prompt.
- "In my town," als eigener Abschnitt mit 0,28 s Luftpause danach.
- Aufruf: MODEL=full GS=1.3 CLAR=3.5 REF=stimme_ethan/n_isoliert.flac PROMPT=stimme_ethan/prompt_N python3 stimme_ethan/ethan_tts.py texte.py ausgabe 3 6
- Werte: Aehnlichkeit zum Sprecher 0,854, Verstaendlichkeit unter Musik 0,82, Melodie 5,8 HT.
