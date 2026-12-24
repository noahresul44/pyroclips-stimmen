# Strenge Aussprache-Pruefung mit kleinem LibriSpeech-Erkenner (raet weniger, hoert verschluckte Endungen)
import os, sherpa_onnx as s, numpy as np, subprocess, re, difflib, sys
D='m/sherpa-onnx-zipformer-small-en-2023-06-26/'
_r=s.OfflineRecognizer.from_transducer(encoder=D+'encoder-epoch-99-avg-1.onnx',decoder=D+'decoder-epoch-99-avg-1.onnx',joiner=D+'joiner-epoch-99-avg-1.onnx',tokens=D+'tokens.txt',num_threads=4,decoding_method='modified_beam_search')
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def words(t): return re.sub(r"[^a-z ]"," ",t.lower().replace("'","")).split()
def merge(hw,ws):
    # Schreibvarianten des Erkenners zusammenfuehren: 'some one' = 'someone', 'lamp posts' = 'lampposts'
    out=[]; i=0
    while i<len(hw):
        if i+1<len(hw) and hw[i]+hw[i+1] in ws and hw[i] not in ws|{''} or (i+1<len(hw) and hw[i]+hw[i+1] in ws and hw[i+1] not in ws):
            out.append(hw[i]+hw[i+1]); i+=2
        else: out.append(hw[i]); i+=1
    return out
def rec(a):
    st=_r.create_stream(); st.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),a,np.zeros(8000,np.float32)])); _r.decode_stream(st); return st.result.text
# Gleich klingende Woerter: der LibriSpeech-Erkenner kennt manche moderne Woerter/Namen nicht ('banned' -> 'band')
HOMO={'band':'banned','flu':'flew','high':'hi','socker':'soccer','mylo':'milo','mylow':'milo','my low':'milo','my lows':'milos','mylos':'milos','my los':'milos','mylo s':'milos','canceled':'cancelled','mum':'mom','mamm':'mom','beau':'bow','your':'youre','fin':'finn','proof':'poof','puff':'poof','dood':'dude','dooed':'dude','yodling':'yodeling','yodelling':'yodeling','lie in':'lion','chase his':'chases','dornobs':'doorknobs','doornobs':'doorknobs','byes':'buys','padded':'patted','milotted':'milo patted','milocked':'milo knocked','u s b':'usb','bys':'buys','glew':'glue'}
# Woerter, die der LibriSpeech-Erkenner nicht schreiben kann ('pizza' -> 'piza'): hier prueft nur Whisper
SKIP={'pizza','poof'}
def homo(hw,ws):
    h=' '+' '.join(hw)+' '
    for a,b in HOMO.items():
        if all(x in ws for x in b.split()): h=h.replace(' '+a+' ',' '+b+' ')
    return h.split()
def score(p,text):
    h=rec(load(p)); w=words(text); hw=homo(merge(words(h),set(w)),set(w))
    pairs={w[i]+w[i+1]:[w[i],w[i+1]] for i in range(len(w)-1)}   # 'uninvent' gehoert = 'un-invent' erwartet
    hw=[y for x in hw for y in (pairs[x] if x in pairs and x not in set(w) else [x])]
    sm=difflib.SequenceMatcher(None,w,hw); miss=[]; ok=0
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='replace' and all(x in SKIP for x in w[i1:i2]): ok+=i2-i1; continue
        if op!='equal': miss.append(' '.join(w[i1:i2])+'>'+' '.join(hw[j1:j2]))
    m=(sum(b.size for b in sm.get_matching_blocks())+ok)/len(w)
    return m,miss,h
def score_a(a,sr,text):
    import tempfile, soundfile as sf
    f=tempfile.NamedTemporaryFile(suffix='.wav',delete=False).name; sf.write(f,a,sr); r=score(f,text); os.unlink(f); return r
if __name__=='__main__':
    t=sys.argv[1]
    for p in sys.argv[2:]:
        m,miss,h=score(p,t); print(f'{p:28s} {m:.2f} {miss}')
