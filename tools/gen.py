import json,re,sys,subprocess,difflib,os,base64,numpy as np, soundfile as sf
from synth import *
from asr import hear
s=open('/home/claude/v2/pub/index.html').read()
C=json.loads(re.search(r'<script[^>]*id="clips"[^>]*>(.*?)</script>',s,re.S).group(1))
W='nul een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien zestien zeventien achttien negentien twintig'.split()
T={8:'acht',12:'twaalf',15:'vijftien',18:'achttien',25:'vijfentwintig',30:'dertig',40:'veertig',45:'vijfenveertig',55:'vijfenvijftig',70:'zeventig'}
def word(n): return 'één' if n==1 else W[n] if n<=20 else T[n]
def spoken(k):
    t=re.sub(r'\d+',lambda m:word(int(m.group())),k)
    if t[-1] not in '.?!,': t+='.'
    return t[0].upper()+t[1:]
def norm(x):
    x=re.sub(r'\d+',lambda m:word(int(m.group())) if int(m.group()) in T or int(m.group())<=20 else m.group(),x.lower())
    return re.sub(r'[^a-z]','',x.replace('é','e'))
st=supertonic(); done=json.load(open('qa.json')) if os.path.exists('qa.json') else {}
for i,k in enumerate(C):
    if k in done: continue
    best=None
    for att in range(5):
        a=st_say(st,spoken(k),1,speed=[1.0,.95,.95,.9,1.0][att],steps=12)
        x=np.array(a.samples,dtype='float32'); loud=np.where(np.abs(x)>0.01)[0]; sr=a.sample_rate
        x=x[max(0,loud[0]-int(.04*sr)):loud[-1]+int(.12*sr)]
        x=x*(0.89/np.abs(x).max())
        sf.write('tmp.wav',np.concatenate([np.zeros(sr//5,'float32'),x,np.zeros(sr//3,'float32')]),sr)
        h=hear('tmp.wav'); score=difflib.SequenceMatcher(None,norm(k),norm(h)).ratio()
        if not best or score>best[0]: best=(score,h); sf.write('best.wav',x,sr)
        if score>.97: break
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','best.wav','-ac','1','-ar','24000','-b:a','48k',f'clips/{i}.mp3'],check=True)
    done[k]={'i':i,'score':round(best[0],3),'heard':best[1]}
    json.dump(done,open('qa.json','w'),ensure_ascii=False)
print('KLAAR',len(done))
