# Ethan-Kette v2: Matching-EQ zu Ethans Original, Praesenz fuer Verstaendlichkeit,
# KEIN Rauschfilter/De-Esser (die fressen Wortenden), sanfte Kompression, -14 LUFS
in=$1; out=$2; D=$(dirname "$0")
python3 "$D/matcheq.py" apply "$D/eq.npy" "$in" "$out.eq.wav"
pre="aresample=48000:resampler=soxr,highpass=f=70,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=2:attack=8:release=90:makeup=2,"
j=$(ffmpeg -hide_banner -i "$out.eq.wav" -af "${pre}loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$j" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$out.eq.wav" -af "${pre}loudnorm=I=-14:TP=-1.5:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.89:level=false" -ar 48000 "$out"
rm -f "$out.eq.wav"
