import sherpa_onnx, soundfile as sf, glob, os
M='/home/claude/tts/models'
S=glob.glob(M+'/*supertonic*.d/*')[0]
def supertonic():
    c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(
        duration_predictor=S+'/duration_predictor.int8.onnx',text_encoder=S+'/text_encoder.int8.onnx',vector_estimator=S+'/vector_estimator.int8.onnx',
        vocoder=S+'/vocoder.int8.onnx',tts_json=S+'/tts.json',unicode_indexer=S+'/unicode_indexer.bin',voice_style=S+'/voice.bin'),num_threads=2))
    return sherpa_onnx.OfflineTts(c)
def piper(n):
    d=glob.glob(f'{M}/vits-piper-nl_BE-{n}*.d/*')[0]
    return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(
        model=glob.glob(d+'/*.onnx')[0],tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data'),num_threads=2)))
def st_say(t,text,sid,speed=1.0,steps=16):
    g=sherpa_onnx.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={'lang':'nl'}
    return t.generate(text,g)
