# In This Town: Nutzlose Superkräfte (betont)

Stimme: Klon mit Prompt H, ein geprüfter Take pro Satz, Betonung Stufe 2 (`stimme_klon/emph.py` 1.4), Studio-Kette `stimme_klon/studio_betont.sh`.

- Dauer 101,3 s, 48 kHz, −14,4 LUFS, Spitze −1,5 dBFS, kein Clipping
- Melodie: 4,9 Halbtöne Streuung, Klarheit (HNR) 7,8 dB
- 0 harte Abbrüche, alle Wörter per Spracherkennung vorhanden
- Textanpassung nur bei Satzzeichen: "giggled. And everything", "It means: Again!"
- Nur gemessen, nicht angehört

## Version "klar" (superkraefte_klar.mp3), v2
Gleiche Takes, per WORLD-Neusynthese (`stimme_klon/klar.py`, Aufruf `klar.py in out 2.6 0.2 4.0 0.8 108`): weniger Hauch, Betonung nur nach oben, Kontur geglättet, keine Lagen unter 108 Hz (v1 klang dort knarrig wie Räuspern).
- Klarheit (CPPS) 4,6 dB statt 3,8 dB, Jitter 2,2 % statt 2,6 %, 0 % Tonhöhe unter 100 Hz (v1: 13 %)
- −14,6 LUFS, Spitze −1,5 dBFS, 0 harte Abbrüche
