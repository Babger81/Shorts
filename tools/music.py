import numpy as np, wave, os
SR=44100; DUR=31.5
t=np.arange(int(SR*DUR))/SR
out=np.zeros_like(t)
def note(f,start,length,amp):
    i0=int(start*SR); n=int(length*SR)
    if i0>=len(out): return
    n=min(n,len(out)-i0)
    tt=np.arange(n)/SR
    env=np.exp(-tt*2.6)*(1-np.exp(-tt*200))
    w=np.sin(2*np.pi*f*tt)+0.35*np.sin(4*np.pi*f*tt)+0.12*np.sin(6*np.pi*f*tt)
    out[i0:i0+n]+=amp*env*w
m=lambda k:440*2**((k-69)/12)
bpm=84; b=60/bpm; bar=4*b
prog=[[60,64,67,72],[55,59,62,67],[57,60,64,69],[53,57,60,65]]
mel=[76,74,72,74,76,79,76,74, 74,72,71,72,74,76,74,72, 72,71,69,71,72,76,74,72, 69,71,72,74,72,69,67,65]
nb=int(DUR/bar)+1
for i in range(nb):
    ch=prog[i%4]; s0=i*bar
    note(m(ch[0]-12),s0,bar*1.2,0.22)
    for j in range(8):
        note(m(ch[[0,1,2,3,2,1,2,1][j]]),s0+j*b/2,1.5,0.09)
    if i>=1:
        for j in range(8):
            if j%2==0 or i>=3:
                note(m(mel[(i%4)*8+j]),s0+j*b/2,1.2,0.07 if j%2 else 0.1)
# reverb
ir_t=np.arange(int(SR*1.8))/SR
rng=np.random.default_rng(1)
ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*3)*0.03; ir[0]=1
N=1<<int(np.ceil(np.log2(len(out)+len(ir))))
wet=np.fft.irfft(np.fft.rfft(out,N)*np.fft.rfft(ir,N),N)[:len(out)]
y=wet
fade=np.ones_like(y); fl=int(SR*2.5); fade[-fl:]=np.linspace(1,0,fl); fade[:int(SR*0.3)]=np.linspace(0,1,int(SR*0.3))
y=y*fade; y=y/np.max(np.abs(y))*0.6
st=np.stack([y,np.roll(y,300)],1)
with wave.open(os.environ.get('OUT','out')+'/music.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st*32767).astype(np.int16).tobytes())
print('ok')
