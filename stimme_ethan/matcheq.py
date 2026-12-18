# Matching-EQ: Langzeitspektrum der Ausgabe an Ethans Originalstimme angleichen
# Aufruf: python3 matcheq.py build ref.wav out_kurve.npy gen1.wav gen2.wav ...   |   apply kurve.npy in.wav out.wav
import sys, numpy as np, soundfile as sf
SR=24000; N=2048
B=np.geomspace(80,11000,40)
def lts(files):
    acc=np.zeros(N//2+1); n=0
    for p in files:
        a,sr=sf.read(p,dtype='float32'); a=a.mean(1) if a.ndim>1 else a
        if sr!=SR:
            import subprocess,io
            a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
        w=np.hanning(N); fr=[a[i:i+N]*w for i in range(0,len(a)-N,N//2)]
        F=np.array(fr); e=10*np.log10((F**2).mean(1)+1e-12); keep=e>e.max()-35
        S=np.abs(np.fft.rfft(F[keep],axis=1))**2; acc+=S.sum(0); n+=keep.sum()
    return 10*np.log10(acc/n+1e-12)
def bands(S):
    f=np.fft.rfftfreq(N,1/SR); return np.array([S[(f>=b/1.12)&(f<b*1.12)].mean() for b in B])
if __name__=='__main__' and sys.argv[1]=='build':
    r=bands(lts([sys.argv[2]])); g=bands(lts(sys.argv[4:])); d=r-g
    d-=np.interp(1000,B,d); d=np.convolve(np.pad(d,2,mode='edge'),np.ones(5)/5,'valid'); d=np.clip(d,-6,6)
    np.save(sys.argv[3],np.stack([B,d]))
    for b,x in zip(B[::3],d[::3]): print(f'{b:7.0f} Hz {x:+.1f} dB')
elif __name__=='__main__':
    B_,d=np.load(sys.argv[2]); a,sr=sf.read(sys.argv[3],dtype='float32')
    L=1025; f=np.fft.rfftfreq(4096,1/sr); g=10**(np.interp(np.log(np.maximum(f,1)),np.log(B_),d)/20)
    h=np.fft.fftshift(np.fft.irfft(g,4096))[2048-L//2:2048+L//2+1]*np.hanning(L)
    M=len(a)+L; y=np.fft.irfft(np.fft.rfft(a,M)*np.fft.rfft(h,M),M)[L//2:L//2+len(a)]
    sf.write(sys.argv[4],y.astype(np.float32),sr)
