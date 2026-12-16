# Geklonte Erzählerstimme (Referenz "Stimme.mp3")

Resul hat bestätigt, dass er die Rechte an dieser Stimme hat.

- `stimme_isoliert.flac`: Sprecherstimme aus der Referenz (138,8 s), Musik offline entfernt mit UVR-MDX-NET-Voc_FT (sherpa-onnx)
- `prompt_A.wav/.txt`: 7,4 s Ausschnitt (ruhiger Einstieg "In this town, everyone has a guardian angel ...")
- `prompt_B.wav/.txt`: 7,0 s Ausschnitt (lebendiger Teil "Last week, a construction worker ...")
- Referenz gemessen: F0 Median 150 Hz (105-247), Schwerpunkt 479 Hz, 1-4k/0,1-1k -12,6 dB

## Neuen Text mit der Stimme sprechen (kostenlos, offline)

Modelle (GitHub-Releases von k2-fsa/sherpa-onnx):
- `tts-models/sherpa-onnx-zipvoice-distill-zh-en-emilia.tar.bz2` nach `zv/`
- `vocoder-models/vocos_24khz.onnx` nach `zv/`
- Phoneme über den espeak-Tokenizer von kokoro-onnx (`m/kokoro-v1.0.onnx`, `m/voices-v1.0.bin`)

```
python3 zv3.py ausgabe.wav "Text" 1.0 16 prompt_A.wav prompt_A.txt
```
Parameter: Tempo (1.0 = natürlich, 0.9 = langsamer), Rechenschritte (16).
`assemble.py <ordner>` setzt die Sätze p1..p5 mit natürlichen Pausen zusammen.

## Beste Einstellung (Runde 9)

- Modell: zipvoice-distill, guidance_scale 3.0, 8 Schritte (vorher fälschlich 1.0)
- Prompt: `prompt_C` (9 s, "Last week, a construction worker ...")
- Ganzer Text in einem Durchgang, natürliches Tempo (keine Zeitfenster)
- Klang-EQ zur Referenz: highpass 60 Hz, bass +5 dB @110 Hz, +2,5 dB @3,5 kHz, treble +6 dB @6 kHz
- Lautheit zweistufig linear auf -19,4 LUFS
- Ähnlichkeit (wespeaker resnet34, `sim.py`): 0,93; echte Ausschnitte der Referenz: 0,86 bis 0,93

```
python3 -c "import zvlib; zvlib.gen('out.wav','TEXT','distill',3.0,8,'stimme_klon/prompt_C')"
```

## Standard ab 16.12.2026 (von Resul freigegeben)
- Vorlage: `prompt_H` (Referenz 72,30 bis 80,33 s). Klarer und weniger heiser als prompt_C (HNR ca. 8,9 statt 7,4 dB), gleiche Ähnlichkeit.
- Master: `master.sh in out laut -14` = Hochpass 70 Hz, +2 dB bei 160 Hz, Höhen -2,5 dB ab 4 kHz, sanfter Kompressor (-22 dB, 3:1), -14 LUFS, True Peak -1 dBTP.
- Vergleich: texte/klarer_test (1 vorher, 2 nachher; Resul: "2 besser").
