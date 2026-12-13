# Runde 12: Aussprache "lives" und vollständige Wortenden

Feedback Resul zu Runde 11: "lives" falsch ausgesprochen, Stimme hackt nach Wörtern ab, Wörter am Ende nicht fertig gesprochen.

## Ursachen
- "lives": Die Lautschrift (espeak über Kokoro) lieferte `lˈaɪvz` (wie "leiws"). Gemeint ist das Verb `lˈɪvz`.
- Abhacken: ZipVoice gibt Sätzen mit vielen Satzzeichen zu wenig Zeit. Wortenden werden dann innerhalb von 5 ms von ca. -20 dB auf Stille abgeschnitten (Rohausgabe Runde 9/11: 7 Stellen). Runde 11 hatte das nur mit künstlichem Ausklang kaschiert.

## Vorgehen
- Phonem-Korrektur: `lˈaɪvz` -> `lˈɪvz` (r14sent.py `phfix`), Captions-Text unverändert.
- Satzweise Erzeugung (6 Sätze), je 3 bis 5 Takes, ZipVoice distill, guidance 3,0, 16 Schritte, Prompt C.
- Kurze Sätze mit mehr Zeit: Tempo 0,9 (Satz 2, 3, 5) bzw. 0,8 (Satz 6 "Don't turn around").
- Auswahl je Satz (r14pick.py): 0 harte Abbrüche, Dateiende unter -55 dB (Wort klingt natürlich aus), Text per Whisper korrekt, keine Zusatzlaute.
- Zusammensetzen nur in digitaler Stille zwischen Sätzen (r14asm.py). Kein Schnitt in Sprache, kein künstlicher Ausklang, kein EQ außer Hochpass 60 Hz. Lautheit 2-Pass auf -19,4 LUFS.
- Bild: V2 unverändert, letzte Titelkarte 1,2 s länger stehen gelassen, weil die Sprache mit vollständigen Wortenden länger ist (Video 20,0 s statt 18,8 s).

## Takes
| Satz | Take | Tempo |
|---|---|---|
| 1 Have you ever ... lives? | g0_2 | 1,0 |
| 2 Every evening ... silence. | g1_s90_1 | 0,9 |
| 3 So last Friday ... open. | g2_s90_1 | 0,9 |
| 4 The phone was ... warm. | g3_0 | 1,0 |
| 5 I picked it up ... name. | g4_s90_0 | 0,9 |
| 6 Then it said: Don't turn around. | g5_s80_2 | 0,8 |

## Messwerte
| | R12 korrigiert | Kontrolle roh (Basis R11) | Referenz |
|---|---|---|---|
| Harte Abbrüche (>25 dB in 5 ms) | 0 | 7 | 0 |
| "lives" Vokal F1 max | ca. 520 Hz (/ɪ/) | R11-Take: ca. 1170 Hz (/aɪ/) | |
| Ähnlichkeit Stimme | 0,89 | (R11: 0,91) | 0,86 bis 0,93 |
| F0 Median | 153 Hz | | 151 Hz |
| Schwerpunkt / 1-4k zu 0,1-1k | 514 Hz / -12,1 dB | | 489 Hz / -12,0 dB |
| Lautheit / Peak | -19,4 LUFS / -3,3 dBFS | -19,2 LUFS / -2,8 dBFS | |

Nur gemessen, nicht angehört.
