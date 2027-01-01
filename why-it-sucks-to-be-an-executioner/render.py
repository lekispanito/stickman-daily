"""Build the 1080p video from scenes/, the voice-over and the music.

    python3 render.py ASSETS OUT.mp4

ASSETS holds v1.mp3 + c1.srt (scenes 1-10), v2.mp3 + c2.srt (scenes 11-20) and m.mp3, all from
kloudboard. Needs ffmpeg, numpy and opencv. Writes captions.srt next to this file.
"""
import os, re, subprocess, sys
import cv2, numpy as np
from build import scenes
HERE = os.path.dirname(os.path.abspath(__file__))
A, OUT = sys.argv[1], sys.argv[2]
SR, FPS, W, H = 48000, 30, 1920, 1080
TEMPO = 0.95                       # slows the voice to about 150 words a minute
HEAD, GAP, BEAT, TAIL = 0.4, 0.45, 1.0, 3.0
# camera: (centre x, centre y, zoom) per shot, as fractions of the picture
WIDE = (.5, .5, 1.03)
SHOTS = [
 [WIDE, (.5,.33,1.7), (.2,.62,1.6)], [WIDE, (.5,.35,1.7), (.82,.55,1.6)],
 [WIDE, (.8,.6,1.7), (.5,.28,1.7)], [WIDE, (.5,.5,1.7), (.8,.62,1.6), (.58,.55,2.0)],
 [WIDE, (.5,.42,1.6), (.8,.75,1.7), (.85,.42,1.8)], [WIDE, (.68,.4,1.8), (.48,.35,1.6)],
 [WIDE, (.47,.4,1.7), (.38,.45,1.9)], [WIDE, (.5,.42,1.6), (.72,.38,1.6), (.2,.6,1.6)],
 [WIDE, (.55,.5,1.6), (.69,.38,1.8), (.8,.55,1.6)], [WIDE, (.22,.45,1.6), (.54,.46,2.1), (.5,.5,1.25)],
 [WIDE, (.55,.42,1.7), (.17,.42,1.8)], [WIDE, (.58,.45,1.7)],
 [WIDE, (.2,.6,1.6), (.5,.38,1.7)], [WIDE, (.53,.4,1.7), (.42,.62,1.8), (.76,.33,1.8), (.5,.5,1.3)],
 [WIDE, (.5,.42,1.7), (.2,.48,1.6)], [WIDE, (.8,.45,1.7), (.4,.55,1.6)],
 [(.66,.4,1.45), (.78,.45,1.8), (.5,.38,1.9)], [WIDE, (.6,.68,1.6), (.5,.4,1.7)],
 [WIDE, (.64,.5,1.6), (.25,.38,1.8)], [WIDE, (.52,.62,1.7), (.5,.45,1.4)],
]
# labels: (words in the narration that trigger it, text on screen)
LABELS = [("In fifteen seventy-three", "Steinach, 1573"), ("In fifteen seventy-eight", "Nuremberg, 1578"),
 ("Most sources say", "361 or 394 executions?"), ("Frantz thought he'd treated", "15,000 patients"),
 ("Nuremberg paid Frantz", "3½ gulden a week"), ("Then, in sixteen twenty-four", "1624"),
 ("Frantz died in", "1634")]
run = lambda c: subprocess.run(c, check=True)

def pcm(f, af="anull"):
    r = subprocess.run(["ffmpeg","-v","error","-i",f,"-af",af,"-f","f32le","-ac","1","-ar",str(SR),"-"], check=True, capture_output=True)
    return np.frombuffer(r.stdout, np.float32)

def words_of(srt):
    """Word timings, spread over each caption cue by length."""
    out = []
    for b in re.split(r"\n\s*\n", open(srt, encoding="utf-8-sig").read().strip()):
        l = b.splitlines(); t = [int(a)*3600+int(b_)*60+int(c)+int(d)/1000 for a,b_,c,d in re.findall(r"(\d+):(\d+):(\d+)[,.](\d+)", l[1])]
        ws = " ".join(l[2:]).split(); n = sum(len(w)+1 for w in ws); p = 0
        for w in ws:
            a = t[0]+(t[1]-t[0])*p/n; p += len(w)+1
            out.append((w, a/TEMPO, (t[0]+(t[1]-t[0])*p/n)/TEMPO))
    return out

sc = scenes(); voice, timed, starts, now = [], [], [], HEAD
voice.append(np.zeros(int(HEAD*SR), np.float32))
for part, rng in ((1, range(0,10)), (2, range(10,20))):
    au, ws, i, cut = pcm(f"{A}/v{part}.mp3", f"atempo={TEMPO}"), words_of(f"{A}/c{part}.srt"), 0, 0.0
    for k in rng:
        n = len(" ".join(sc[k]["paras"]).split()); mine = ws[i:i+n]; i += n
        assert [w[0] for w in mine] == " ".join(sc[k]["paras"]).split(), (k, mine[:3], mine[-3:])
        end = (mine[-1][2]+ws[i][1])/2 if i < len(ws) else len(au)/SR
        seg = au[int(cut*SR):int(end*SR)]
        starts.append(now if k else 0.0)
        timed.append([(w, a-cut+now, b-cut+now) for w, a, b in mine])
        pause = (BEAT if sc[k]["beat"] else GAP) if k < 19 else TAIL
        voice += [seg, np.zeros(int(pause*SR), np.float32)]
        now += len(seg)/SR + int(pause*SR)/SR; cut = end
    assert i == len(ws)
voice = np.concatenate(voice); total = len(voice)/SR; starts.append(total)

# music: crossfaded loop
m = pcm(f"{A}/m.mp3"); m = m[int(.3*SR):-int(1.0*SR)]; x = int(2*SR); r = np.sqrt(np.linspace(0,1,x,dtype=np.float32))
bed = m.copy()
while len(bed) < len(voice):
    bed = np.concatenate([bed[:-x], bed[-x:]*r[::-1]+m[:x]*r, m[x:]])
bed = bed[:len(voice)].copy(); f = int(3*SR); bed[-f:] *= np.linspace(1,0,f); bed[:SR] *= np.linspace(0,1,SR)
for n, d in (("voice",voice),("bed",bed)): d.astype(np.float32).tofile(f"{A}/{n}.f32")

# captions: sentence by sentence, at most 76 characters on two lines
caps = []
for t in timed:
    sent = []
    for w in t:
        sent.append(w)
        if re.search(r"[.?!]$", w[0]):
            n = len(" ".join(x[0] for x in sent)); parts = -(-n//74); pos = np.cumsum([len(x[0])+1 for x in sent])
            # even split, nudged towards a comma, so no word is left on its own
            cut = [0]+[min(range(1, len(sent)), key=lambda j: abs(pos[j-1]-n*i/parts)-(14 if sent[j-1][0].endswith(",") else 0)) for i in range(1, parts)]+[len(sent)]
            for g, h in zip(cut, cut[1:]): caps.append((sent[g][1], sent[h-1][2], " ".join(x[0] for x in sent[g:h])))
            sent = []
    assert not sent
caps = [(a, min(b+.25, caps[i+1][0] if i+1 < len(caps) else 1e9), s) for i,(a,b,s) in enumerate(caps)]
def two(s, nl):
    if len(s) <= 40: return s
    k = min((i for i,c in enumerate(s) if c==" "), key=lambda i: abs(i-len(s)/2)); return s[:k]+nl+s[k+1:]
def ts(t, sep): h=int(t//3600); return f"{h:02d}:{int(t//60)%60:02d}:{t%60:06.3f}".replace(".",sep)
with open(f"{HERE}/captions.srt","w") as o:
    for i,(a,b,s) in enumerate(caps,1): o.write(f"{i}\n{ts(a,',')} --> {ts(b,',')}\n{two(s,chr(10))}\n\n")
at = lambda t: ts(t,".")[1:-1]
st = "Inter,{},{},&H00FFFFFF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,{},1.5,{},80,80,{},1"
ass = ["[Script Info]","ScriptType: v4.00+",f"PlayResX: {W}",f"PlayResY: {H}","WrapStyle: 2","","[V4+ Styles]",
 "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
 "Style: C,"+st.format(54,"&H00FFFFFF",4.5,2,56),
 "Style: L,"+st.format(64,"&H0060D8FF",5,7,60),
 "","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a,b,s in caps: ass.append(f"Dialogue: 0,{at(a)},{at(b)},C,,0,0,0,,{two(s,chr(92)+'N')}")
for key, lab in LABELS:
    hit = [t[j][1] for t in timed for j in range(len(t)) if " ".join(w[0] for w in t[j:j+len(key.split())]).strip(",.") == key]
    assert len(hit) == 1, (key, hit); ass.append(f"Dialogue: 1,{at(hit[0])},{at(hit[0]+4.5)},L,,0,0,0,,{{\\fad(250,250)}}{lab}")
open(f"{A}/c.ass","w").write("\n".join(ass)+"\n")
print("length %d:%04.1f"%(total//60,total%60), "captions", len(caps), flush=True)
if OUT == "dry": sys.exit()

# picture: every shot is a slow push in or pull out, cut on a sentence
cmd = ["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-f","f32le","-ar",str(SR),"-ac","1","-i",f"{A}/voice.f32","-f","f32le","-ar",str(SR),"-ac","1","-i",f"{A}/bed.f32",
 "-filter_complex",f"[0:v]ass={A}/c.ass,format=yuv420p[v];[1:a]loudnorm=I=-15:TP=-2:LRA=11,aresample={SR}[n];[2:a]highpass=f=80,volume=-14dB[b];[n][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0,aformat=channel_layouts=stereo[a]",
 "-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","19","-c:a","aac","-b:a","192k","-ar",str(SR),"-movflags","+faststart","-t",f"{total:.3f}",OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE); fr = 0; prev = None; XF = 10
for k in range(20):
    im = cv2.imread(f"{HERE}/scenes/{k+1:02d}.jpg"); im = cv2.resize(im, (W*2,H*2), interpolation=cv2.INTER_CUBIC)
    s0, s1, shots = starts[k], starts[k+1], SHOTS[k]
    ends = [w[1] for j,w in enumerate(timed[k]) if j and re.search(r"[.?!]$", timed[k][j-1][0])]
    cuts = [s0]
    for j in range(1,len(shots)):
        want = s0+(s1-s0)*j/len(shots); c = [e for e in ends if e > cuts[-1]+3]; cuts.append(min(c, key=lambda e: abs(e-want)) if c else want)
    cuts.append(s1); first = True
    for j,(cx,cy,z) in enumerate(shots):
        f0, f1 = round(cuts[j]*FPS), round(cuts[j+1]*FPS)
        for q in range(f0,f1):
            u = (q-f0)/max(1,f1-f0-1); u = u if (j+k)%2 == 0 else 1-u
            zz = z*(1+.07*u); hw, hh = .5/zz, .5/zz
            x = min(max(cx,hw),1-hw); y = min(max(cy,hh),1-hh); g = 1/(zz*.5)
            M = np.float32([[1/g,0,W/2-x*W*2/g],[0,1/g,H/2-y*H*2/g]])
            fm = cv2.warpAffine(im, M, (W,H), flags=cv2.INTER_AREA if zz<1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            if prev is not None and j == 0 and q-f0 < XF: fm = cv2.addWeighted(prev,1-(q-f0+1)/XF,fm,(q-f0+1)/XF,0)
            p.stdin.write(fm.tobytes()); fr += 1; last = fm
    prev = last; print("scene", k+1, flush=True)
p.stdin.close(); sys.exit(p.wait())
