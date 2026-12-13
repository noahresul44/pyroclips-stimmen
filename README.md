# PyroClips Stimmen

Hörproben für das Voiceover von Skript 2, Version V2 „neugierig-geheimnisvoll“ (Notion: KI-Brücke PyroClips, PYRO-5).

Alle Proben haben denselben englischen Text, dasselbe Timing wie V2 (gleiche Phrasen-Starts und Pausen), 18,8 s Länge, gleiche Lautheit (ca. −19,4 LUFS) und dasselbe Bild.

| Datei | Stimme |
| --- | --- |
| `hoerproben/skript2_V2_neugierig_am_michael.mp4` | US, warm, Erzähler |
| `hoerproben/skript2_V2_neugierig_am_onyx.mp4` | US, tief, dunkel |
| `hoerproben/skript2_V2_neugierig_am_fenrir.mp4` | US, kräftig |
| `hoerproben/skript2_V2_neugierig_am_adam.mp4` | US, jung |
| `hoerproben/skript2_V2_neugierig_am_eric.mp4` | US, ruhig, sachlich |
| `hoerproben/skript2_V2_neugierig_bm_daniel.mp4` | britisch |

Stimmen: Kokoro TTS (Open Source, offline, kostenlos, synthetische Stimmen).

## Text

Have you ever heard a phone ring in a house where nobody lives? Every evening at seven, the old Miller house rang. Once. Then silence. So last Friday, I climbed the fence, walked up the porch, and pushed the door open. The phone was on the floor, and it was still warm. I picked it up, and a voice whispered my name. Then it said: Don't turn around.

## Runde 3: Fenrir verfeinert (Auftrag PYRO-5, Feedback vom 13.12.2026)

Ziel: Fenrir als erster Kandidat, etwas heller, präsenter, natürlich und lebendig, nicht dumpf. Adam als Vergleich. Text, Timing und Bild wie V2, Lautheit ca. −19,6 LUFS (±0,5 LU).

| Datei (`runde3/`) | Einstellung | F0 Median | Spektraler Schwerpunkt | Energie > 2,5 kHz |
| --- | --- | --- | --- | --- |
| `skript2_V2_F0_fenrir_kontrolle.mp4` | Kokoro am_fenrir, unverändert | 134 Hz | 2484 Hz | 5,1 % |
| `skript2_V2_F1_fenrir_praesent.mp4` | am_fenrir + EQ: Hochpass 90 Hz, −2 dB @ 250 Hz, +3 dB @ 3,5 kHz, +1,5 dB Höhen @ 9 kHz | 135 Hz | 2789 Hz | 9,6 % |
| `skript2_V2_F2_fenrir_lebendig.mp4` | Stimmmischung 80 % am_fenrir + 20 % am_puck, gleiche EQ wie F1 | 131 Hz | 2855 Hz | 9,0 % |
| `skript2_V2_F3_fenrir_hell.mp4` | am_fenrir, Formanten +3 %, Tonhöhe +4 % (Praat), halbe EQ (−1 dB @ 250 Hz, +1,5 dB @ 3,5 kHz) | 141 Hz | 2579 Hz | 6,2 % |
| `skript2_V2_V_adam_vergleich.mp4` | Kokoro am_adam, unverändert | 117 Hz | 2377 Hz | 4,4 % |

Messwerte sind nur technische Orientierung, keine Hörfreigabe.
