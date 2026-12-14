# In this town: Der Brief (Noah, Opa Joe, Schildkröte)

Voiceover mit der geklonten Erzählerstimme (Einstellung wie Runde 12, von Resul freigegeben).

- `in_this_town_brief_voiceover.wav` / `.mp3`: fertige Tonspur, 100,8 s, -19,4 LUFS, Peak -3,3 dBFS, kein Clipping
- `zeiten.txt`: Startzeit jedes Abschnitts (für Captions)
- `takes/`: gewählter Take je Abschnitt

## Vorgehen
- ZipVoice distill, guidance 3,0, 16 Schritte, Prompt C, 37 Abschnitte einzeln erzeugt.
- Aussprache fest gesetzt: "lives" als /lɪvz/, "Rrrrip" als gerolltes R statt "ar ar ar ip", "Mr."/"Mrs." ausgeschrieben.
- Wortenden: Das Modell kappt das letzte Wort, wenn ein Abschnitt endet. Lösung: hinter jeden Satz ein Füllwort ("And so.") sprechen lassen und in der echten Pause davor schneiden (gen3.py). Bei Kommas, an denen das Modell ebenfalls kappte, Komma nur in der Aussprache weggelassen (gensub.py).
- Auswahl je Abschnitt (pick.py): 0 harte Abbrüche (>25 dB in 5 ms), Ende klingt unter -55 dB aus, Text per Whisper korrekt, keine Zusatzwörter, keine Wort-für-Wort-Pausen.
- Zusammensetzen nur in Stille (asm.py), Pausen 0,35 bis 0,45 s zwischen Sätzen, 0,6 s am Absatzende. Nur Hochpass 60 Hz und Lautheit, kein künstlicher Ausklang.

## Messwerte
| | Wert | Referenz |
|---|---|---|
| Harte Abbrüche | 0 | 0 |
| Ähnlichkeit Stimme | 0,91 | 0,86 bis 0,93 |
| F0 Median | 149 Hz | 151 Hz |
| Schwerpunkt / 1-4k zu 0,1-1k | 536 Hz / -11,2 dB | 489 Hz / -12,0 dB |

Offen: Tempo leicht gemischt (Takes mit Tempo 0,8 bis 1,0). Nur gemessen, nicht angehört.
