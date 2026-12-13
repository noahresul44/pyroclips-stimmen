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
