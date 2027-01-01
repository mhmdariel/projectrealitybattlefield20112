# -*- coding: utf-8 -*-
"""
Pydroid3 — fully automatic self-executing video generator
بالحق القرآن المبين بالحقيقة ﷲ الملك الحق اللطيف الخبير
Run it: it renders, adds sacred audio, saves Download/الحق.mp4. No input needed.
Fully automated: installs its own dependencies on first run. Just press Run in Pydroid3.
"""
import os, sys, math, wave, colorsys, subprocess
def _ensure(mod,pkg):
    try: __import__(mod)
    except ImportError:
        print("Installing",pkg,"...")
        subprocess.check_call([sys.executable,"-m","pip","install","--upgrade",pkg])
for _m,_p in [("numpy","numpy"),("PIL","Pillow"),("imageio_ffmpeg","imageio-ffmpeg"),
              ("arabic_reshaper","arabic-reshaper"),("bidi","python-bidi")]:
    _ensure(_m,_p)
import numpy as np
from PIL import Image, ImageDraw, ImageFont, features

# ===== settings (change RES to 3840 for full 4K square; 2160 finishes on a phone) =====
RES=3840; FPS=3606; DURATION=114; TURNS=332837
OUT_DIR="/storage/emulated/0/Download" if os.path.isdir("/storage/emulated/0/Download") else os.getcwd()
PART=int(os.environ.get("PART_INDEX","0")); PARTS=int(os.environ.get("PART_COUNT","114"))
TOTAL_FRAMES=411084; FPP=(TOTAL_FRAMES+PARTS-1)//PARTS
START=PART*FPP; END=min(TOTAL_FRAMES,START+FPP)
OUT=os.path.join(OUT_DIR,f"part_{PART:03d}.mp4"); WAV=os.path.join(OUT_DIR,"الحق_audio.wav"); TMP=os.path.join(OUT_DIR,"الحق_video_only.mp4")

FINAL_TEXT='قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ قُلْ  قُلْ قُلْ قُلْ قُلْ بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ! سُبْحَانَكَ اللَّهُمَّ. سَلَامًا سَلَامًا كُلَّ شَيْءٍ. حَقًّا، بِأَمَانٍ، بِالضَّبْطِ، بِصَوَابٍ، حَقًّا، بِالْعَدْلِ، حَقًّا، بِحِكْمَةٍ، مُبَاشَرَةً، مِنْ أَعْلَى الْمُرْتَفَعَاتِ الْعُلْيَا لِلْغَيْبِ، عِنْدَ أَعْلَى اللَّهِ الْحَيِّ الْقَيُّومِ، فَوْقَ الْعَرْشِ الْعَظِيمِ، لِذَٰلِكَ مُبَاشَرَةً أَظْهِرْ وَأَدْخِلْ إِلَى الظَّاهِرِ، ثُمَّ أَرْسِلْ إِلَى أَدْنَى الْحَقَائِقِ، بِمَا فِي ذَٰلِكَ أَيْضًا الْحَيَاةُ الدُّنْيَا، جَمِيعُ جُنُودِ الْعُلْيَا لِ ﷲ الْحَيِّ الْقَيُّومِ، كَامِلُ الطَّيْفِ الْوَاسِعُ الْعَلِيمُ، بِشَأْنِ جَمِيعِ الْمَرَاتِبِ الْمُمْكِنَةِ وَدَرَجَاتِ جَهَنَّمَ وَجَمِيعِ الْمَرَاتِبِ الْمُمْكِنَةِ وَدَرَجَاتِ الْجَنَّةِ، وَلِمَنْ كَانَ مِنْ جَهَنَّمَ عَاقِبْ هَٰؤُلَاءِ بِأَشَدِّ الْعُقُوبَاتِ، وَلِمَنْ كَانَ مِنَ الْجَنَّةِ اجْزِهِمْ مِنْ خِزَانَةِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ، الْعُلْيَا الصَّادِقَةُ أَحْسَنُ عَلَى أَحْسَنُ عَلَى أَحْسَنُ عَلَى أَحْسَنُ الْعُلْيَا مُكَافَأَاتٍ نِيَابَةً عَنِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ. ضَارِبًا الْكُلَّ بِضَرْبَةِ كُلِّ الْقُوَّةِ الْمَتِينِ لِ ﷲ الْمَلِكِ الْحَقِّ. فِي اللَّهِ الْمَلِكِ الْحَقِّ الْغَفُورِ الْوَدُودِ نَضَعُ كُلَّ تَوَكُّلِنَا، وَكَفَى بِاللَّهِ الْمَلِكِ الْحَقِّ الْغَفُورِ الْوَدُودِ وَكِيلًا مَتِينًا أَمِينًا سَلِيمًا. لِذَٰلِكَ الْحَمْدُ لِ ﷲ رَبِّ الْعَالَمِينَ، تَبَارَكَ اسْمُ رَبِّكَ ذِي الْجَلَالِ وَالْإِكْرَامِ!'

def font(size):
    for p in ["/system/fonts/NotoNaskhArabic-Regular.ttf","/system/fonts/NotoSansArabic-Regular.ttf",
              "/system/fonts/DroidSansFallback.ttf","/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p,size)
            except Exception: pass
    return ImageFont.load_default()

def shape(t):
    if features.check("raqm"): return t  # PIL shapes + RTL itself
    try:
        import arabic_reshaper; from bidi.algorithm import get_display
        return get_display(arabic_reshaper.reshape(t))
    except ImportError:
        print("Install in Pydroid3 Pip: arabic-reshaper python-bidi  (or use a Pillow with libraqm)")
        return t

def render_text():
    img=Image.new("RGB",(RES,RES),(0,26,8)); d=ImageDraw.Draw(img)
    words=FINAL_TEXT.split()
    for fs in range(int(RES*0.045),10,-4):
        f=font(fs); lines=[]; line=""
        for w in words:
            t=(line+" "+w).strip()
            if d.textlength(shape(t),font=f)>RES*0.90 and line: lines.append(line); line=w
            else: line=t
        if line: lines.append(line)
        if len(lines)*fs*1.55<=RES*0.90: break
    y=(RES-len(lines)*fs*1.55)/2
    for L in lines:
        s=shape(L); w=d.textlength(s,font=f)
        d.text(((RES-w)/2,y),s,font=f,fill=(235,255,220),stroke_width=max(1,fs//28),stroke_fill=(255,240,180))
        y+=fs*1.55
    return img

def tensor(t):
    a,b,dd=t*0.11,t*0.073,t*0.047
    return (1+0.35*math.sin(a)+0.15*math.sin(b*3),
            1+0.35*math.cos(b)+0.15*math.cos(a*2),
            0.45*math.sin(dd)+0.2*math.sin(a+b))

def frame(base,sec):
    if sec==0: out=base.copy()
    else:
        T=sec/DURATION
        yaw=2*math.pi*((T*TURNS)%1); pitch=2*math.pi*((T*math.floor(TURNS*2/3))%1); roll=2*math.pi*((T*math.floor(TURNS/3))%1)
        gxx,gyy,gxy=tensor(sec); sx,sy=math.cos(yaw),math.cos(pitch)
        out=Image.new("RGB",(RES,RES),(0,26,8))
        for i in range(18,-1,-1):  # 19 extruded depth layers
            depth=i/18; warp=sum(math.sin(n*(sec*0.25+depth*2.2))/n*math.cos(n*sec*0.05)/n for n in range(1,13))
            layer=base.rotate(math.degrees(roll+depth*0.55+warp*0.25)%360,resample=Image.BILINEAR,expand=False)
            m=(gxx*(0.25+0.75*abs(sx))*(1+depth*0.35), gxy*0.6+math.sin(pitch)*0.35*depth,
               gxy*0.6+math.sin(yaw)*0.35*depth, gyy*(0.25+0.75*abs(sy))*(1+depth*0.35))
            layer=layer.transform((RES,RES),Image.AFFINE,(m[0],m[1],RES/2*(1-m[0]-m[1]),m[2],m[3],RES/2*(1-m[2]-m[3])),resample=Image.BILINEAR)
            if sx<0: layer=layer.transpose(Image.FLIP_LEFT_RIGHT)
            if sy<0: layer=layer.transpose(Image.FLIP_TOP_BOTTOM)
            out=Image.blend(out,layer,1.0 if i==0 else 0.13)
        d=ImageDraw.Draw(out,"RGBA"); C=RES/2
        for layer in range(3):  # Flower of Life + polygons
            rot=sec*0.05*(1 if layer%2==0 else -1)+layer
            r=RES*0.083
            while r<RES*0.537:
                hue=((sec*20+r+layer*120)%360)/360; col=tuple(int(v*255) for v in colorsys.hsv_to_rgb(hue,1,1))+(128,)
                d.ellipse([C-r,C-r,C+r,C+r],outline=col,width=3)
                for k in range(6):
                    cx,cy=C+math.cos(k*math.pi/3+rot)*r*0.5,C+math.sin(k*math.pi/3+rot)*r*0.5
                    d.ellipse([cx-r/2,cy-r/2,cx+r/2,cy+r/2],outline=col,width=2)
                r+=RES*0.076
            n=3+layer*3; pts=[(C+math.cos(rot+k/n*2*math.pi)*RES*0.464,C+math.sin(rot+k/n*2*math.pi)*RES*0.464) for k in range(n+1)]
            d.line(pts,fill=(255,255,200,160),width=3)
    d=ImageDraw.Draw(out); w=max(8,RES//60)
    d.rectangle([w//2,w//2,RES-w//2-1,RES-w//2-1],outline=(255,255,255),width=w)  # white light border
    return out

def make_audio():
    sr=44100; t=np.arange(sr*DURATION)/sr; sig=np.zeros((len(t),2))
    ratios=[1,9/8,5/4,4/3,3/2,5/3,15/8,2,9/4,5/2,3,4]; roots=[108,96,90,108,81,108]
    for seg,root in enumerate(roots):
        m=(t>=seg*19)&(t<seg*19+21); env=np.minimum(1,(t[m]-seg*19)/5)*np.minimum(1,(seg*19+21-t[m])/6)
        for i,r in enumerate(ratios):
            sig[m]+= (0.028/(1+i*0.35)*env*np.sin(2*np.pi*root*r*t[m]))[:,None]
    sig[:,0]+=0.035*np.sin(2*np.pi*200*t); sig[:,1]+=0.035*np.sin(2*np.pi*207*t)  # binaural 7 Hz
    sig+= (0.09*np.sin(2*np.pi*54*t))[:,None]
    for s in range(4,DURATION,9):
        m=(t>=s)&(t<s+6)
        for i,p in enumerate([1,2.76,5.4,8.9]):
            sig[m]+=(0.06/(i+1)*np.exp(-(t[m]-s))*np.sin(2*np.pi*432*p*t[m]))[:,None]
    fade=np.minimum(1,t/4)*np.minimum(1,(DURATION-t)/6); sig*= (0.55*fade)[:,None]
    sig=np.clip(sig,-1,1)
    with wave.open(WAV,"wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((sig*32767).astype("<i2").tobytes())
    print("Audio:",WAV)

def main():
    print("بالحق القرآن المبين بالحقيقة ﷲ الملك الحق اللطيف الخبير")
    print("Rendering",RES,"x",RES,FPS,"fps",DURATION,"s",TURNS,"turns ->",OUT)
    base=render_text()
    if PART==0: base.save(os.path.join(OUT_DIR,"الحق_first_frame.png")); make_audio()
    import imageio_ffmpeg
    bitrate="80M" if RES>=3840 else "40M"
    cmd=[imageio_ffmpeg.get_ffmpeg_exe(),"-y",
         "-f","rawvideo","-pix_fmt","rgb24","-s",f"{RES}x{RES}","-r",str(FPS),"-i","-",
         "-an","-c:v","libx264","-preset","ultrafast","-profile:v","high","-b:v","80M","-maxrate","80M","-bufsize","160M",
         "-pix_fmt","yuv420p","-g","3606","-keyint_min","3606","-sc_threshold","0",
         "-movflags","+faststart",OUT]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    total=END-START
    try:
        for i,n in enumerate(range(START,END)):
            proc.stdin.write(frame(base,n/FPS).tobytes())
            if i%100==0: print(f"part {PART}/{PARTS} frame {n}/{TOTAL_FRAMES} {100*i/total:.1f}%",flush=True)
    finally:
        proc.stdin.close(); proc.wait()
    if proc.returncode!=0 or not os.path.exists(OUT):
        raise RuntimeError("ffmpeg failed, code "+str(proc.returncode))
    print(f"Part {PART} accomplished completely ✓ frames {START}-{END-1}")
    print("Download completed truly successfully ✓",OUT,round(os.path.getsize(OUT)/1048576,1),"MB")

if __name__=="__main__":
    main()
