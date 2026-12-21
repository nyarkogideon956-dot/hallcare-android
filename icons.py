import os
from PIL import Image,ImageDraw
R='android/app/src/main/res'
def draw(n,fg):
    im=Image.new('RGBA',(n,n),(0,0,0,0) if fg else (26,86,184,255));d=ImageDraw.Draw(im)
    s=(n*0.6 if fg else n)/10;o=n*0.2 if fg else 0
    for b in ([3,2.5,4.2,7.5],[5.8,2.5,7,7.5],[3,4.4,7,5.6]):d.rectangle([o+b[0]*s,o+b[1]*s,o+b[2]*s,o+b[3]*s],fill='white')
    return im
for dn,l,f in [('mdpi',48,108),('hdpi',72,162),('xhdpi',96,216),('xxhdpi',144,324),('xxxhdpi',192,432)]:
    p=f'{R}/mipmap-{dn}'
    if os.path.isdir(p):
        draw(l,False).save(f'{p}/ic_launcher.png');draw(l,False).save(f'{p}/ic_launcher_round.png');draw(f,True).save(f'{p}/ic_launcher_foreground.png')
open(f'{R}/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?><resources><color name="ic_launcher_background">#1A56B8</color></resources>')
