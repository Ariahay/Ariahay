"""Record the Spanish line in a few voices:  python spanish.py <kokoro dir> <out dir>"""
import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
d,out=sys.argv[1:3]; k=Kokoro(d+'/kokoro-v1.0.onnx',d+'/voices-v1.0.bin'); print([v for v in k.get_voices() if v[0] in 'e'])
for v in ('ef_dora','af_heart','af_bella'):
    a,sr=k.create('Se habla español.',voice=v,speed=.95,lang='es'); e=np.convolve(np.abs(a),np.ones(240)/240,'same'); i=np.where(e>.004)[0]; a=a[max(0,i[0]-480):i[-1]+1200]; sf.write(f'{out}/{v}_es.wav',a,sr); print(v,round(len(a)/sr,2))
