import sys,re; sys.path.insert(0,'stimme_ethan')
import soundfile as sf, numpy as np, sherpa_onnx as s, glob, strict
W='m/sherpa-onnx-whisper-small/'
ASR=s.OfflineRecognizer.from_whisper(encoder=glob.glob(W+'*encoder.int8.onnx')[0],decoder=glob.glob(W+'*decoder.int8.onnx')[0],tokens=glob.glob(W+'*tokens.txt')[0],language='en',task='transcribe')
f,sr=sf.read(sys.argv[1],dtype='float32')
if f.ndim>1:f=f.mean(1)
Z=[l.split('s  ',1) for l in open(sys.argv[2]).read().splitlines()]
T=[float(a) for a,_ in Z]+[len(f)/sr]
norm=lambda x:re.sub(r"[^a-z' ]"," ",x.lower().replace('-',' ')).split()
bad=0;tot=0
for i,(a,txt) in enumerate(Z):
    seg=f[int(T[i]*sr):int(T[i+1]*sr)]
    st=ASR.create_stream(); st.accept_waveform(sr,seg); ASR.decode_stream(st); h=st.result.text.strip()
    w=norm(txt); hw=set(norm(h)); miss=[x for x in w if x not in hw]; tot+=len(w); bad+=len(miss)
    if miss: print(i,miss,'|',h)
print('Wortrate %.3f'%(1-bad/tot))
