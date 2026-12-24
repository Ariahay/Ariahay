"""Write down what a speech recognizer hears:  python hear.py <model dir> files..."""
import sys,sherpa_onnx,soundfile as sf
m=sys.argv[1]; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=m+'/small.en-encoder.int8.onnx',decoder=m+'/small.en-decoder.int8.onnx',tokens=m+'/small.en-tokens.txt',num_threads=2,language='en')
for f in sys.argv[2:]:
    a,sr=sf.read(f,dtype='float32'); a=a if a.ndim==1 else a.mean(1); s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s); print(f.split('/')[-1],'|',s.result.text.strip(),flush=True)
