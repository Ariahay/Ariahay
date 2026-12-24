"""Record narration takes:  python voice.py <kokoro dir> <out dir> <voice> <speed>"""
import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
d,out,voice,speed=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
k=Kokoro(d+'/kokoro-v1.0.onnx',d+'/voices-v1.0.bin')
L={'1':"Mom's coming home.",
'2':"Let's get the house ready.",
'3a':"A hospital bed.",'3b':"A lift chair.",'3c':"A walker.",'3d':"A wheelchair.",'3e':"And everyday supplies.",
'4a':"We'll check her coverage,",'4b':"help with the doctor's paperwork,",'4c':"and deliver to your home.",
'4':"We'll check her coverage, help with the doctor's paperwork, and deliver to your home.",
'5':"So home is ready, when she is.",
'6a':"All Time Healthcare, in Las Vegas.",'6b':"Call seven oh two, seven three three, three oh three oh."}
def trim(a,sr):
    e=np.convolve(np.abs(a),np.ones(240)/240,'same'); i=np.where(e>.004)[0]; return a[max(0,i[0]-int(.02*sr)):i[-1]+int(.05*sr)]
for n,t in L.items():
    a,sr=k.create(t,voice=voice,speed=speed,lang='en-us'); a=trim(a,sr); sf.write(f'{out}/{voice}_{n}.wav',a,sr); print(voice,n,round(len(a)/sr,2),flush=True)
