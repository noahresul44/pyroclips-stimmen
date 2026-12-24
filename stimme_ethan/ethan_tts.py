#!/usr/bin/env python3
"""Stimme B ("Ethan") sprechen: ganze Abschnitte am Stueck, letztes Wort per Fueller-Trick geschuetzt,
pro Abschnitt bester Take nach Klarheit (CPPS) + Aehnlichkeit, Wortpruefung per Whisper, natuerlicher Ausklang abgehackter Wortenden (tailfix),
Zusammensetzen mit Pausen, Studio-Kette. Aufruf (im Ordner mit m/ zv/ spk/ rnn/ und stimme_ethan/):
  python3 stimme_ethan/ethan_tts.py texte.py ausgabe_ordner [N_gute=2] [NMAX=6]
texte.py enthaelt C=[("Satz. Satz.", pause_danach_s), ...]; Regie-Markup im Satz moeglich (siehe regieE.py)
"""
import sys, os, re, json, difflib, subprocess, shutil, runpy
import numpy as np, soundfile as sf, sherpa_onnx as s, parselmouth
from parselmouth.praat import call
from kokoro_onnx import Kokoro
D=os.path.dirname(os.path.abspath(__file__))
C=runpy.run_path(sys.argv[1])['C']; OUT=sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 2; NMAX=int(sys.argv[4]) if len(sys.argv)>4 else 6
os.makedirs(OUT+'/takes',exist_ok=True)
MODEL=os.environ.get('MODEL','full')  # full = klarer (Standard), distill = 4x schneller
ZV='zv/sherpa-onnx-zipvoice-zh-en-emilia/' if MODEL=='full' else 'zv/sherpa-onnx-zipvoice-distill-zh-en-emilia/'
GS,STEPS=(1.0,24) if MODEL=='full' else (3.0,16)
GS=float(os.environ.get('GS',GS)); PROMPT=os.environ.get('PROMPT',D+'/prompt_Bc')
sys.path.insert(0,D); import tailfix, strict, regieE, melodie
MELK=float(os.environ.get('MELK',1.0))  # Satzmelodie-Verstaerkung (1 = aus)
K=Kokoro('m/kokoro-v1.0.onnx','m/voices-v1.0.bin')
VOC={l.split('\t')[0] for l in open(ZV+'tokens.txt',encoding='utf8').read().split('\n') if '\t' in l}
TTS=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(zipvoice=s.OfflineTtsZipvoiceModelConfig(tokens=ZV+'tokens.txt',encoder=ZV+'text_encoder.onnx',decoder=ZV+'fm_decoder.onnx',vocoder='zv/vocos_24khz.onnx',guidance_scale=GS),num_threads=4)))
P,PSR=sf.read(PROMPT+'.wav',dtype='float32'); PT=open(PROMPT+'.txt').read().strip()
PHFIX=[('ɔnðə','ɔn ðə'),('fˈæʃən','fˈæːʃən'),('nˈoʊʌ,','nˈoʊwə,'),('stˈeɪdʒɪhˌændz','stˈeɪdʒhˌændz'),('bˈʌʔnz','bˈʌtənz'),('mˈɪʔnz','mˈɪtənz'),('dʒˈʌst tə sˈiː','dʒˈʌst tʊ sˈiː'),('bˈæɡpɪpɚ','bˈæɡpˌaɪpɚ'),('wiːl ɡɛt','wˌiːl ɡɛt'),('ɡˈʊd æz nˈuː','ɡˈʊd ˌæz nˈuː')]  # 'Noah,' kam sonst als 'No,'  # 'Fashion' kam sonst immer als 'Fash' heraus
def ph(t):
    x=K.tokenizer.phonemize(t,'en-us')
    for a,b in PHFIX: x=x.replace(a,b)
    return x
def tok(x): return [c for c in x if c in VOC]
FILL=' And so.'
def db5(a,sr):
    fr=int(.005*sr); return fr,20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
def cut_before_filler(a,sr=24000):
    fr,db=db5(a,sr); sil=db<-60; gaps=[]; i=0
    while i<len(sil):
        if sil[i]:
            j=i
            while j<len(sil) and sil[j]: j+=1
            if (j-i)*fr/sr>=0.03: gaps.append((i,j))
            i=j
        else: i+=1
    gaps=[g for g in gaps if g[0]*fr/sr>0.5 and g[1]<len(sil)]
    if not gaps: return None
    i,j=gaps[-1]; rest=len(a)/sr-j*fr/sr
    if rest>1.2 or rest<0.3: return None
    return a[:i*fr+min(int(.03*sr),(j-i)*fr//2)]
def gen(text):
    c=s.GenerationConfig(); c.reference_audio=P.tolist(); c.reference_sample_rate=PSR; c.reference_text=PT; c.speed=float(os.environ.get('SPEED_SHORT',0.9)) if len(text.split())<=3 else 1.0; c.num_steps=STEPS
    c.tokens=[tok(ph(PT)),tok(ph(text)+' . . . '+ph(FILL.strip()))]
    b=cut_before_filler(np.array(TTS.generate(text+FILL,c).samples,dtype=np.float32))
    return None if b is None else tailfix.cut_island(b,24000)
# Whisper
W='m/sherpa-onnx-whisper-small/'; import glob
ASR=s.OfflineRecognizer.from_whisper(encoder=glob.glob(W+'*encoder.int8.onnx')[0],decoder=glob.glob(W+'*decoder.int8.onnx')[0],tokens=glob.glob(W+'*tokens.txt')[0],language='en',task='transcribe')
def to16(a,sr):
    sf.write('_e16.wav',a,sr); subprocess.run(['ffmpeg','-v','error','-y','-i','_e16.wav','-ac','1','-ar','16000','_e16b.wav'],check=True); return sf.read('_e16b.wav',dtype='float32')[0]
def asr(a,sr):
    b=to16(np.concatenate([np.zeros(int(.5*sr),np.float32),a,np.zeros(int(1.5*sr),np.float32)]),sr)
    st=ASR.create_stream(); st.accept_waveform(16000,b); ASR.decode_stream(st); return st.result.text.strip()
NUM={'98':'ninety eight','99':'ninety nine','100':'hundred','8':'eight','4':'four','12':'twelve','300':'three hundred','1':'one','2':'two','3':'three','5':'five','10':'ten','40':'forty','50':'fifty','4th':'fourth','7':'seven','9':'nine','11':'eleven','30000':'thirty thousand','30':'thirty','1000':'thousand','19':'nineteen','14':'fourteen','15':'fifteen','20':'twenty'}
_EIN='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
_ZEHN='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(n):   # Whisper schreibt Zahlen oft als Ziffern ('10,000 years'): zurueck in Woerter
    if n<20: return _EIN[n]
    if n<100: return _ZEHN[n//10]+(' '+_EIN[n%10] if n%10 else '')
    if n<1000: return _EIN[n//100]+' hundred'+(' '+n2w(n%100) if n%100 else '')
    return n2w(n//1000)+' thousand'+(' '+n2w(n%1000) if n%1000 else '')
def words(t):
    t=re.sub(r'\$\s?([\d,]+)(\s*(million|thousand))?',lambda m:m.group(1)+(m.group(2) or '')+' dollars',t)   # '$100' -> '100 dollars'
    t=re.sub(r'(\d),(\d{3})',r'\1\2',t)   # '30,000' -> '30000'
    w=[]
    t=t.replace('%',' percent')   # Whisper schreibt '12%'
    for x in re.findall(r"[a-z0-9]+",t.lower().replace('-',' ').replace("'",'').replace('’','')): w+=NUM.get(x,n2w(int(x)) if x.isdigit() and len(x)<7 else x).split()
    return [x for i,x in enumerate(w) if not (x in ('a','one') and i+1<len(w) and w[i+1] in ('hundred','thousand','million'))]
# Sprecher-Aehnlichkeit zu Ethan
EX=s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model='spk/wespeaker_en_voxceleb_resnet34.onnx',num_threads=4))
def emb(a16):
    st=EX.create_stream(); st.accept_waveform(16000,a16); st.input_finished(); e=np.array(EX.compute(st)); return e/np.linalg.norm(e)
# REF = Zielstimme fuer Aehnlichkeit und Klang-EQ
_ra,_rs=sf.read(os.environ.get('REF',D+'/ethan_isoliert.flac'),dtype='float32'); _r=to16(_ra if _ra.ndim==1 else _ra.mean(1),_rs)
REF=np.mean([emb(_r[int(t*16000):int((t+8)*16000)]) for t in range(10,115,8)],axis=0); REF/=np.linalg.norm(REF)
def sim(a,sr):
    b=to16(a,sr); F=160; keep=[b[i:i+F] for i in range(0,len(b)-F,F) if 20*np.log10(np.sqrt((b[i:i+F]**2).mean())+1e-7)>-45]
    return float(emb(np.concatenate(keep))@REF)
def cpps(a,sr):
    pc=call(parselmouth.Sound(a.astype(float),sr),'To PowerCepstrogram',60,0.002,5000,50)
    return call(pc,'Get CPPS',False,0.01,0.001,60,330,0.05,'Parabolic',0.001,0,'Exponential decay','Robust')
def check(a,sr,text):
    fr,db=db5(a,sr); nz=np.where(db>-60)[0]; air=len(a)/sr-(nz[-1]+1)*fr/sr; endlvl=db[-3:].max()
    t=asr(a,sr); e,g=words(text),words(t); g=strict.homo(g,set(e))   # 'Band forever' = 'Banned forever'
    gj=set(g)|{g[i]+g[i+1] for i in range(len(g)-1)}   # Getrennt/zusammen geschrieben zaehlt gleich ('uninvent' = 'un invent')
    missing=[x for i,x in enumerate(e) if x not in gj and not (i+1<len(e) and e[i]+e[i+1] in gj) and not (i>0 and e[i-1]+e[i] in gj)]; m=difflib.SequenceMatcher(None,''.join(e),''.join(g)).ratio()
    sm_,smiss,_=strict.score_a(a,sr,text)   # strenger Erkenner: verschluckte Woerter/Endungen
    missing+=smiss
    good=sm_>=0.99 and not missing and endlvl<=-55 and air>=0.02 and m>=0.9 and len(''.join(g))<=len(''.join(e))+3
    return good,t,missing,m
def softfix(a,sr):
    fr,db=db5(a,sr)
    for j in np.where(((db[1:]-db[:-1])<-25)&(db[:-1]>-45))[0]:
        e=(j+1)*fr; s0=e-int(.025*sr); a[s0:e]*=np.linspace(1,0,e-s0)**1.5
    return a
def trim(a,sr=24000):
    # bis -75 dB behalten (nach der Lautheits-Anhebung waere ein Schnitt bei -60 dB als Abbruch hoerbar), weich ausblenden
    fr,db=db5(a,sr); nz=np.where(db>-75)[0]; b=a[max(0,nz[0]*fr-int(.01*sr)):min(len(a),(nz[-1]+1)*fr+int(.03*sr))].copy()
    n=int(.02*sr); b[-n:]*=np.cos(np.linspace(0,np.pi/2,n))**2; return b
def score(cp,sm,sd,fm):
    # Klarheit + Aehnlichkeit + Satzmelodie (Ethan: 5,5 bis 6,8 HT), Strafe wenn deutlich hoeher/tiefer als Ethan (~172 Hz)
    # Klarheit nur bis 5 belohnen: darueber klingt die Stimme ueberglatt/roboterhaft (Ethan echt: CPPS 4,45)
    return 2*min(cp,5.0)-1.0*max(0,cp-6.0)+12*sm+2.5*sd-0.12*max(0,abs(fm-172)-12)
LOG=OUT+'/takes/log.json'; L=json.load(open(LOG)) if os.path.exists(LOG) else {}
best={}
for i,(mark,gap) in enumerate(C):
    text=regieE.plain(mark); good=[]
    for k in range(NMAX):
        p=f'{OUT}/takes/c{i:02d}_{k}.wav'
        if p not in L:
            a=gen(text)
            if a is None: L[p]={'ok':False,'why':'kein Schnitt'}; json.dump(L,open(LOG,'w'),indent=0); print(i,k,'kein Schnitt',flush=True); continue
            sf.write(p,a,24000); g,t,miss,m=check(a,24000,text); cp=float(cpps(a,24000)); sm=sim(a,24000)
            f0=parselmouth.Sound(a.astype(float),24000).to_pitch(time_step=.01,pitch_floor=65,pitch_ceiling=400).selected_array['frequency']; v=f0[f0>0]; sd=float((12*np.log2(v/np.median(v))).std())
            fm=float(np.median(v))
            L[p]=dict(ok=bool(g),cpps=cp,sim=sm,melodie=sd,f0=fm,score=score(cp,sm,sd,fm),asr=t,fehlt=miss); json.dump(L,open(LOG,'w'),indent=0)
            print(i,k,'OK' if g else '--',f'cpps{cp:.2f} sim{sm:.3f} mel{sd:.2f}',miss,t,flush=True)
        if L[p].get('ok'): good.append(p)
        if len(good)>=N: break
    if not good:
        # Notloesung: Take mit den wenigsten Erkennerfehlern (z. B. Lautwoerter wie 'boing' kennt der Erkenner nicht), dann bester Score
        alle=[q for q in (f'{OUT}/takes/c{i:02d}_{k}.wav' for k in range(NMAX)) if q in L and 'score' in L[q]]
        if not alle: print(i,'KEIN Take: Text pruefen'); sys.exit(1)
        good=[min(alle,key=lambda q:(len(L[q]['fehlt']),-L[q]['score']))]; print(i,'WARNUNG kein fehlerfreier Take, nehme',good[0],L[good[0]]['fehlt'],flush=True)
    best[i]=max(good,key=lambda q:L[q]['score']); print(i,'->',best[i],flush=True)
z=lambda x: np.zeros(int(x*24000),np.float32); parts=[z(.3)]; t=.3; marks=[]
for i,(mark,gap) in enumerate(C):
    text=regieE.plain(mark); a=tailfix.cut_island(sf.read(best[i],dtype='float32')[0],24000)
    if MELK>1: a=melodie.apply(a,24000,MELK)
    if mark!=text: a,rl=regieE.apply(a,24000,mark,report=True); print(i,'Regie:',rl)
    a=trim(tailfix.fix(a,24000)); marks.append(f'{t:7.2f}s  {text}'); parts+=[a,z(gap)]; t+=len(a)/24000+gap
y=tailfix.cleanpauses(np.concatenate(parts+[z(.2)]),24000,thr=-50); sf.write(OUT+'/roh.wav',y,24000); open(OUT+'/zeiten.txt','w').write('\n'.join(marks))
import post6   # v6: Spektrum an Ethan angeglichen, keine Kompression, ruhigere Huellkurve
post6.run(OUT+'/roh.wav',OUT+'/final.wav',float(os.environ.get('PITCH',1.0)),float(os.environ.get('LEGATO',0.25)))
f,sr=sf.read(OUT+'/final.wav',dtype='float32')
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'/final.wav','-c:a','libmp3lame','-b:a','256k',OUT+'/final.mp3'],check=True)
_,rep=tailfix.fix(f,sr,report=True)
print('Dauer %.1f s, abgehackte Wortenden %d, Clipping %d'%(len(f)/sr,len(rep),int((np.abs(f)>=0.999).sum())))
