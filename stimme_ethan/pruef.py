import sys,re; sys.path.insert(0,'stimme_ethan')
import soundfile as sf, numpy as np, sherpa_onnx as s, glob, strict
W='m/sherpa-onnx-whisper-small/'
ASR=s.OfflineRecognizer.from_whisper(encoder=glob.glob(W+'*encoder.int8.onnx')[0],decoder=glob.glob(W+'*decoder.int8.onnx')[0],tokens=glob.glob(W+'*tokens.txt')[0],language='en',task='transcribe')
f,sr=sf.read(sys.argv[1],dtype='float32')
if f.ndim>1:f=f.mean(1)
Z=[l.split('s  ',1) for l in open(sys.argv[2]).read().splitlines()]
T=[float(a) for a,_ in Z]+[len(f)/sr]
_EIN='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
_ZEHN='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(n):   # Whisper schreibt Zahlen als Ziffern ('10,000 years')
    if n<20: return _EIN[n]
    if n<100: return _ZEHN[n//10]+(' '+_EIN[n%10] if n%10 else '')
    if n<1000: return _EIN[n//100]+' hundred'+(' '+n2w(n%100) if n%100 else '')
    return n2w(n//1000)+' thousand'+(' '+n2w(n%1000) if n%1000 else '')
def num(t):
    t=re.sub(r'(\d),(\d{3})',r'\1\2',t).replace('%',' percent')
    return re.sub(r'\d+',lambda m:n2w(int(m.group())) if len(m.group())<7 else m.group(),t)
norm=lambda x:re.sub(r"[^a-z ]"," ",num(x).lower().replace('-',' ').replace("'",'').replace('’','')).split()
bad=0;tot=0
for i,(a,txt) in enumerate(Z):
    seg=f[int(T[i]*sr):int(T[i+1]*sr)]
    st=ASR.create_stream(); st.accept_waveform(sr,seg); ASR.decode_stream(st); h=st.result.text.strip()
    w=norm(txt); hw=set(strict.homo(norm(h),set(w)));   # 'Band forever' = 'Banned forever'
    hl=strict.homo(norm(h),set(w)); hw|={hl[i]+hl[i+1] for i in range(len(hl)-1)}
    miss=[x for i,x in enumerate(w) if x not in hw and not (i+1<len(w) and w[i]+w[i+1] in hw) and not (i>0 and w[i-1]+w[i] in hw)]; tot+=len(w); bad+=len(miss)
    if miss: print(i,miss,'|',h)
print('Wortrate %.3f'%(1-bad/tot))
