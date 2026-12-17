# In This Town: Nutzlose Superkräfte (betont)

Stimme: Klon mit Prompt H, ein geprüfter Take pro Satz, Betonung Stufe 2 (`stimme_klon/emph.py` 1.4), Studio-Kette `stimme_klon/studio_betont.sh`.

- Dauer 101,3 s, 48 kHz, −14,4 LUFS, Spitze −1,5 dBFS, kein Clipping
- Melodie: 4,9 Halbtöne Streuung, Klarheit (HNR) 7,8 dB
- 0 harte Abbrüche, alle Wörter per Spracherkennung vorhanden
- Textanpassung nur bei Satzzeichen: "giggled. And everything", "It means: Again!"
- Nur gemessen, nicht angehört

## Version "klar" (superkraefte_klar.mp3), v3 natürlich
v1/v2 per WORLD-Vokoder klangen rau bzw. roboterhaft und sind verworfen. v3 nutzt die natürliche Stimme ohne Vokoder: Betonung nur nach oben per PSOLA (`stimme_klon/emph2.py in out 1.8 3.5 230`), betonte Silben bis 3,5 dB lauter, nie tiefer als das Original.
- Knarren unter 100 Hz 3,5 % (Original 4,4 %), Jitter 2,2 % (Original 2,7 %)
- −14,4 LUFS, Spitze −1,5 dBFS, 0 harte Abbrüche
