"""Iqamly video layout: vertical 1080x1920 and wide 1920x1080 frames around a phone screen."""
import numpy as np, os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__))
INTER="/usr/share/fonts/opentype/inter/Inter-"
if not os.path.exists(INTER+"Bold.otf"): INTER=os.path.join(HERE,"..","fonts","Inter-")
BN=os.path.join(HERE,"..","fonts","NotoSansBengali-")
def fi(w,s):
    p=INTER+w+".otf"
    return ImageFont.truetype(p if os.path.exists(p) else INTER+w+".ttf",s)
def fb(w,s): return ImageFont.truetype(BN+w+".ttf",s)
TEAL=(15,118,110); DARK=(10,61,58); AMBER=(245,158,11); HIDE=(52,56,60)
def grad(W,H):
    y=np.linspace(0,1,H)[:,None,None]; a=np.array(TEAL)[None,None,:]; b=np.array(DARK)[None,None,:]
    return Image.fromarray((a*(1-y)+b*y).repeat(W,1).astype(np.uint8))

import re as _re
def _runs(t):
    out=[]
    for ch in t:
        b='\u0980'<=ch<='\u09ff' or ch in '\u200c\u200d'
        neutral=ch in ' ,.()-—+=/:;!?।0123456789৳'
        kind=out[-1][0] if (neutral and out) else b
        if out and out[-1][0]==kind: out[-1][1]+=ch
        else: out.append([kind,ch])
    return out
def _latin(f): return fi("SemiBold" if "Regular" not in f.path else "Medium", int(f.size*0.9))
def mlen(t,f):
    if "Bengali" not in f.path: return f.getlength(t)
    return sum((f if b else _latin(f)).getlength(s) for b,s in _runs(t))
def mtext(d,xy,t,f,fill,anchor="la"):
    if "Bengali" not in f.path: d.text(xy,t,font=f,fill=fill,anchor=anchor); return
    x,y=xy; w=mlen(t,f)
    if anchor[0]=="m": x-=w/2
    for b,s in _runs(t):
        ff=f if b else _latin(f)
        d.text((x,y+(f.size*0.78 if anchor[1]!="m" else 0)),s,font=ff,fill=fill,anchor="ls" if anchor[1]!="m" else "lm")
        x+=ff.getlength(s)

def wrap(text,font,maxw):
    words=text.split(" "); lines=[""]
    for w in words:
        t=(lines[-1]+" "+w).strip()
        if mlen(t,font)<=maxw: lines[-1]=t
        else: lines.append(w)
    return lines

def brand(d,x,y,s=1.0):
    d.rounded_rectangle((x,y,x+int(64*s),y+int(64*s)),int(16*s),fill=(255,255,255))
    d.text((x+int(32*s),y+int(33*s)),"i",font=fi("Bold",int(44*s)),fill=TEAL,anchor="mm")
    d.text((x+int(80*s),y+int(32*s)),"Iqamly",font=fi("Bold",int(40*s)),fill=(255,255,255),anchor="lm")
def progress(d,x0,x1,y,frac):
    d.rounded_rectangle((x0,y,x1,y+10),5,fill=(40,90,86))
    d.rounded_rectangle((x0,y,x0+max(10,int((x1-x0)*frac)),y+10),5,fill=AMBER)
def text_any(d,xy,t,size,fill,weight="SemiBold",anchor="la"):
    """Bangla-aware text: uses the Bengali font with Latin fallback."""
    mtext(d,xy,t,fb(weight,size),fill,anchor)

class Layout:
    def __init__(self,fw,fh,title_bn,title_en="",nsteps=1):
        self.fw,self.fh=fw,fh; self.tb,self.te=title_bn,title_en; self.n=max(1,nsteps)
        self.BGV=grad(1080,1920); self.BGW=grad(1920,1080)
        self.sv=min(1000/fw,1640/fh); self.vy=180; self.sw=964/fh
        self._bg={}; self._mask={}
    def _phone(self,bg,base,fr,x,y,sc):
        W,H=int(self.fw*sc),int(self.fh*sc); b=int(16*sc)+4; key=(bg.size,x,y,sc)
        if key not in self._bg:
            im=base.copy()
            sh=Image.new("RGBA",bg.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x-b+10,y-b+24,x+W+b+10,y+H+b+24),int(60*sc)+b,fill=(0,0,0,90))
            sh=sh.filter(ImageFilter.GaussianBlur(18)); im.paste(sh,(0,0),sh)
            ImageDraw.Draw(im).rounded_rectangle((x-b,y-b,x+W+b,y+H+b),int(56*sc)+b,fill=(20,22,24))
            m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),int(46*sc),fill=255)
            self._bg[key]=(im.crop((x-b,y-b,x+W+b,y+H+b)),m)
        crop,m=self._bg[key]; bg.paste(crop,(x-b,y-b)); bg.paste(fr.resize((W,H),Image.BILINEAR),(x,y),m)
    def vert(self,fr,cap,frac,si):
        """Reels/Shorts: no caption — a big phone, brand strip and step number only."""
        im=self.BGV.copy(); d=ImageDraw.Draw(im)
        brand(d,48,48); d.text((1032,80),"iqamly.com",font=fi("SemiBold",34),fill=(204,251,241),anchor="rm")
        sc=self.sv; W=int(self.fw*sc); self._phone(im,self.BGV,fr,(1080-W)//2,self.vy,sc)
        d.rounded_rectangle((440,1846,640,1890),22,fill=(255,255,255)); text_any(d,(540,1868),f"ধাপ {si+1}/{self.n}",24,TEAL,"Bold","mm")
        progress(d,60,1020,1902,frac); return im
    def wide(self,fr,cap,frac,si):
        im=self.BGW.copy(); d=ImageDraw.Draw(im)
        sc=self.sw; W=int(self.fw*sc); self._phone(im,self.BGW,fr,max(60,480-W//2),58,sc)
        X=820
        brand(d,X,70); d.text((1840,102),"iqamly.com",font=fi("SemiBold",32),fill=(204,251,241),anchor="rm")
        yy=200
        for l in (wrap(self.tb,fb("SemiBold",38),1000)[:2] if cap else []): mtext(d,(X,yy),l,fb("SemiBold",38),(204,251,241)); yy+=52
        d.rounded_rectangle((X,340,1840,800),36,fill=(255,255,255))
        d.rounded_rectangle((X+40,380,X+250,440),30,fill=TEAL); text_any(d,(X+145,410),f"ধাপ {si+1}/{self.n}",30,(255,255,255),"Bold","mm")
        y=480
        txt=cap or self.tb
        for l in wrap(txt,fb("Bold",54),930)[:4]: mtext(d,(X+40,y),l,fb("Bold",54),(17,24,39) if cap else (75,95,91)); y+=74
        mtext(d,(X,900),"ছবিসহ পুরো গাইড: iqamly.com",fb("SemiBold",32),(204,251,241))
        progress(d,X,1840,1010,frac); return im
    def card(self,W,H,lines):
        im=grad(W,H); d=ImageDraw.Draw(im); s=1.6 if W>H else 1.8
        brand(d,W//2-int(120*s),int(H*0.22),s); y=int(H*0.42)
        for txt,font,col in lines:
            for l in wrap(txt,font,W-200): mtext(d,(W//2,y),l,font,col,"mm"); y+=int(font.size*1.35)
            y+=int(font.size*0.4)
        return im
    def intro(self,W,H):
        big=72 if W>H else 66; L=[(self.tb,fb("Bold",big),(255,255,255))]
        if self.te: L.append((self.te,fi("Bold",big-24),(204,251,241)))
        L.append(("ধাপে ধাপে · একদম ফ্রি",fb("SemiBold",40),AMBER)); return self.card(W,H,L)
    def outro(self,W,H):
        return self.card(W,H,[("ছবিসহ পুরো গাইড",fb("Bold",64),(255,255,255)),("iqamly.com",fi("Bold",96),AMBER),
            ("আরও অনেক সরকারি কাজের গাইড — একদম ফ্রি",fb("SemiBold",44),(204,251,241)),
            ("পাসওয়ার্ড, OTP বা নাফাথ কোড কাউকে দেবেন না",fb("SemiBold",36),(204,251,241))])
