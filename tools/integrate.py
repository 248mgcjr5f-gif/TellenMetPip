import json,re,base64
p='/home/claude/v2/pub/index.html'; s=open(p).read()
m=re.search(r'(<script[^>]*id="clips"[^>]*>)(.*?)(</script>)',s,re.S)
C=json.loads(m.group(2)); N={k:base64.b64encode(open(f'/home/claude/tts/clips/{i}.mp3','rb').read()).decode() for i,k in enumerate(C)}
s=s[:m.start(2)]+json.dumps(N,ensure_ascii=False,separators=(',',':'))+s[m.end(2):]
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("own=!opts.voiceName&&!!getAC()","own=!!getAC()")
rep("<h2>Stem van Pip</h2><div class=\"opts\" id=\"o5\"></div>","")
rep("const vs=nlVoices().slice(0,6),names=['',...vs.map(v=>v.name)];\n r('#o5',names,'voiceName',n=>n?shortName(n):'Pip (ingebouwd)',demo);","")
open('/home/claude/tts/index.html','w').write(s); print(len(s)/1e6,'MB')
