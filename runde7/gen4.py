import sys, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
seg=[(0.60,3.10,"Have you ever heard a phone ring in a house where nobody lives?"),
(3.150,6.669,"Every evening at seven, the old Miller house rang. Once. Then silence."),
(6.870,10.606,"So last Friday, I climbed the fence, walked up the porch, and pushed the door open."),
(10.986,13.020,"The phone was on the floor, and it was still warm."),
(13.485,16.946,"I picked it up, and a voice whispered my name. Then it said: Don't turn around.")]
TOTAL=18.853; SR=48000
def trim(a,sr,th=0.006):
    idx=np.where(np.abs(a)>th)[0]; return a[max(idx[0]-int(.08*sr),0):idx[-1]+int(.04*sr)]
for spec in sys.argv[1:]:
    name,mix=spec.split('=')
    style=sum(float(w)*k.get_voice_style(v) for v,w in (p.split(':') for p in mix.split(',')))
    full=np.zeros(int(TOTAL*SR),dtype=np.float32); log=[]
    for s0,s1,t in seg:
        target=s1-s0
        ph=k.tokenizer.phonemize(t,'en-us').replace('hæv juː','hˈæv jˌuː'); a,sr=k.create(ph,voice=style,speed=1.0,lang='en-us',is_phonemes=True); a=trim(a,sr)
        sp=min(max(len(a)/sr/target,0.7),1.5)
        a,sr=k.create(ph,voice=style,speed=sp,lang='en-us',is_phonemes=True); a=trim(a,sr)
        sf.write('tmp.wav',a,sr); ratio=len(a)/sr/target
        subprocess.run(['ffmpeg','-v','error','-y','-i','tmp.wav','-af',f'atempo={ratio:.5f},aresample={SR}','-ac','1','tmp2.wav'],check=True)
        b,_=sf.read('tmp2.wav',dtype='float32'); st=int(s0*SR); b=b[:len(full)-st]; full[st:st+len(b)]=b; log.append(f'{sp:.2f}/{ratio:.2f}')
    sf.write(f'out/{name}.wav',full,SR); print(name,log)
