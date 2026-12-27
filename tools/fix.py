exec(open('gen.py').read().split("st=supertonic()")[0])
st=supertonic(); done=json.load(open('qa.json'))
keys=list(C)
lead=None
def wav(p):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-ac','1','-ar','24000','lead.wav'],check=True); return sf.read('lead.wav',dtype='float32')[0]
lead=wav(f"clips/{done['Waar zijn er meer,']['i']}.mp3")
def trim(a):
    x=np.array(a.samples,dtype='float32'); sr=a.sample_rate; L=np.where(np.abs(x)>0.01)[0]
    x=x[max(0,L[0]-int(.04*sr)):L[-1]+int(.12*sr)]; return x*(0.89/np.abs(x).max()),sr
def judge(k):
    h=hear('tmp.wav'); want=k
    if ' of ' in k and k[0].islower(): want='Waar zijn er meer, '+k
    return difflib.SequenceMatcher(None,norm(want),norm(h)).ratio(),h
def make_eval(k,x,sr):
    sf.write('best_c.wav',x,sr); y=wav('best_c.wav')
    parts=[np.zeros(4800,'float32')]
    if ' of ' in k and k[0].islower(): parts+=[lead,np.zeros(4000,'float32')]
    parts+=[y,np.zeros(8000,'float32')]
    sf.write('tmp.wav',np.concatenate(parts),24000); return judge(k)
todo=[k for k,v in done.items() if v['score']<=.97]
for n,k in enumerate(todo):
    base=spoken(k); low=k[0].islower()
    var=[base,base.replace(' of ',', of '),base.replace(' of ',' ... of '),base[:-1]+'.',base,base.replace(' of ',', of ')]
    old=wav(f"clips/{done[k]['i']}.mp3"); sc,h=make_eval(k,old,24000); best=(sc,h,None)
    for att,t in enumerate(var):
        if best[0]>.97: break
        x,sr=trim(st_say(st,t,1,speed=[.95,.9,.9,.9,.85,1.0][att],steps=20))
        sc,h=make_eval(k,x,sr)
        if sc>best[0]: best=(sc,h,(x,sr))
    if best[2]:
        sf.write('best.wav',*best[2]); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','best.wav','-ac','1','-ar','24000','-b:a','48k',f"clips/{done[k]['i']}.mp3"],check=True)
    done[k].update(score=round(best[0],3),heard=best[1]); json.dump(done,open('qa.json','w'),ensure_ascii=False)
    if n%20==0: print(n,len(todo),flush=True)
print('KLAAR')
