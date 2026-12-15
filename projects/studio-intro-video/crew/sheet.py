import sys
from PIL import Image
fmt=sys.argv[1]; ts=sys.argv[2:]
V=fmt!='landscape'; w,h=(270,480) if V else (480,270); per=8 if V else 4
for g in range((len(ts)+per-1)//per):
  sub=ts[g*per:g*per+per]
  ims=[Image.open(f'/tmp/st_{fmt}_{float(t):g}.png').resize((w,h)) for t in sub]
  c=Image.new('RGB',(w*per,h),'white'); [c.paste(im,(k*w,0)) for k,im in enumerate(ims)]; c.save(f'/tmp/sheet_{fmt}{g}.png')
