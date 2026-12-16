# master.sh in out preset(alt|laut) target_lufs
in=$1; out=$2; preset=$3; I=$4
if [ "$preset" = alt ]; then pre="highpass=f=60,treble=g=-2:f=3500:w=0.7,"; TP=-2
else pre="highpass=f=70,equalizer=f=160:t=q:w=1:g=2,treble=g=-2.5:f=4000:w=0.7,acompressor=threshold=-22dB:ratio=3:attack=5:release=80:makeup=2,"; TP=-1; fi
j=$(ffmpeg -hide_banner -i $in -af "${pre}loudnorm=I=$I:TP=$TP:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$j" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i $in -af "${pre}loudnorm=I=$I:TP=$TP:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 $out
