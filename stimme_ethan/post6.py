# Nachbearbeitung v6: Tonhoehe leicht absenken, Lautstaerke-Huellkurve glaetten (fluessiger, weniger abgehackt),
# Spektrum iterativ an Ethans Original angleichen (gemessen, nicht geschaetzt), KEINE Kompression, nur Lautheit.
# Aufruf: python3 post6.py roh.wav final.wav [pitch=0.95] [legato=0.35]
import sys, os, subprocess, json, numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import matcheq, tailfix
REF=os.environ.get('REF',D+'/ethan_isoliert.flac')
def pitch(a,sr,pf):
    if abs(pf-1)<1e-3: return a
    s=parselmouth.Sound(a.astype(float),sr); man=call(s,'To Manipulation',0.01,70,400); pt=call(man,'Extract pitch tier')
    call(pt,'Multiply frequencies',0,s.duration,pf); call([pt,man],'Replace pitch tier')
    y=np.array(call(man,'Get resynthesis (overlap-add)').values[0],dtype=np.float32)[:len(a)]
    return np.pad(y,(0,len(a)-len(y)))
def legato(a,sr,amt):
    if amt<=0: return a
    def env(n):
        w=np.ones(n)/n; return np.sqrt(np.convolve(a.astype(float)**2,w,'same'))+1e-9
    e1,e4=env(int(.010*sr)),env(int(.045*sr)); g=(e4/e1)**amt
    rel=20*np.log10(e4)-np.percentile(20*np.log10(e4),95)
    g=np.where(rel>-30,np.clip(g,10**(-3/20),10**(3/20)),1.0)   # nur in Sprache, max +-3 dB
    w=np.hanning(int(.008*sr)); w/=w.sum(); return (a*np.convolve(g,w,'same')).astype(np.float32)
def fir(a,sr,B,d):
    L=1025; f=np.fft.rfftfreq(4096,1/sr); g=10**(np.interp(np.log(np.maximum(f,1)),np.log(B),d)/20)
    h=np.fft.fftshift(np.fft.irfft(g,4096))[2048-L//2:2048+L//2+1]*np.hanning(L); M=len(a)+L
    return np.fft.irfft(np.fft.rfft(a,M)*np.fft.rfft(h,M),M)[L//2:L//2+len(a)].astype(np.float32)
def match(a,sr,it=3):
    R=matcheq.bands(matcheq.lts([REF])); tot=np.zeros(len(matcheq.B))
    for k in range(it):
        sf.write('_m.wav',fir(a,sr,matcheq.B,tot),sr); g=matcheq.bands(matcheq.lts(['_m.wav']))
        d=R-g; d-=np.interp(1000,matcheq.B,d); d=np.convolve(np.pad(d,1,mode='edge'),np.ones(3)/3,'valid')
        tot=np.clip(tot+0.8*d,-8,8)
        pres=(matcheq.B>1200)&(matcheq.B<5000); tot[pres]=np.maximum(tot[pres],-0.5)  # Praesenz nie absenken: Konsonanten bleiben deutlich
        tot[matcheq.B>6000]=np.minimum(tot[matcheq.B>6000],0)  # Hoehen nie anheben: dort sitzen die metallischen Vocoder-Reste
    os.remove('_m.wav'); return fir(a,sr,matcheq.B,tot),tot
def loud(inp,out):
    CL=float(os.environ.get('CLAR',2.5)); MUD=float(os.environ.get('MUD',1.5))  # v8: Praesenz 3 kHz, weniger Droehnen 300 Hz (Verstaendlichkeit unter Musik +3 %)
    eq=(f"equalizer=f=3000:t=q:w=1.1:g={CL},equalizer=f=1800:t=q:w=1.2:g={CL*0.5}," if CL else "")+(f"equalizer=f=300:t=q:w=1.2:g={-MUD}," if MUD else "")
    af="aresample=48000:resampler=soxr,highpass=f=60,"+eq+"loudnorm=I=-14:TP=-1.5:LRA=18"
    j=subprocess.run(['ffmpeg','-hide_banner','-i',inp,'-af',af+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(j[j.index('{'):j.rindex('}')+1])
    af2=af+f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.89:level=false:attack=2:release=40"
    subprocess.run(['ffmpeg','-v','error','-y','-i',inp,'-af',af2,'-ar','48000',out],check=True)
def run(inp,out,pf=0.95,lg=0.35):
    a,sr=sf.read(inp,dtype='float32')
    a=pitch(a,sr,pf); a=legato(a,sr,lg); a,curve=match(a,sr)
    a=a/np.abs(a).max()*0.7; sf.write(out+'.tmp.wav',a,sr); loud(out+'.tmp.wav',out); os.remove(out+'.tmp.wav')
    f,fs=sf.read(out,dtype='float32'); f=tailfix.cleanpauses(tailfix.fix(f,fs,lvl=-45,drop=18,mingap=0.07),fs,thr=-52); sf.write(out,f,fs)
    return curve
if __name__=='__main__':
    c=run(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 0.95,float(sys.argv[4]) if len(sys.argv)>4 else 0.35)
    print(' '.join(f'{b:.0f}:{x:+.1f}' for b,x in zip(matcheq.B[::3],c[::3])))
