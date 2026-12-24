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

## Runde 4: Original V2, Stimme höher

Feedback Resul: Skript 2 V2 ist gut, die Stimme soll höher. Grundlage ist die Original-Aufnahme V2 (Betonung, Pausen, Tempo, Text und Bild 1:1 unverändert). Nur Tonhöhe und Klangfarbe wurden angehoben (Praat „Change gender“, Tonhöhenverlauf und Dauer erhalten). Original: F0 Median 117 Hz. Lautheit ca. −19,4 LUFS.

| Datei (`runde4/`) | Tonhöhe | F0 Median | Formant-Faktor |
| --- | --- | --- | --- |
| `skript2_V2_original_H1_plus2.mp4` | +2 Halbtöne | 131 Hz | 1,03 |
| `skript2_V2_original_H2_plus3.mp4` | +3 Halbtöne | 139 Hz | 1,05 |
| `skript2_V2_original_H3_plus4.mp4` | +4 Halbtöne | 147 Hz | 1,07 |

## Runde 5: Neue Referenz (Zielwerte von ChatGPT)

Neue Referenz `v26044gc0000dc1l1b7og65us58g66u0 2.mp4` liegt Claude Code nicht vor. Gearbeitet wurde vorläufig mit den von ChatGPT gemessenen Zielwerten: F0-Median 149,6 Hz (103 bis 247 Hz), spektraler Schwerpunkt ca. 501 Hz, Energieverhältnis 1–4 kHz zu 0,1–1 kHz ca. −12,8 dB. Messung hier nach gleicher Methode (Praat 65–400 Hz, 10 ms, STFT 16 kHz, stimmhafte laute Frames); Kontrollwerte stimmen mit ChatGPT überein (Fenrir 134 Hz/515 Hz, Eric 155 Hz/307 Hz).

A bis D basieren auf der Original-Aufnahme V2 (Betonung, Pausen, Tempo 1:1). Präsenz-EQ: Hochpass 80 Hz, −2 dB @ 180 Hz, +5,5 dB breit @ 2,2 kHz (2 Oktaven Breite). Lautheit ca. −19,4 LUFS.

| Datei (`runde5/`) | Einstellung | F0 Median | Schwerpunkt | 1–4k/0,1–1k |
| --- | --- | --- | --- | --- |
| `skript2_V2_R5_A_H3_start.mp4` | H3 aus Runde 4 (+4 Halbtöne, Formant 1,07), unverändert | 146 Hz | 426 Hz | −18,4 dB |
| `skript2_V2_R5_B_H3_praesent.mp4` | H3 + Präsenz-EQ | 146 Hz | 520 Hz | −13,3 dB |
| `skript2_V2_R5_C_tiefer_praesent.mp4` | +3,5 Halbtöne, Formant 1,06, Präsenz-EQ | 142 Hz | 519 Hz | −13,4 dB |
| `skript2_V2_R5_D_hoeher_praesent.mp4` | +4,5 Halbtöne, Formant 1,08, Präsenz-EQ | 150 Hz | 525 Hz | −13,1 dB |
| `skript2_V2_R5_E_eric_alternative.mp4` | Kokoro am_eric (V2-Timing), Hochpass 80 Hz, −2 dB @ 180 Hz, −1,5 dB @ 2,2 kHz | 155 Hz | 342 Hz | −12,9 dB |
| Referenz (Werte ChatGPT) | – | 150 Hz | 501 Hz | −12,8 dB |

## Runde 6 (drei klar unterschiedliche Stimmcharaktere + D als Kontrolle)

Offline, kostenlos: Kokoro TTS (Stimmen-Mischung) + Praat "Change gender" + EQ, Lautheit -19,4 bis -19,6 LUFS, True Peak -1,5 dBTP. Text per Whisper small komplett korrekt erkannt, inkl. "Have you ever" (Betonung auf "Have" per Phonem gesetzt).

| Datei | Basis | F0 Median | Schwerpunkt | 1-4k/0,1-1k |
|---|---|---|---|---|
| A_hell_klar | am_liam 70 % + am_eric 30 %, Formant 1,06 | 148 Hz | 566 Hz | -7,7 dB |
| B_warm_resonant | am_michael 60 % + am_onyx 40 %, Formant 0,97 | 126 Hz | 327 Hz | -16,5 dB |
| C_jugendlich_lebendig | am_puck 70 % + am_echo 30 %, Formant 1,11 | 159 Hz | 523 Hz | -10,6 dB |
| D_kontrolle | unverändert R5_D_hoeher_praesent | 150 Hz | 525 Hz | -13,1 dB |

Abweichung: erster Satz startet bei 0,60 s statt 0,87 s und endet bei 3,10 s (vorher 2,96 s), damit "Have you ever" nicht zu stark gestaucht wird. Rest des Timings wie V2.

## Runde 7 (C natürlicher und wärmer + neue Grundstimme)

Kontrollen: runde6/skript2_V2_R6_C_jugendlich_lebendig.mp4 und runde6/skript2_V2_R6_D_kontrolle.mp4 (nicht erneut hochgeladen).
Timing wie Runde 6 (erster Satz 0,60 bis 3,10 s, "Have" per Phonem betont). Skripte: runde7/gen4.py (Kokoro, V2-Timing) und runde7/r6.py (Praat Change gender + EQ + loudnorm).

| Datei | Basis | Praat | EQ | F0 Median (10-90 %) | Schwerpunkt | 1-4k/0,1-1k | 5-10 kHz Anteil | LUFS |
|---|---|---|---|---|---|---|---|---|
| R6 C (Kontrolle) | am_puck 0,7 + am_echo 0,3 | 162 Hz, Formant 1,11 | Präsenz +3 dB | 159 (126-234) | 523 Hz | -10,6 dB | 3,1 % | -19,6 |
| C1_waermer_natuerlicher | am_puck 0,7 + am_echo 0,3 | 152 Hz, Formant 1,04 | HP 80, +1 dB 250 Hz, +3,5 dB 2,2 kHz, -1,5 dB 5,5 kHz | 150 (118-221) | 411 Hz | -12,4 dB | 2,0 % | -19,6 |
| C2_neue_grundstimme | am_adam 0,7 + am_liam 0,3 | 152 Hz, Formant 1,05 | HP 80, +1,5 dB 200 Hz, -1,5 dB 1,2 kHz, -2,5 dB 5 kHz | 151 (121-200) | 487 Hz | -10,7 dB | 1,5 % | -19,2 |

True Peak -1,5 dBTP, kein Clipping, Whisper small erkennt den Text vollständig korrekt.

## Runde 8: geklonte Erzählerstimme (Ordner runde8, Stimme in stimme_klon)

Stimme aus Resuls Referenz "Stimme.mp3" (Rechte laut Resul vorhanden), Musik offline entfernt, ZipVoice (offline, kostenlos). Ganze Sätze in natürlichem Tempo, keine Pitch-/Formant-Verschiebung, kein EQ außer Hochpass 70 Hz.

| Datei | Prompt | F0 Median | Schwerpunkt | 1-4k/0,1-1k | LUFS | Länge |
|---|---|---|---|---|---|---|
| A_klon_ruhig | prompt_A | 135 Hz (105-181) | 439 Hz | -11,2 dB | -19,4 | 19,44 s |
| B_klon_lebendig | prompt_B | 159 Hz (115-225) | 554 Hz | -11,3 dB | -19,2 | 19,34 s |
| Referenz | | 150 Hz (105-247) | 479 Hz | -12,6 dB | | |

Text per Whisper small vollständig erkannt. Timing: Satzstarts nah an V2, Sätze in natürlicher Länge, dadurch ca. 0,5 s länger; letztes Bild wird ca. 0,6 s gehalten.

## Runde 9: Klon verbessert (Ordner runde9)

Ähnlichkeit zur Referenzstimme 0,93 (vorher A 0,78, B 0,81). Ganzer Text in einem Zug, natürliches Tempo, Sprache 0,82 bis 16,05 s, Bild unverändert 18,85 s. F0 149 Hz (Referenz 150). -19,4 LUFS, True Peak -3,7 dBTP, kein Clipping, Text per Whisper korrekt. Einstellungen in stimme_klon/README.md.

## Runde 10: Klon mit Pausen wie die Referenz (Ordner runde10)

Gleiche Aufnahme wie Runde 9 (beste von 9 Takes), aber Satzpausen auf Referenzniveau verlängert: nach Satzenden +0,24 bis +0,35 s. Pausen > 150 ms: Referenz 6,0 pro 10 s, Median 0,34 s; Runde 10: 5,2 pro 10 s, Median 0,36 s (Runde 9: Median 0,18 s). Sprache 0,82 bis 18,14 s, Bild unverändert. Ähnlichkeit ohne Pausen gemessen 0,92 (wie Runde 9). -19,4 LUFS, True Peak -3,3 dBTP, Text per Whisper korrekt.

## Runde 11: Abhacken behoben, Frage-Betonung bei "lives" (Ordner runde11)

Analyse von Runde 10:
- Abhacken: harte Pegelabbrüche (> 25 dB in 5 ms) an Wortenden, im Klon 4,6 pro 10 s, in der Referenz 0. Teils vom Modell (Once, silence, seven, fence), teils durch meine Pausen-Schnitte (z. B. Ende von "lives").
- "lives": Satzmelodie fiel am Ende (Aussage, ASR "Nobody lives."), im Original V2 steigt sie als neugierige Frage an.

Lösung:
- `ausklang.py`: natürlicher Ausklang (60 ms) an harten Wortenden, bei Zischlauten mit spektral passendem Rauschen. Harte Abbrüche jetzt 0.
- `pausen.py`: Pausen nur am leisesten Punkt kurz vor dem nächsten Wort, mit 30-ms-Blenden.
- Satz 1 aus 12 Takes gewählt: Take mit steigender Frage-Melodie (147 auf 191 Hz bei "lives").
- EQ etwas weniger hell (+1,5 dB @3,5 kHz, treble +3 dB).

Ergebnis: Ähnlichkeit 0,91, F0 148 Hz, -19,4 LUFS, True Peak -2,9 dBTP, kein Clipping, Text per Whisper korrekt. Sprache 0,82 bis 18,23 s, Bild unverändert.

## Milo (The only person who), Stimme N
- Prompt `stimme_ethan/prompt_Nc` = prompt_N entrauscht (afftdn + agate), weniger Nebengeräusche zwischen den Wörtern.
- Aufruf: `MODEL=full GS=1.3 CLAR=3.5 REF=stimme_ethan/n_isoliert.flac PROMPT=stimme_ethan/prompt_Nc python3 stimme_ethan/ethan_tts.py stimme_ethan/milo_texte.py ex2/milo 2 6`
- Danach UVR-Stimmspur auf 48 kHz zurück, Pausen digital still, loudnorm -14 LUFS (Ergebnis `geschichten/milo_stimme_N.mp3`, 2:49, Wortrate 0.992).
- `wortfix.py`: Varianten einzelner Abschnitte testen (WOUT, WVAR). `pruef.py`: Wortprüfung der fertigen Datei je Abschnitt.
- "Then... Dude" wurde zu "Then a dude": Lösung Text `Then, dude, think bigger.`

## Milo Reality Show, Stimme N
- Text `stimme_ethan/realityshow_texte.py`, gleicher Aufruf wie Milo, danach `python3 stimme_ethan/saeubern.py final.wav final_clean.wav` (Hintergrund-Reste weg, Pausen still, -14 LUFS).
- Ergebnis `geschichten/milo_realityshow_stimme_N.mp3`, 2:33, 0 abgehackte Wortenden, Wortrate 0.973 (Rest nur Zahlenschreibweise und "past the").
- PHFIX neu: "stagehands" kam als "stage-i-hands" (espeak fügt ein ɪ ein).
- Verschluckte Wörter einzeln mit `wortfix.py` neu erzeugt: "violins," mit kurzer Pause, "stopped ." mit hörbarem t.

## Milo Himmel und Hölle, Stimme N
- Text `stimme_ethan/hoelle_texte.py`, gleicher Aufruf und gleiche Säuberung wie die Reality Show.
- Ergebnis `geschichten/milo_hoelle_stimme_N.mp3`, 2:36, 0 abgehackte Wortenden, kein Clipping, -13.6 LUFS, Wortrate 1.000.
- Wortprüfung: gleich klingende Wörter zählen als richtig ("banned" = "band", "Milo's" = "my lows", "bow" = "beau"), ebenso Zahlen als Ziffern und Schreibvarianten ("canceled"). `pruef.py` macht das jetzt auch.
- "From Mom." klang wie "For Mom": mit Nebenbetonung auf "from" neu erzeugt (Phonem fɹˌʌm).
- "when hell freezes over.": Rest des Füllworts ("ah") am Ende herausgeschnitten.

## Milo wählt sein Talent, Stimme N
- Text `stimme_ethan/talent_waehlen_texte.py` (33 Abschnitte), gleicher Aufruf und gleiche Säuberung wie die Reality Show.
- Ergebnis `geschichten/milo_talent_waehlen_stimme_N.mp3`, 1:51, 0 abgehackte Wortenden, kein Clipping, -13.5 LUFS, Wortrate 1.000.
- "Chase got winning" und "At two, Winning": "winning" am Phrasenende kam hauchig (CPPS unter 3). Mit Komma statt Punkt neu erzeugt, CPPS 4,0 und 3,9.
- "Behind Milo stood Emma": eine Regie-Pause nach "stood" landete mitten im Wort (zwischen s und t), daraus wurde "Milo's Dutema". Keine Regie-Pause nach Wörtern, deren Endkonsonant in einen Vokal übergeht.
- `pruef.py` schneidet die Abschnitte jetzt in der Mitte der nächsten Pause und polstert sie mit Stille wie die Take-Prüfung. Vorher fielen Wortenden an den Schnittkanten fälschlich durch ("airports" als "airport").
- Neue Schreibvarianten für den strengen Erkenner: yodling/yodelling = yodeling, lie in = lion, chase his = Chase's. "to see" wird mit vollem Vokal gesprochen (Phonem tʊ), sonst klingt es wie "as he".

## Milo bricht jeden Fluch, Stimme N
- Text `stimme_ethan/fluch_texte.py` (35 Abschnitte), gleicher Aufruf und gleiche Säuberung wie die Reality Show.
- Ergebnis `geschichten/milo_fluch_stimme_N.mp3`, 1:52, 0 abgehackte Wortenden, kein Clipping, -13.6 LUFS, Wortrate 1.000.
- Aussprache korrigiert: "bagpiper" las der Phonemizer als "bag-pipper" (jetzt bˈæɡpˌaɪpɚ). "We'll get" mit Nebenbetonung (wˌiːl), sonst klang es wie "will". "Good as new" mit vollem "as" (ˌæz), sonst klang es wie "is".
- "Good as new": Rest des Füllworts ("and") am Take-Ende, ersetzt durch die neue Variante.
- Nach "Crack." und "Nothing." machte das Modell keine Pause, und die Regie konnte keine einfügen (Laute gehen ineinander). "Crack..." mit Auslassungspunkten neu erzeugt. Bei "Nothing." die Pause von Hand an der leisesten Stelle zwischen ng und h eingesetzt; mit Auslassungspunkten sprach das Modell "Nothing, a hi".
- Neue Schreibvarianten für den strengen Erkenner: dornobs = doorknobs, bys = buys, glew = glue, padded = patted, U S B = USB. Bei "Milo" + Konsonant (milotted, milocked) hört er den Namen nicht, dort prüft Whisper die Wörter.
