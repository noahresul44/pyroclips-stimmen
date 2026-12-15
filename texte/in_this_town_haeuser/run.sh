cd /tmp/claude-0/s/149637921193/scratchpad
python3 haus/gen3.py 1.0 0,1 $(python3 -c "print(','.join(map(str,range(39))))") > haus/gen.log 2>&1
python3 haus/pick.py > haus/pick1.log 2>&1
F=$(grep fehlend haus/pick1.log | sed 's/fehlend: //')
echo "fehlend nach ganzen Saetzen: $F"
[ -n "$F" ] && python3 haus/autosub.py $F 12 2>&1 | grep -v -e CapNum -e Warning > haus/sub.log
grep -e KEIN haus/sub.log
python3 haus/pick.py 2>&1 | grep fehlend
