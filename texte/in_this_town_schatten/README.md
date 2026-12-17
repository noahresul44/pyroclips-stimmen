# In This Town: Jeder Schatten ist ein Tier

Stimme: Standard "natürlich" (Prompt H, ein geprüfter Take pro Satz, `stimme_klon/emph2.py` 1.8 nur nach oben, `stimme_klon/studio_betont.sh`).

- Einstieg "In my town." als eigene, ruhige Phrase (Tempo 0.92, natürliche Melodie, nicht lauter), danach 0,35 s Pause
- Dauer 83,8 s, 48 kHz, −14,2 LUFS, Spitze −1,4 dBFS, kein Clipping, 0 harte Abbrüche
- Knarren unter 100 Hz 3,3 %, Jitter 2,2 %
- Alle Wörter per Spracherkennung vorhanden ("grown-ups" wird als "grown-up" gehört, das S geht ins "said" über)
- Textanpassung nur bei Satzzeichen (Auslassungspunkte zu Punkt/Komma)
- Nur gemessen, nicht angehört

## Version "Regie" (schatten_regie.mp3)
Umsetzung des Erzähl-Prompts (jung, natürlich, spannend, Stimmung je Satz). `stimme_klon/regie.py` gibt jedem Satz eine Stimmung (`regie.json`): geheim/spannung = langsamer, tiefer, leiser; lustig = schneller, etwas höher; enthuellung = kurze Pause davor, langsamer, stärker betont; staunen/warm für das Ende. Keine Vokoder, nur PSOLA (`emph3.py`) und Tempo.
- Dauer 81,7 s, −14,2 LUFS, Spitze −1,5 dBFS, keine Abbrüche
- Alle Wörter auch bei 1,25-facher Geschwindigkeit erkannt
