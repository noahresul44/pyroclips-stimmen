import sys,os,json
src=open('stimme_ethan/ethan_tts.py').read().split("LOG=OUT")[0]
sys.argv=['x','ex2/herz_texte.py',os.environ.get('WOUT','ex2/wfix'),'1','1']; os.environ.setdefault('GS','1.3')
g=dict(__file__=os.path.abspath('stimme_ethan/ethan_tts.py')); exec(compile(src,'ethan_tts','exec'),g)
import soundfile as sf, numpy as np
V=json.load(open(os.environ.get('WVAR','ex2/wfix_var.json')))
res={}
for item in V:
    name,text,rep=item[:3]; os.environ['SPEED_SHORT']=str(item[3]) if len(item)>3 else '0.9'
    for k in range(2):
        orig=g['ph']
        g['ph']=(lambda t,o=orig,r=rep: (lambda x:[x:=x.replace(a,b) for a,b in r] and x)(o(t))) if rep else orig
        a=g['gen'](text); g['ph']=orig
        if a is None: print(name,k,'kein Schnitt',flush=True); continue
        p=os.environ.get('WOUT','ex2/wfix')+f'/{name}_{k}.wav'; sf.write(p,a,24000)
        ok,t,miss,m=g['check'](a,24000,text); sm=g['sim'](a,24000)
        print(name,k,'OK' if ok else '--',f'sim{sm:.3f}',miss,t,flush=True)
