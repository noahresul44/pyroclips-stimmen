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
