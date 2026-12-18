# Regie fuer Stimme B: Pausen und Betonung nach Inhalt, auf einen fertigen Take angewendet.
# Markup im Text:  wort{250} = 250 ms Pause nach dem Wort,  *wort* = betont (+2,5 dB, ohne Tonhoehen-Eingriff,
#                  der kostet Klarheit), _wort_ = langsamer (PSOLA-Dehnung, sparsam einsetzen).
# Pausen werden nur an Stellen eingefuegt, wo die Stimme ohnehin absetzt (Stille oder Verschluss < -40 dB);
# mitten in ineinander uebergehende Laute ('In my town') wuerde Stille das Wort zerstoeren ('town' -> 'account'). Beispiel: "_In_{70} _my_{70} *town*.{450} Every ..."
import re, numpy as np, parselmouth, sys, os
from parselmouth.praat import call
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import strict
def parse(m):
    out=[]
    for tok in m.split():
        p=re.search(r'\{(\d+)\}',tok); pause=int(p.group(1)) if p else 0; t=re.sub(r'\{\d+\}','',tok)
        st='stress' if re.search(r'\*[^*]+\*',t) else 'slow' if re.search(r'_[^_]+_',t) else None
        out.append(dict(w=strict.words(t.replace('*','').replace('_',' '))[0] if strict.words(t.replace('*','')) else '',pause=pause,mode=st))
    return out
def plain(m): return re.sub(r'\{\d+\}','',m).replace('*','').replace('_','')
def db5(a,sr):
    fr=int(.005*sr); return fr,20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
def starts(a,sr):
    import subprocess, soundfile as sf, tempfile
    f=tempfile.NamedTemporaryFile(suffix='.wav',delete=False).name; sf.write(f,a,sr); a16=strict.load(f); os.unlink(f)
    st=strict._r.create_stream(); st.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),a16,np.zeros(8000,np.float32)])); strict._r.decode_stream(st)
    W=[]
    for t,tok in zip(st.result.timestamps,st.result.tokens):
        if tok[:1] in ('▁',' ') or not W: W.append([t-0.25,tok.strip('▁ ').lower().replace("'",'')])
        else: W[-1][1]+=tok.lower().replace("'",'')
    return W
def emph(seg,sr,mode):
    snd=parselmouth.Sound(seg.astype(float),sr); d=snd.duration
    man=call(snd,'To Manipulation',0.01,75,400)
    if mode=='stress':
        pt=call(man,'Extract pitch tier'); call(pt,'Formula',f'self*(1+0.07*sin(pi*min(max(x/{d},0),1)))'); call([pt,man],'Replace pitch tier')
    dt=call('Create DurationTier','d',0,d); call(dt,'Add point',d/2,1.12 if mode=='stress' else 1.18); call([dt,man],'Replace duration tier')
    y=np.array(call(man,'Get resynthesis (overlap-add)').values[0],dtype=np.float32)
    if mode=='stress': y*=10**(2.5/20)
    return y
def xjoin(parts,sr,ms=8):
    out=parts[0]
    for p in parts[1:]:
        n=min(int(ms/1000*sr),len(out),len(p))
        if n<2: out=np.concatenate([out,p]); continue
        r=np.linspace(0,1,n); out=np.concatenate([out[:-n],out[-n:]*(1-r)+p[:n]*r,p[n:]])
    return out
def apply(a,sr,markup,report=False):
    M=parse(markup); W=starts(a,sr); fr,db=db5(a,sr)
    ws=[w for w,_ in [(m['w'],0) for m in M]]; hw=[x[1] for x in W]
    import difflib
    sm=difflib.SequenceMatcher(None,ws,hw,autojunk=False); idx={}
    for b in sm.get_matching_blocks():
        for k in range(b.size): idx[b.a+k]=b.b+k
    nz=np.where(db>-60)[0]; s_beg,s_end=nz[0]*fr,(nz[-1]+1)*fr
    # Wortgrenzen: Pegelminimum (bzw. Mitte einer Stille) kurz vor dem naechsten Wortanfang
    B=[s_beg]; gapinfo=[(0,0)]
    for k in range(1,len(M)):
        if k not in idx: B.append(None); gapinfo.append((0,0)); continue
        t=W[idx[k]][0]; lo=max(int((t-0.14)/0.005),B[-1]//fr+4 if B[-1] else 0); hi=max(lo+1,int((t+0.03)/0.005))
        seg=db[lo:hi]; sil=np.where(seg<-50)[0]
        if len(sil): g0,g1=lo+sil[0],lo+sil[-1]+1; B.append(((g0+g1)//2)*fr); gapinfo.append((g0*fr,g1*fr))
        else: j=lo+int(np.argmin(np.convolve(seg,np.ones(3)/3,'same'))); B.append(j*fr); gapinfo.append((0,0))
    B.append(s_end); log=[]
    pieces=[a[:s_beg]]; carry=0
    for k,m in enumerate(M):
        b0=B[k]; b1=next((x for x in B[k+1:] if x is not None),s_end)
        if b0 is None: continue
        w=a[b0+carry:b1]; carry=0
        if m['mode'] and len(w)>int(.06*sr): w=emph(w,sr,m['mode']); log.append(m['mode']+':'+m['w'])
        pieces.append(w)
        if m['pause'] and k<len(M)-1:
            g0,g1=gapinfo[k+1] if k+1<len(gapinfo) else (0,0); have=(g1-g0)/sr
            add=max(0,m['pause']/1000-have); bb=B[k+1]
            if have>m['pause']/1000+0.06:   # Modell-Pause zu lang: auf Zielwert kuerzen (Mitte der Stille)
                ex=int((have-m['pause']/1000)*sr); half=max(0,(g1-g0)//2-int(.03*sr)); c1=min(ex//2,half,len(pieces[-1])//2)
                pieces[-1]=pieces[-1][:len(pieces[-1])-c1]; carry=min(ex-c1,half); log.append(f"{m['w']}-{int((c1+carry)/sr*1000)}ms")
            safe=have>0.015 or (bb is not None and db[min(len(db)-1,bb//fr)]<-40)
            if add>0 and not safe: log.append(f"{m['w']}: Pause uebersprungen (Laute gehen ineinander)")
            elif add>0:
                n=int(.006*sr); pieces[-1]=pieces[-1].copy(); pieces[-1][-n:]*=np.linspace(1,0,n)  # sanft aus
                pieces.append(np.zeros(int(add*sr),np.float32)); log.append(f"{m['w']}+{int(add*1000)}ms")
                nxt_fade=True
    pieces.append(a[s_end:])
    # Teile mit kurzen Ueberblendungen verbinden, nur zwischen Sprachstuecken
    out=pieces[0]
    for p in pieces[1:]:
        if len(p)==0: continue
        if not p.any() or not out[-int(.01*sr):].any(): 
            if p.any():
                n=min(int(.006*sr),len(p)); p=p.copy(); p[:n]*=np.linspace(0,1,n)
            out=np.concatenate([out,p])
        else: out=xjoin([out,p],sr,6)
    return (out.astype(np.float32),log) if report else out.astype(np.float32)
if __name__=='__main__':
    import soundfile as sf
    a,sr=sf.read(sys.argv[1],dtype='float32'); y,l=apply(a,sr,sys.argv[3],report=True); sf.write(sys.argv[2],y,sr); print(l)
