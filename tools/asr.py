import sherpa_onnx, soundfile as sf
W='/home/claude/tts/models/sherpa-onnx-whisper-small/small-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='nl',num_threads=2)
def hear(path):
    a,sr=sf.read(path,dtype='float32'); s=R.create_stream(); s.accept_waveform(sr,a); R.decode_stream(s); return s.result.text.strip()
