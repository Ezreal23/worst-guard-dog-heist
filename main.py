#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist - wordless cartoon, pure stdlib."""
import math, os, struct, zlib

W = H = 1024
SS = 2
w, h = W*SS, H*SS
px = bytearray(w*h*3)

def C(hexs):
    return tuple(int(hexs[i:i+2],16) for i in (0,2,4))

def setp(x,y,col):
    if 0 <= x < w and 0 <= y < h:
        i=(y*w+x)*3; px[i:i+3]=bytes(col)

def rect(x0,y0,x1,y1,col):
    x0,y0,x1,y1=[int(v*SS) for v in (x0,y0,x1,y1)]
    for y in range(max(0,y0),min(h,y1)):
        base=y*w*3
        for x in range(max(0,x0),min(w,x1)):
            i=base+x*3; px[i:i+3]=bytes(col)

def ellipse(cx,cy,rx,ry,col,rot=0):
    cx,cy,rx,ry=cx*SS,cy*SS,rx*SS,ry*SS
    R=int(max(rx,ry))+2; ca,sa=math.cos(rot),math.sin(rot)
    for y in range(int(cy-R),int(cy+R+1)):
        for x in range(int(cx-R),int(cx+R+1)):
            dx,dy=x-cx,y-cy
            u=dx*ca+dy*sa; v=-dx*sa+dy*ca
            if (u/rx)**2+(v/ry)**2<=1: setp(x,y,col)

def circle(cx,cy,r,col): ellipse(cx,cy,r,r,col)

def rrect(x0,y0,x1,y1,r,col):
    rect(x0+r,y0,x1-r,y1,col); rect(x0,y0+r,x1,y1-r,col)
    for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]:
        circle(cx,cy,r,col)

def poly(pts,col):
    pts=[(x*SS,y*SS) for x,y in pts]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    for y in range(int(min(ys)),int(max(ys)+1)):
        for x in range(int(min(xs)),int(max(xs)+1)):
            inside=False; j=len(pts)-1
            for i in range(len(pts)):
                xi,yi=pts[i]; xj,yj=pts[j]
                if ((yi>y)!=(yj>y)) and x < (xj-xi)*(y-yi)/(yj-yi)+xi:
                    inside=not inside
                j=i
            if inside: setp(x,y,col)

def line(x0,y0,x1,y1,wid,col):
    x0,y0,x1,y1,wid=x0*SS,y0*SS,x1*SS,y1*SS,wid*SS
    R=int(wid/2)+2; dx,dy=x1-x0,y1-y0; L2=dx*dx+dy*dy or 1
    for y in range(int(min(y0,y1)-R),int(max(y0,y1)+R+1)):
        for x in range(int(min(x0,x1)-R),int(max(x0,x1)+R+1)):
            t=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/L2))
            if (x-(x0+t*dx))**2+(y-(y0+t*dy))**2 <= (wid/2)**2:
                setp(x,y,col)

def arc(cx,cy,r,a0,a1,wid,col):
    steps=max(24,int(abs(a1-a0)*r/4))
    prev=None
    for i in range(steps+1):
        a=a0+(a1-a0)*i/steps
        p=(cx+r*math.cos(a),cy+r*math.sin(a))
        if prev: line(prev[0],prev[1],p[0],p[1],wid,col)
        prev=p

def heart(cx,cy,s,col):
    circle(cx-s*0.42,cy-s*0.25,s*0.48,col); circle(cx+s*0.42,cy-s*0.25,s*0.48,col)
    poly([(cx-s*0.85,cy-s*0.05),(cx+s*0.85,cy-s*0.05),(cx,cy+s*0.95)],col)

def star(cx,cy,s,col):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; r=s if i%2==0 else s*0.45
        pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    poly(pts,col)

# palette
WALL=C("f7e8c9"); WALL2=C("f2dcae"); FLOOR=C("c98d5e"); FLOOR2=C("b97a4e")
CAB=C("5f9ea0"); CABD=C("4a8385"); COUNTER=C("fff4dd"); COUNTERD=C("e3c99a")
DOG=C("e8a34c"); DOGD=C("c97e2e"); CREAM=C("fff1d6"); DARK=C("33241a")
PINK=C("ff8fa3"); RED=C("e4574d"); GREY=C("8d99ae"); GREYD=C("5d6b82")
MASK=C("3d4657"); COOKIE=C("c68642"); CHOC=C("5b3a29"); GLASS=C("bfe6ef")
WHITE=C("ffffff")

# background kitchen
rect(0,0,1024,1024,WALL)
for x in range(0,1024,128): rect(x,0,x+4,620,WALL2)
# window left-top with moon (night heist)
rrect(56,52,330,300,18,WHITE); rrect(72,68,314,284,12,C("27436b"))
circle(250,120,34,C("ffe9a8")); circle(234,108,30,C("27436b"))
for sx,sy in [(110,110),(150,190),(120,240),(280,220)]: star(sx,sy,10,C("ffe9a8"))
rect(186,68,200,284,WHITE); rect(72,168,314,182,WHITE)
# hanging pans / shelf right top (no text)
rect(640,120,970,136,C("9a6a44"))
for cx,col in [(700,RED),(790,C("f2b134")),(880,CAB)]:
    line(cx,136,cx,168,8,DARK); circle(cx,205,38,col); circle(cx,205,27,C("e8e8e8"))
# floor
rect(0,820,1024,1024,FLOOR)
for y in (880,950): rect(0,y,1024,y+6,FLOOR2)
for x in range(40,1024,180): line(x,1024,x+90,820,5,FLOOR2)

# counter + cabinets (counter top y=560)
rect(360,560,1024,610,COUNTER); rect(360,596,1024,612,COUNTERD)
rect(392,612,1024,880,CAB)
for x in (560,730,900):
    rrect(x-130,650,x+30,840,14,CABD); rrect(x-118,662,x+18,828,10,CAB)
    circle(x-50,745,10,C("ffd166"))
ellipse(700,895,330,26,C("a96f43"))

# ---- raccoon on counter, right, stealing ----
# tail striped behind
ellipse(918,470,95,42,GREY,-0.7)
for t in (-50,-18,14,46):
    ellipse(918+t*0.7,470-t*0.65,16,40,GREYD,-0.7)
# body
ellipse(812,478,88,82,GREY)
ellipse(812,505,56,55,C("d7dee8"))
# feet on counter
ellipse(752,558,34,15,GREYD); ellipse(868,558,34,15,GREYD)
# head
circle(812,372,78,GREY)
# ears
poly([(748,322),(738,252),(800,292)],GREY); poly([(876,322),(886,252),(824,292)],GREY)
poly([(756,306),(750,272),(784,294)],PINK); poly([(868,306),(874,272),(840,294)],PINK)
# mask band
ellipse(812,368,76,40,MASK)
ellipse(812,418,52,38,WHITE)          # muzzle/cheeks
circle(772,420,30,WHITE); circle(852,420,30,WHITE)  # stuffed cheeks
# eyes gleeful (looking at cookie)
circle(778,364,13,WHITE); circle(846,364,13,WHITE)
circle(782,368,7,DARK); circle(850,368,7,DARK)
circle(785,365,2.5,WHITE); circle(853,365,2.5,WHITE)
ellipse(812,404,13,9,DARK)            # nose
arc(812,414,26,0.25,math.pi-0.25,7,DARK)  # grin
# cookie in mouth
circle(812,452,26,COOKIE)
for dx,dy in [(-10,-8),(9,-4),(-3,10),(12,11)]: circle(812+dx,452+dy,4,CHOC)
# bulging loot sack beside raccoon, stuffed with cookies
ellipse(945,505,52,58,C("b5654d")); ellipse(945,520,40,42,C("c97a5e"))
ellipse(945,452,30,14,C("8f4a36"))
for cx,cy in [(922,438),(950,428),(972,445)]:
    circle(cx,cy,17,COOKIE)
    for dx,dy in [(-5,-4),(6,4)]: circle(cx+dx,cy+dy,3,CHOC)
# arms: one reaching into jar side, one clutching a cookie to chest
line(752,478,700,512,34,GREY); circle(694,516,20,GREYD)
line(868,478,838,522,34,GREY)
circle(832,528,24,COOKIE)
for dx,dy in [(-8,-6),(8,2),(0,10)]: circle(832+dx,528+dy,3.5,CHOC)
circle(858,512,18,GREYD)
# crumbs on stuffed cheeks
for cx,cy in [(748,438),(876,440),(762,452)]: circle(cx,cy,4,COOKIE)

# open cookie jar being pushed toward raccoon; lid popped off in the air
ellipse(645,508,58,64,GLASS)
ellipse(645,508,46,52,C("dff3f8"))
for cx,cy in [(622,482),(658,498),(632,532),(664,540),(645,462)]:
    circle(cx,cy,20,COOKIE)
    for dx,dy in [(-6,-5),(7,3),(0,9)]: circle(cx+dx,cy+dy,3.5,CHOC)
ellipse(645,448,58,15,C("9fd3e2"))    # open rim
ellipse(645,448,42,9,C("7fb8c9"))
# flying lid + pop sparkles (above the jar, clear of the dog's head)
ellipse(652,352,44,15,RED,0.45); circle(640,336,12,C("ffd166"))
for sx,sy in [(592,318),(712,322),(700,392)]: star(sx,sy,13,C("ffd166"))
# push motion lines behind jar
for yy in (478,508,538): line(545,yy,578,yy,8,C("e8a34c"))
# spilled cookies on counter
for cx,cy in [(565,575),(600,588),(905,580),(950,565)]:
    ellipse(cx,cy,26,13,COOKIE)
    for dx,dy in [(-8,-3),(6,2),(12,-4)]: circle(cx+dx,cy+dy,3,CHOC)

# ---- big friendly guard dog, left/center, helping ----
# tail wagging with motion arcs (kept inside frame)
arc(185,770,80,2.7,4.3,14,DOGD); arc(185,770,112,2.8,4.2,9,DOGD)
ellipse(185,705,82,30,DOG,-0.8); ellipse(140,662,36,23,CREAM,-0.8)
# body sitting
ellipse(360,720,185,175,DOG)
ellipse(360,765,115,130,CREAM)
# hind paws
ellipse(225,885,72,32,DOG); ellipse(500,885,72,32,DOG)
for x in (195,228,468,500): line(x,868,x,892,6,DOGD)
# raised front leg with paw planted ON the jar, pushing it to the raccoon
line(475,705,590,530,62,DOG)
ellipse(602,518,40,34,DOG,-0.4)
for dx in (-16,2,20): line(602+dx,494,606+dx,522,6,DOGD)
# other paw patting its own belly with pride
line(262,712,318,788,56,DOG); ellipse(326,798,38,27,DOG,0.5)
# head big
circle(360,455,168,DOG)
# floppy ears
ellipse(215,470,58,125,DOGD,0.25); ellipse(505,470,58,125,DOGD,-0.25)
ellipse(222,485,34,92,C("a96a28"),0.25); ellipse(498,485,34,92,C("a96a28"),-0.25)
# guard cap (tiny, silly) - blue cap, no badge text
arc(360,392,150,math.pi*1.08,math.pi*1.92,54,C("33527a"))
ellipse(360,330,150,42,C("3f6391"))
ellipse(455,352,78,20,C("33527a"))    # brim to side
circle(360,292,17,C("ffd166"))
# muzzle beaming
ellipse(360,535,105,72,CREAM)
ellipse(360,492,34,24,DARK)           # nose
circle(348,484,9,WHITE)
arc(360,505,72,0.15,math.pi-0.15,11,DARK)   # huge grin
# tongue out happily
ellipse(392,592,30,44,PINK,0.15); line(392,562,392,620,5,C("e56b84"))
# closed happy eyes (arcs) + brows up
arc(292,440,34,math.pi*1.1,math.pi*1.9,11,DARK)
arc(428,440,34,math.pi*1.1,math.pi*1.9,11,DARK)
arc(292,398,36,math.pi*1.15,math.pi*1.85,8,DOGD)
arc(428,398,36,math.pi*1.15,math.pi*1.85,8,DOGD)
# rosy cheeks, spot
circle(258,520,26,C("f4a261")); circle(462,520,26,C("f4a261"))
# collar with heart tag (no text)
arc(360,585,120,0.35,math.pi-0.35,26,RED)
heart(360,712,22,C("ffd166"))

# hearts / sparkles of pride
heart(585,300,26,PINK); heart(505,205,19,RED); heart(150,380,20,PINK)
star(600,395,18,C("ffd166")); star(955,330,16,C("ffd166")); star(90,520,15,C("ffd166"))

# downsample SSxSS and write PNG
out = bytearray(W*H*3)
for y in range(H):
    for x in range(W):
        r=g=b=0
        for dy in range(SS):
            base=((y*SS+dy)*w+x*SS)*3
            for dx in range(SS):
                i=base+dx*3; r+=px[i]; g+=px[i+1]; b+=px[i+2]
        o=(y*W+x)*3; n=SS*SS
        out[o]=r//n; out[o+1]=g//n; out[o+2]=b//n

raw=b"".join(b"\x00"+bytes(out[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(tag,data):
    c=struct.pack(">I",len(data))+tag+data
    return c+struct.pack(">I",zlib.crc32(tag+data)&0xffffffff)
png=(b"\x89PNG\r\n\x1a\n"
     +chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
     +chunk(b"IDAT",zlib.compress(raw,9))
     +chunk(b"IEND",b""))
os.makedirs("output",exist_ok=True)
with open("output/entry.png","wb") as f: f.write(png)
print("wrote output/entry.png",len(png),"bytes",W,"x",H)
