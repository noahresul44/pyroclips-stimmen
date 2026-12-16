# studio.sh in out [rnn_mix] -> Studio-Kette
in=$1; out=$2; MIX=${3:-0.8}; R=${RNN:-rnn/std.rnnn}  # RNNoise-Modell std.rnnn aus github.com/richardpl/arnndn-models
pre="aresample=48000:resampler=soxr,arnndn=m=$R:mix=$MIX,highpass=f=75,equalizer=f=180:t=q:w=1:g=-1.5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=750:t=q:w=1:g=2,equalizer=f=1900:t=q:w=0.9:g=-4.5,equalizer=f=4800:t=q:w=1.0:g=3,treble=g=4:f=9000:w=0.6,aexciter=level_in=1:level_out=1:amount=2:drive=5:blend=0:freq=7500:ceil=18000,deesser=i=0.4:m=0.5:f=0.5,acompressor=threshold=-21dB:ratio=3.5:attack=4:release=70:makeup=2,"
j=$(ffmpeg -hide_banner -i $in -af "${pre}loudnorm=I=-14:TP=-1.5:LRA=8:print_format=json" -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$j" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i $in -af "${pre}loudnorm=I=-14:TP=-1.5:LRA=8:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.89:level=false" -ar 48000 $out
