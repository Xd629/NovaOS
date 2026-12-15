import numpy as np, wave, sys
sr=48000; out=sys.argv[1]
def bell(f,d,amp=1.0):
    t=np.arange(int(sr*d))/sr
    env=np.exp(-t*3.2)*(1-np.exp(-t*200))
    s=sum(a*np.sin(2*np.pi*f*m*t+0.3*np.sin(2*np.pi*f*0.5*t)) for m,a in [(1,1),(2,0.35),(3,0.12),(4.2,0.05)])
    return s*env*amp
def pad(f,d,amp):
    t=np.arange(int(sr*d))/sr
    env=np.minimum(t/0.4,1)*np.exp(-t*1.2)
    return sum(np.sin(2*np.pi*f*k*t+k)/k for k in (1,2,3))*env*amp
def mix(notes,dur):
    L=np.zeros(int(sr*dur)); R=np.zeros(int(sr*dur))
    for st,sig,pan in notes:
        i=int(st*sr); n=min(len(sig),len(L)-i)
        L[i:i+n]+=sig[:n]*(1-pan); R[i:i+n]+=sig[:n]*pan
    st=np.stack([L,R],1)
    # simple reverb
    rv=np.zeros_like(st)
    for dl,g in [(0.031,0.5),(0.047,0.42),(0.071,0.33),(0.113,0.25),(0.167,0.18),(0.23,0.12)]:
        k=int(dl*sr); rv[k:]+=st[:-k]*g
    st=st+rv*0.6
    st/=np.max(np.abs(st))*1.15
    fade=np.ones(len(st)); fade[-int(sr*0.3):]=np.linspace(1,0,int(sr*0.3)); st*=fade[:,None]
    return st
def save(name,st):
    w=wave.open(f"{out}/{name}.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
N=lambda m:440*2**((m-69)/12)
save("startup",mix([(0,pad(N(48),3.2,0.5),0.5),(0,pad(N(55),3.2,0.35),0.5)]+[(0.12*i,bell(N(m),2.4,0.6),0.3+0.1*i) for i,m in enumerate([72,76,79,84,88])],3.4))
save("shutdown",mix([(0,pad(N(52),2.4,0.45),0.5)]+[(0.14*i,bell(N(m),2.0,0.6),0.7-0.1*i) for i,m in enumerate([86,83,79,76])],2.6))
save("notification",mix([(0,bell(N(84),1.0,0.7),0.45),(0.09,bell(N(91),1.0,0.6),0.55)],1.1))
save("message",mix([(0,bell(N(88),0.8,0.7),0.5),(0.08,bell(N(84),0.8,0.5),0.5)],0.9))
save("error",mix([(0,bell(N(64),0.9,0.7),0.5),(0.1,bell(N(60),0.9,0.7),0.5)],1.0))
save("device-added",mix([(0,bell(N(76),0.7,0.6),0.4),(0.08,bell(N(83),0.7,0.6),0.6)],0.8))
save("device-removed",mix([(0,bell(N(83),0.7,0.6),0.6),(0.08,bell(N(76),0.7,0.6),0.4)],0.8))
