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
