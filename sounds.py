import wave,struct,math,os
R=22050
d='android/app/src/main/res/raw'
os.makedirs(d,exist_ok=True)
def save(name,smp):
    pk=max(1e-9,max(abs(x) for x in smp))
    with wave.open(os.path.join(d,name+'.wav'),'w') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(R)
        w.writeframes(b''.join(struct.pack('<h',int(32000*x/pk)) for x in smp))
def blank(sec): return [0.0]*int(R*sec)
def add(buf,t,f,dur,dec,harm=((1,1.0),),amp=1.0):
    i0=int(t*R)
    for i in range(int(dur*R)):
        k=i0+i
        if k>=len(buf):break
        tt=i/R
        env=math.exp(-dec*tt)*min(1,tt*200)
        buf[k]+=amp*env*sum(a*math.sin(2*math.pi*f*h*tt) for h,a in harm)
def beep(buf,t,f,dur,amp=1.0):
    i0=int(t*R)
    for i in range(int(dur*R)):
        k=i0+i
        if k>=len(buf):break
        tt=i/R;env=min(1,tt*300,(dur-tt)*300)
        buf[k]+=amp*env*(math.sin(2*math.pi*f*tt)+0.3*math.sin(2*math.pi*f*2*tt))
# 1 short bell 5s
b=blank(5)
for t in (0,1.6,3.2):add(b,t,660,1.8,2.2,((1,1),(2.01,.5),(3.02,.3),(4.2,.15)))
save('hall_bell5',b)
# 2 soft chime 10s
b=blank(10)
notes=[523.25,659.25,783.99,1046.5]
for c in range(4):
    for j,f in enumerate(notes):add(b,c*2.5+j*0.5,f,1.2,3.0,((1,1),(2,.25)))
save('hall_chime10',b)
# 3 alarm tone 20s: beep beep beep pause
b=blank(20);t=0
while t<19:
    for j in range(3):beep(b,t+j*0.35,880,0.2)
    t+=1.7
save('hall_alarm20',b)
# 4 loud alarm 30s: two-tone siren
b=blank(30);t=0;k=0
while t<29.6:
    beep(b,t,1000 if k%2==0 else 700,0.38);t+=0.4;k+=1
save('hall_loud30',b)
save('hall_silent',[0.0]*int(R*0.3))
print('sounds ok')
