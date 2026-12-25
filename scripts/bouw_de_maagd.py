"""Theater De Maagd (voormalige H. Maagdkerk, 1824-1829, toren 1846), Grote Markt 32, Bergen op Zoom (rijksmonument 9127) - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = langs de voorgevel (links -> rechts vanaf de Grote Markt), y = naar het koor, z = 0 = bordes voor de deuren = NAP + 10,6 m.
[L] laserhoogte AHN + BAG-omtrek, [F] foto's, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='De_Maagd'
for f_ in('gereedschap','bekleding'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
sys.path.insert(0,ROOT+'/scripts/lokaal'); import lok as LK
G1='1 Voorgevel'; G2='2 Toren'; G3='3 Kerkzaal'; G4='4 Koor'; G5='5 Daken'; G6='6 Bijgebouwen'; G7='7 Voorplein en trap'
TINT['bak']=['kerk0','kerk1','kerk2']; TINT['leer']=['leer0','leer1','leer2']; STEEN['leer']=(7000,8000,5,5); DAKRIJ['leer']=[(i*1000.,(i+1)*1000.,'leer') for i in range(40)]; DAKRIJ['lei']=[(i*175.,(i+1)*175.,'lei') for i in range(150)]
for k_ in('rood','bakr','witb','zijb'): TINT[k_]=[k_+str(i) for i in range(3)]; STEEN[k_]=(222,222,8,9)
TINT['leik']=['lei0','lei1','lei2']; STEEN['leik']=(165,165,5,16); DAKRIJ['leik']=[(i*115.,(i+1)*115.,'leik') for i in range(200)]
TINT['panr']=['panr0','panr1','panr2']; STEEN['panr']=STEEN['pan']; DAKRIJ['panr']=[(i*290.,(i+1)*290.,'panr') for i in range(90)]
RB=lambda n=320:[(i*68.,(i+1)*68.,'bak') for i in range(n)]
mal=lambda P,x,z:shapely.affinity.translate(P,x,z); lijst=profiel
def bx(x0,x1,y0,y1,z0,z1): return box(x0*1000,x1*1000,y0*1000,y1*1000,z0*1000,z1*1000)     # doos in meters
def tekst(s,x,z,h,b=None,font='DejaVu Serif'):
    P=Polygon()
    for p in TextPath((0,0),s,size=100,prop=FontProperties(family=font,weight='bold')).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); kx=b/(a[2]-a[0]) if b else k; P=shapely.affinity.scale(P,kx,k,origin=(0,0)); a=P.bounds; return shapely.affinity.translate(P,x-(a[0]+a[2])/2,z-(a[1]+a[3])/2)
def rand(pr,x0,x1,y0,y1):
    """rondom lopende lijst om een rechthoek (m): pr = [(uitsprong mm, hoogte m)] van onder naar boven"""
    r=[[(x0*1000-d,y0*1000-d,z*1000),(x1*1000+d,y0*1000-d,z*1000),(x1*1000+d,y1*1000+d,z*1000),(x0*1000-d,y1*1000+d,z*1000)] for d,z in pr]; f=[]
    for a,b in zip(r,r[1:]): f+=[(a[i],a[(i+1)%4],b[(i+1)%4],b[i]) for i in range(4)]
    return veelvlak([r[0][::-1],r[-1]]+f)
def ngon(R,z,n=8,o=(0,0)): return [(o[0]+R*math.sin(2*math.pi*i/n)*1000,o[1]-R*math.cos(2*math.pi*i/n)*1000,z*1000) for i in range(n)]
def stapel(pr,n=8,o=(0,0)):                      # achthoekige (n) stapel, hoekpunt naar voren; pr=[(straal,z)]
    r=[ngon(a,z,n,o) for a,z in pr]; f=[]
    for a,b in zip(r,r[1:]): f+=[(a[i],a[(i+1)%n],b[(i+1)%n],b[i]) for i in range(n)]
    return veelvlak([r[0][::-1],r[-1]]+f)
# ================================================================ 1. voorgevel [F]: maten uit de foto van 2023, schaal 46,8 px/m op de BAG-breedte
XB=(-4.02,0.,4.02); W2=6.9; HB=17.8; PIL=(-6.05,-2.0,2.0,6.05); G26=os.environ.get('GEVEL')!='oud'; kl=lambda nieuw,gewoon: nieuw if G26 else gewoon
# Standaard: de gevel sinds de renovatie van 2026 [N]: THEATER DE MAAGD, wit, zandgrijs en rode accenten. GEVEL=oud bouwt de gevel tot 2025: DE MAAGD, creme en zand, zonder rood [F]
WIT='gwit'; BGE=kl('zandgrijs','gcreme'); ZND=kl('afdekgrijs','gzand'); MUUR=kl('gwit','gzand'); ROOD=kl('trood','gcreme'); RW=kl('trood','gwit'); LYST=kl('zandgrijs','gwit'); TVLAK=kl('gwit','gcreme')
DEUR=mal(bpv(1120,4450,1120,0,rond=True),0,0)
romp=bx(-W2,W2,0,5.25,0,HB); sn=[]
for x in XB: g=pp(DEUR,-60,620); g.translate(V(x*1000,0,0)); sn.append(g); sn.append(bx(x-1.15,x+1.15,-.1,.35,6.37,8.7))
sn+=[bx(-6.6,6.6,.62,4.9,.1,9.2),bx(-5.67,5.67,-.1,.14,13.1,15.28)]; ov=Part.makeCylinder(300,9e3,V(0,0,0),V(1,0,0)); ov=ov.transformGeometry(App.Matrix(1,0,0,0,0,1,0,0,0,0,1.65,0,0,0,0,1)); ov.translate(V(-9e3,2600,14300)); ov2=ov.copy(); ov2.translate(V(9e3,0,0)); ovs=ov.common(bx(-9,-6.4,0,6,10,17)); ovr=ov2.common(bx(6.4,9,0,6,10,17)); sn+=[ovs,ovr]
rb=romp.cut(sn); zet('Voorgevel - onderbouw',rb.common(bx(-9,9,-1,9,0,11.2)),G1,MUUR); zet('Voorgevel - bovenbouw',rb.common(bx(-9,9,-1,9,11.2,HB)),G1,WIT)
zet('Voorgevel - ovale vensters zijkant',comp([bx(-6.6,-6.55,2.2,3,13.7,14.9),bx(6.55,6.6,2.2,3,13.7,14.9)]),G1,'glas')
MP=[schuif(x*1000,0,0) for x in PIL]
reeks('Pilaster - schacht',comp([box(-675,675,-280,20,1240,8505)]),MP,G1,BGE)
kp=rand([(0,8.5),(28,8.52),(28,8.62),(0,8.64),(0,8.78),(35,8.8),(48,8.84),(48,8.9),(20,8.92),(20,8.98),(95,9.06),(120,9.12),(120,9.17),(200,9.19),(200,9.33),(0,9.36)],-.675,.675,-.28,.05); bx9=lambda a,b:bx(-2,2,-2,2,a,b)
reeks('Pilaster - kapiteel rood',comp([kp.common(bx9(8,8.63)),kp.common(bx9(8.91,9.5))]),MP,G1,ROOD); reeks('Pilaster - kapiteel halsband',kp.common(bx9(8.63,8.91)),MP,G1,BGE)
reeks('Pilaster - basement',comp([rand([(150,0),(150,.86),(125,.9),(125,.96),(165,.99),(190,1.05),(190,1.13),(165,1.19),(110,1.21),(110,1.26),(60,1.29),(40,1.37),(0,1.42)],-.675,.675,-.28,.05)]),MP,G1,'hardbruin')
q=[rand([(40,9.37),(40,9.55),(70,9.58),(70,9.78),(110,9.82),(110,9.9),(30,9.95)],-W2,W2,-.28,5.2),rand([(6,9.9),(6,11.02),(60,11.05),(60,11.12),(240,11.2),(260,11.32),(330,11.36),(330,11.42),(0,11.5)],-W2,W2,-.28,5.2)]
snd=bx(-W2+.01,W2-.01,.02,5.24,9,12); zet('Hoofdgestel onder - fries',q[1].cut(snd).common(bx(-9,9,-2,5.24,9,11.03)),G1,BGE); zet('Hoofdgestel onder - lijsten',comp([q[1].cut(snd).common(bx(-9,9,-2,5.24,11.03,12))]),G1,LYST); zet('Hoofdgestel onder - architraaf',q[0].cut(snd).common(bx(-9,9,-2,5.24,9,12)),G1,BGE); zet('Hoofdgestel onder - schaduwvoeg',rand([(34,9.945),(34,9.985),(0,9.99)],-W2,W2,-.28,5.2).cut(snd),G1,BGE)
# bovenbouw: verdiept vlak met letters
zet('Bovenbouw - lijst om naamveld',comp([pp(sbox(-5670,13100,5670,15280).difference(sbox(-5670+a,13100+a,5670-a,15280-a)),y,145) for a,y in((55,30),(110,85))]),G1,kl('trood',ZND)); zet('Bovenbouw - naamveld',pp(sbox(-5670,13100,5670,15280),128,150),G1,BGE)
def deco(s):                                   # geometrische art-decoletters naar de nieuwe gevelletters [N]; hoogte 1
    U=shapely.union_all; pl=lambda *p:Polygon(p); rh=sbox; ci=lambda x,y,rx,ry:shapely.affinity.scale(shapely.Point(x,y).buffer(1,quad_segs=24),rx,ry,origin=(x,y)); d=.25
    if s=='T': return U([rh(0,.79,.88,1),rh(.31,0,.57,1)])
    if s=='H': return U([rh(0,0,d,1),rh(.62,0,.62+d,1),rh(0,.39,.8,.59)])
    if s=='E': return U([rh(0,0,d+.02,1)]+[rh(0,a,.8,a+.205) for a in(0,.4,.795)])
    if s=='A': return pl((0,0),(.46,1.04),(.56,1.04),(1.02,0),(.74,0),(.67,.17),(.35,.17),(.28,0)).difference(pl((.42,.34),(.6,.34),(.51,.57)))
    if s=='R': return U([rh(0,0,d,1),ci(.47,.665,.36,.335).difference(ci(.45,.665,.145,.13)).intersection(rh(.44,0,2,2)),rh(.1,.795,.47,1),rh(.1,.33,.47,.535),pl((.3,.42),(.56,.42),(.95,.0),(.8,-.09),(.62,-.02))])
    if s=='D': return U([rh(0,0,d,1),ci(.3,.5,.5,.5).difference(ci(.28,.5,.27,.29)).intersection(rh(.27,0,2,2)),rh(.1,.79,.3,1),rh(.1,0,.3,.21)])
    if s=='M': return pl((0,0),(.27,1.04),(.37,1.04),(.64,.52),(.91,1.04),(1.01,1.04),(1.28,0),(1.02,0),(.9,.53),(.69,.06),(.59,.06),(.38,.53),(.26,0))
    if s=='G': return U([ci(.5,.5,.5,.52).difference(ci(.52,.5,.25,.3)).difference(pl((.5,.5),(1.3,.5),(1.3,.95),(.86,.9))),rh(.5,.36,.99,.55)]).difference(rh(.985,-1,2,2))
LETTERS=[('T',105,180),('H',185,265),('E',273,340),('A',343,429),('T',430,500),('E',512,576),('R',586,666),('D',710,776),('E',783,844),('M',878,990),('A',996,1082),('A',1088,1174),('G',1168,1233),('D',1242,1310)]; T=[]     # plaats van elke letter op de foto
for c_,a_,b_ in LETTERS: g=deco(c_); b=g.bounds; w=(b_-a_)*8.72; T.append(shapely.affinity.affine_transform(g,[w/(b[2]-b[0]),0,0,960,(a_-707.5)*8.72-b[0]*w/(b[2]-b[0]),13690]))
if not G26: T=[tekst('DE MAAGD',0,14150,1120,10350)]
T=shapely.union_all([t.buffer(9,join_style=2) if G26 else t for t in T]); lg=list(T.geoms)
zet(kl('Letters THEATER DE MAAGD','Letters DE MAAGD'),comp([pp(T.buffer(-14,join_style=2),-30,-20),pp(T,-20,52)]),G1,kl('marine','letter'))
strip=T.buffer(-48,join_style=2); strip=strip.difference(strip.buffer(-26,join_style=2)); zet('Letters - ledstrip aan de achterkant',pp(strip,52,60),G1,'ledletter')
zet('Letters - afstandhouders',comp([buis((x*1.,50,z*1.),(x*1.,130,z*1.),14) for g in lg for x,z in[(g.representative_point().x,g.representative_point().y)]]),G1,'staal')
zet('Kroonlijst boven',rand([(0,16.05),(40,16.12),(40,16.2),(130,16.3),(150,16.42),(210,16.46),(210,16.55),(0,16.68)],-W2,W2,0,5.25).cut(bx(-W2+.3,W2-.3,.3,5.0,16,17)),G1,LYST)
# attiek: muurtjes met penanten en verdiepte vakken
zet('Attiek - muren',bx(-W2,W2,0,5.25,HB,18.4).cut(bx(-W2+.3,W2-.3,.3,5.4,HB-.1,19)),G1,WIT)
pe=[(-6.92,-5.88,.07),(-2.63,-1.63,.13),(1.65,2.65,.13),(5.88,6.92,.07)]; zij=[(-W2-.07,-W2+.3),(W2-.3,W2+.07)]; pz=[(.0,1.0),(4.3,5.25)]
zet('Attiek - penanten',comp([bx(a,b,-d,.32,16.66,18.4) for a,b,d in pe]+[rand([(35,16.62),(35,16.8),(15,16.84),(0,16.86)],a,b,-d,.3) for a,b,d in pe]+[bx(c,d,a,b,16.66,18.4) for c,d in zij for a,b in pz]),G1,LYST)
vk=[(-5.88,-2.63,0),(-1.63,1.65,.06),(2.65,5.88,0)]; zet('Attiek - vakken',comp([bx(a,b,-.012-d,.02,16.7,18.32) for a,b,d in vk]+[bx(-W2-.012,-W2+.02,1.0,4.3,16.7,18.32),bx(W2-.02,W2+.012,1.0,4.3,16.7,18.32)]),G1,MUUR)
zet('Attiek - verhoogde velden',comp([bx(a+.32,b-.32,-.075-d,0,17.02,17.86) for a,b,d in vk]+[bx(a+.28,b-.28,-.045-d,0,16.98,17.9) for a,b,d in vk]+[bx(-W2-.075,-W2,1.35,3.95,17.02,17.86),bx(W2,W2+.075,1.35,3.95,17.02,17.86)]),G1,BGE)
pd=[(20,18.26),(55,18.28),(55,18.34),(95,18.37),(95,18.44),(130,18.46),(130,18.52),(0,18.53)]; gt=bx(-W2+.33,W2-.33,.33,6,18,19)
op=lambda pr,k:[(u,h+k*.004) for u,h in pr]; zet('Attiek - dekplaat',comp([rand(pd,-W2,W2,0,5.25).cut(gt),rand(op(pd,1),-2.63,2.65,-.06,.3)]+[rand(op(pd,2),a,b,-d,.304) for a,b,d in pe]),G1,LYST)
pz2=[(112,18.525),(112,18.6),(0,18.63)]; zet('Attiek - afdekking',comp([rand(pz2,-W2,W2,0,5.25).cut(gt),rand(op(pz2,1),-2.63,2.65,-.06,.306)]+[rand(op(pz2,2),a,b,-d,.31) for a,b,d in pe]),G1,ZND)
zet('Plat dak voorbouw',bx(-W2+.3,W2-.3,.3,5.25,HB,HB+.03),G1,'leer'); zet('Installaties op het platte dak',comp([bx(-5.7,-3.7,2.6,4.6,HB,18.75),bx(-5.8,-3.6,2.5,4.7,18.7,18.8),bx(-3.4,-2.75,3.6,4.5,HB,19.3),bx(3.7,5.6,2.6,4.6,HB,18.75),bx(3.6,5.7,2.5,4.7,18.7,18.8)]),G1,'dakgrijs')
# boogdeuren [F]
MD=[schuif(x*1000,0,0) for x in XB]; k_=[]; hoog=sbox(-3e3,3330,3e3,9e3)
for i in range(13):                             # boogblokken met drie banden, elk iets verder terug
    a0,a1=[math.pi*j/13 for j in(i,i+1)]; w=Polygon([(0,3330),(3e3*math.cos(a0),3330+3e3*math.sin(a0)),(3e3*math.cos(a1),3330+3e3*math.sin(a1))])
    for r0,r1,y in((0,105,-45),(105,215,-85),(215,325,-125)): k_.append(pp((DEUR.buffer(r1).difference(DEUR.buffer(r0) if r0 else DEUR)).intersection(w).intersection(hoog).buffer(-3),y,20))
k_.append(pp(DEUR.difference(DEUR.buffer(-28)).intersection(sbox(-3e3,30,3e3,9e3)),-40,438))
k_+=[pp(DEUR.buffer(b_).difference(DEUR.buffer(a_)).intersection(hoog),y,20) for a_,b_,y in((325,365,-165),(365,400,-200))]
for e in(-1,1):
    k_+=[pp(sbox(min(e*a_,e*b_),z,max(e*a_,e*b_),z1-6),y,20) for z,z1 in((620,1450),(1450,2280),(2280,3010)) for a_,b_,y in((1120,1200,-60),(1200,1345,-95),(1345,1425,-60))]
    k_+=[rand([(35,0),(35,.52),(20,.56),(20,.6),(0,.62)],min(e*1.12,e*1.425),max(e*1.12,e*1.425),-.095,.35),rand([(0,3.0),(22,3.01),(22,3.05),(0,3.06),(0,3.12),(30,3.14),(62,3.2),(62,3.28),(80,3.29),(80,3.34),(0,3.35)],min(e*1.13,e*1.425),max(e*1.13,e*1.425),-.1,.35)]
reeks('Boogdeur - natuurstenen omlijsting',comp(k_),MD,G1,'hardbruin')
fr=DEUR.difference(DEUR.buffer(-70)).union(sbox(-1120,0,1120,60)).union(sbox(-1120,2420,1120,2500)).union(sbox(-1120,3180,1120,3240)).union(shapely.union_all([sbox(x-30,0,x+30,2450) for x in(-1060,0,1060)])).intersection(DEUR)
reeks('Boogdeur - stalen pui',pp(fr,440,520),MD,G1,'ijzer'); reeks('Boogdeur - glas',pp(DEUR.buffer(-20),478,486),MD,G1,'glas'); reeks('Boogdeur - lichtbak',box(-1050,1050,425,500,2520,3150),MD,G1,'dakgrijs')
reeks('Boogdeur - beslag en strepen',comp([box(a,b,428,492,c,d) for a,b in((-1050,-900),(-130,-12),(12,130),(900,1050)) for c,d in((2380,2450),(45,110))]+[box(-1050,1050,436,446,2395,2412)]),MD,G1,'staal'); reeks('Boogdeur - matte band',box(-1040,1040,474,480,1180,1290),MD,G1,'glaslicht')
reeks('Boogdeur - lange grepen',comp([buis((x,395,350),(x,395,2250),19) for x in(-150,150)]+[buis((x,395,z),(x,450,z),10) for x in(-150,150) for z in(500,2100)]),MD,G1,'staal'); reeks('Boogdeur - drempel',box(-1120,1120,-120,620,0,40),MD,G1,'trede')
reeks('Vierkant venster - kozijn',comp([box(-1150,1150,-12,345,6370,8700).cut(box(-1085,1085,-50,400,6435,8635)),lijst([(-60,6330),(-60,6375),(330,6400),(330,6330)],-1190,1190)]),MD,G1,'ijzer'); reeks('Vierkant venster - glas',box(-1100,1100,45,53,6400,8680),MD,G1,'glas')
zet('Voorgevel - muurringen',comp([buis((x*1000,-70,12230),(x*1000,10,12230),12) for x in(-4.2,0,4.1)]+[Part.makeTorus(70,11,V(x*1000,-62,12165),V(0,1,0)) for x in(-4.2,0,4.1)]),G1,'ijzer')
# gevelverlichting [N]: ledarmaturen onder aan de penanten van de attiek en twee schijnwerpers op zwarte zuilen; lichtbundel aangenomen
ML=[schuif((a+b)*500,-d*1000,0) for a,b,d in pe]; reeks('Gevelverlichting - armatuur attiek',comp([box(-270,270,-190,-60,16985,17030),box(-200,-170,-70,5,16960,17000),box(170,200,-70,5,16960,17000)]),ML,G1,LYST); reeks('Gevelverlichting - ledlijn attiek',box(-255,255,-180,-75,17030,17036),ML,G1,'spotlijn')
MZ=[schuif(-6250,-2350,0),schuif(6350,-2350,0)]; reeks('Gevelverlichting - lichtzuil',comp([box(-150,150,-150,150,0,3500)]+[box(-154,154,-154,154,z,z+6) for z in(700,1400,2100,2800)]),MZ,G1,'zwart'); reeks('Gevelverlichting - schijnwerper',comp([box(-190,190,-60,110,3560,3790),box(-210,-195,-30,30,3480,3700),box(195,210,-30,30,3480,3700),box(-210,210,-30,30,3480,3500)]),MZ,G1,'ijzer'); reeks('Gevelverlichting - schijnwerper glas',box(-170,170,-40,90,3790,3796),MZ,G1,'spotlamp')
if not G26:
    zet('Voorgevel - vlaggenstokken',comp([buis((x*1000,-280,3300),(x*1000-400,-1500,4400),18) for x in(-2.45,2.45)]),G1,'staal')
    for i,x in enumerate((-2.45,2.45)): zet('Vlag %d'%(i+1),comp([Part.Face(Part.makePolygon([V(x*1000-395,-1485,4385),V(x*1000-150,-740,3710),V(x*1000-130,-800,2750),V(x*1000-395,-1485,4385)])),Part.Face(Part.makePolygon([V(x*1000-395,-1485,4385),V(x*1000-130,-800,2750),V(x*1000-300,-1250,2950),V(x*1000-395,-1485,4385)]))]),G1,'deurblauw')
zet('Voorgevel - naambord',box(1850,2250,-292,-278,1650,1850),G1,'brons'); log('voorgevel')
# ================================================================ 2. toren [F][L]
TY=2.75; o=(0,TY*1000); q=[bx(-1.65,1.65,TY-2.42,TY+2.42,HB,23.95),bx(-2.42,2.42,TY-1.65,TY+1.65,HB,23.95),bx(-1.78,1.78,TY-1.78,TY+1.78,HB,23.95)]; ro=fuse(q); GL=bpv(735,21970,260,19450,rond=True)
MT=[schuif(0,o[1],0)*kwart(k)*schuif(0,-2420,0) for k in range(4)]
hol=bx(-1.35,1.35,TY-1.35,TY+1.35,18.6,23.6); ro=ro.cut([_tr(pp(GL,-50,1200),m) for m in MT]+[hol]+[_tr(box(x*1000-65,x*1000+65,-20,160,23100,23350),m) for m in MT for x in(-1.05,-.36,.36,1.05)]); zet('Toren - schacht',ro,G2,TVLAK); zet('Toren - donkere klokkenkamer',bx(-1.1,1.1,TY-1.1,TY+1.1,18.6,23.5),G2,'donker')
zet('Toren - sokkel',rand([(60,HB),(60,18.35),(20,18.42),(0,18.44)],-2.42,2.42,TY-2.42,TY+2.42).cut(bx(-1.3,1.3,TY-1.3,TY+1.3,HB+.1,19)),G2,WIT)
zu=draai([(430,18440),(430,18540),(400,18560),(420,18610),(400,18660),(355,18690),(365,18800),(362,20600),(345,22000),(315,23350),(345,23370),(345,23410),(315,23430),(315,23560),(400,23680),(0,23680)]); zu=comp([zu,box(-420,420,-420,420,23680,23900),box(-440,440,-440,440,18420,18500)]); MU=[schuif(a*2030,o[1]+b*2030,0) for a in(-1,1) for b in(-1,1)]; reeks('Toren - zuil',zu.common(box(-600,600,-600,600,18000,23440)),MU,G2,LYST); reeks('Toren - zuilkapiteel',zu.common(box(-600,600,-600,600,23440,24000)),MU,G2,RW)
reeks('Toren - galmborden',comp([lijst([(-110,z),(-110,z+55),(420,z+190),(420,z+135)],-760,760) for z in(19830,20360,20890,21420)]),MT,G2,RW)
co=[]
for e in(-1,1): co.append(profiel([(0,21900),(-70,21900),(-105,21950),(-95,22040),(-60,22110),(-85,22200),(-170,22270),(-190,22330),(-190,22390),(0,22390)],e*960-85,e*960+85)); co.append(box(e*960-105,e*960+105,-215,10,22390,22440))
hd=co+[lijst([(0,22440),(-90,22450),(-90,22530),(-130,22545),(-270,22620),(-290,22650),(-290,22710),(-260,22725),(0,22790)],-1270,1270),box(-1010,1010,-35,10,22250,22440),lijst([(-120,19330),(-120,19420),(20,19470),(20,19330)],-900,900),pp(GL.buffer(70).difference(GL).intersection(sbox(-3e3,21700,3e3,3e4)),-22,10)]
reeks('Toren - vensterlijsten',comp(hd),MT,G2,kl(BGE,ZND))
gz=[box(-760,760,-800,300,24050,25500)]     # rond venster doorbreekt het hoofdgestel
hg=rand([(30,23.9),(30,24.08),(70,24.1),(70,24.3),(40,24.33),(40,24.42),(110,24.5),(250,24.58),(270,24.7),(330,24.74),(330,24.82),(0,24.92)],-2.42,2.42,TY-2.42,TY+2.42).cut([_tr(g,m) for m in MT for g in gz]); zet('Toren - hoofdgestel',hg.common(bx(-9,9,-9,9,24.44,26)),G2,LYST); zet('Toren - fries',hg.common(bx(-9,9,-9,9,23,24.44)),G2,WIT)
hp=[(0,23900),(-75,23900),(-75,24010),(-100,24020),(-100,24100),(-130,24110),(-130,24190),(-85,24200),(-85,24560),(-150,24600),(-150,24650),(0,24650)]; reeks('Toren - vooruitspringend middendeel',profiel(hp,-1760,1760).cut(gz[0]),MT,G2,WIT)
reeks('Toren - schaduwband',comp([box(a,b,-165,0,24655,24715) for a,b in((-1770,-770),(770,1770))]+[box(e*2150-330,e*2150+330,-122,0,24500,24560) for e in(-1,1)]),MT,G2,'zwart')
reeks('Toren - lijststukken naast het ronde venster',comp([lijst([(0,24715),(-300,24715),(-330,24740),(-330,24800),(-370,24815),(-370,24880),(0,24900)],a,b) for a,b in((-1800,-770),(770,1800))]),MT,G2,LYST)
reeks('Toren - ankers',comp([box(x-10,x+10,-16,0,z,z+70) for x in(-1450,1450) for z in(19300,20900,22300)]),MT,G2,'staal')
RD=shapely.Point(0,24680); TP=Polygon([(-1980,24000),(1980,24000),(1980,24850),(0,26150),(-1980,24850)]); rk=1300/1980
fv=TP.difference(RD.buffer(500,quad_segs=20)); tz=lambda a,b:Polygon([(-2150,24850+a-170*rk),(0,26150+a),(2150,24850+a-170*rk),(2150,24850+b-170*rk),(0,26150+b),(-2150,24850+b-170*rk)])
reeks('Toren - fronton vlak',comp([pp(fv,-45,300),pp(TP.intersection(sbox(-3e3,24800,3e3,3e4)).difference(RD.buffer(500)),250,1500)]),MT,G2,TVLAK); reeks('Toren - fronton lijsten',comp([pp(tz(-190,-60),-170,10),pp(tz(-90,20),-330,10),pp(tz(-10,60),-400,10),pp(RD.buffer(660,quad_segs=20).difference(RD.buffer(500,quad_segs=20)),-110,20),box(-230,230,-330,120,26080,26420)]),MT,G2,LYST)
reeks('Toren - schaduw onder het fronton',pp(tz(-250,-190),-120,10).cut(pp(RD.buffer(660),-400,400)),MT,G2,'zwart'); reeks('Toren - frontondakje (lood)',pp(tz(58,85),-410,1500),MT,G2,'lood'); reeks('Toren - rond venster',pp(RD.buffer(505,quad_segs=20),60,75),MT,G2,'zwart')
if G26:
    zet('Toren - maskerrond ring',_tr(pp(RD.buffer(664,quad_segs=20).difference(RD.buffer(520,quad_segs=20)),-150,-60),MT[0]),G2,'zwart'); zet('Toren - maskerrond veld',_tr(pp(RD.buffer(522,quad_segs=20),-85,-60),MT[0]),G2,ROOD)
    def masker(blij):                              # lachend en huilend masker [N]
        P=Polygon([(-230,175),(-120,120),(0,105),(120,120),(230,175),(215,20),(150,-120),(0,-205),(-150,-120),(-215,20)]).buffer(-30).buffer(30); oog=[shapely.affinity.rotate(shapely.affinity.scale(shapely.Point(e*92,28).buffer(48),1.15,.5),-e*(14 if blij else -18)) for e in(-1,1)]; b=shapely.Point(0,-40 if blij else -170).buffer(105).difference(shapely.Point(0,5 if blij else -215).buffer(112)); return P.difference(shapely.union_all(oog+[b]))
    tf=lambda P,x,z,r:shapely.affinity.translate(shapely.affinity.rotate(P,r,origin=(0,0)),x,24680+z); m1,m2=tf(masker(False),-175,15,12),tf(masker(True),165,-15,-12); zet('Toren - toneelmaskers',_tr(comp([pp(m1.difference(m2.buffer(16)),-115,-84),pp(m2,-135,-84)]),MT[0]),G2,BGE)
reeks('Toren - hoekblok',comp([box(-340,340,-340,340,24850,25300),rand([(0,25.22),(35,25.25),(35,25.3),(0,25.34)],-.34,.34,-.34,.34)]),[schuif(a*2120,o[1]+b*2120,0) for a in(-1,1) for b in(-1,1)],G2,WIT); zet('Toren - dak onder de spits',bx(-2.4,2.4,TY-2.4,TY+2.4,24.8,24.95),G2,'lood')
zh=lambda z:25.3+(z-25.3)*1.08                   # hoogten op de torenas: foto-perspectief, top gelijk aan de laser (36,3 m)
def leispits(nm,R0,z0,R1,z1):
    zet(nm+' - kern',stapel([(R0,z0),(R1,z1)],o=o),G2,'leidonker'); a,b=ngon(R0,z0,o=o),ngon(R1,z1,o=o); rib=[]
    for i in range(8):
        p=[V(*q) for q in(a[i],a[(i+1)%8],b[(i+1)%8],b[i])]; n=(p[1]-p[0]).cross(p[3]-p[0]); n.normalize(); u=p[1]-p[0]; u.normalize(); v=n.cross(u); PV=Polygon([((q-p[0]).dot(u),(q-p[0]).dot(v)) for q in p]); bekleed((p[0],u,v,n),PV,DAKRIJ['leik'],G2); rib.append(staaf(a[i],b[i],95,95)); bin=PV.buffer(-60,join_style=2); rg_=bin.difference(bin.buffer(-min(85,R1*170),join_style=2)); lo_=pp(rg_,-42,0) if rg_.area>1 else None; mt_=App.Matrix(u.x,-n.x,v.x,p[0].x, u.y,-n.y,v.y,p[0].y, u.z,-n.z,v.z,p[0].z, 0,0,0,1); ld=globals().setdefault('LDR',{}); ld.setdefault(nm,[]).append(_tr(lo_,mt_))
    zet(nm+' - witte hoekribben',comp(rib),G2,WIT); zet(nm+' - loden lijst om de leien',comp(LDR[nm]),G2,'leidonker')
leispits('Spits onder',1.72,24.95,1.14,zh(28.25)); z0=zh(28.2)
zet('Omgang - uitkraging',stapel([(1.16,z0),(1.24,z0+.06),(1.27,z0+.2),(1.42,z0+.38),(1.68,z0+.52),(1.72,z0+.6),(1.80,z0+.64),(1.80,z0+.74),(1.6,z0+.8)],o=o),G2,WIT); zg=z0+.78
con=[]; bal=[]; bol=[]; orn=[]
for i in range(8):
    t=2*math.pi*i/8; m=App.Placement(V(o[0],o[1],0),App.Rotation(V(0,0,1),math.degrees(t))).toMatrix(); con.append(_tr(profiel([(-1150,z0*1000-60),(-1240,z0*1000-60),(-1330,z0*1000+180),(-1640,z0*1000+470),(-1640,z0*1000+540),(-1150,z0*1000+540)],-85,85),m)); con.append(_tr(box(-115,115,-1700,-1150,z0*1000+470,z0*1000+560),m)); con.append(_tr(comp([box(-85,85,-1700,-1530,zg*1000,zg*1000+800),box(-110,110,-1725,-1505,zg*1000+780,zg*1000+850)]),m)); s=draai([(75,0),(40,35),(32,75),(95,105),(105,140),(112,165),(100,185),(98,250),(70,325),(28,375),(0,395)]); s.translate(V(0,-1615,zg*1000+850)); bol.append(_tr(s,m))
    a,b=ngon(1.62,zg,o=o)[i],ngon(1.62,zg,o=o)[(i+1)%8]; Mb,Lb,_=vlak([c/1000 for c in a[:2]],[c/1000 for c in b[:2]]); P=sbox(60,120,Lb-60,690); g=[]
    for j in range(5):
        cx=Lb*(j+1)/6; cz=405.; g.append(shapely.Point(cx,cz).buffer(75) if j%2 else shapely.union_all([shapely.affinity.rotate(sbox(cx-24,cz-105,cx+24,cz+105),e) for e in(-45,45)]))
    con.append(_tr(pp(P.difference(shapely.union_all(g)),0,70),Mb*schuif(0,0,zg*1000))); con.append(_tr(box(20,Lb-20,-40,110,zg*1000+690,zg*1000+770),Mb))
zet('Omgang - balustrade',comp(con),G2,WIT); zet('Omgang - vergulde bollen',comp(bol),G2,'goud')
leispits('Spits boven',1.06,zg-.02,.13,zh(34.4)); zd=zg*1000
dkp=comp([box(-520,520,-1330,-500,zd,zd+230),box(-470,-250,-1280,-500,zd+230,zd+1060),box(250,470,-1280,-500,zd+230,zd+1060),box(-470,470,-1280,-500,zd+1060,zd+1230),rand([(0,(zd+1230)/1000),(60,(zd+1280)/1000),(110,(zd+1300)/1000),(110,(zd+1360)/1000),(0,(zd+1380)/1000)],-.47,.47,-1.28,-.55),pp(Polygon([(-600,zd+1370),(600,zd+1370),(0,zd+1660)]),-1390,-450)]); Mk=[schuif(0,o[1],0)*kwart(k) for k in range(4)]
reeks('Spits - dakkapel',dkp,Mk,G2,WIT); st_=comp([staaf((-math.cos(a)*r,-1230,zd+1850-math.sin(a)*r),(math.cos(a)*r,-1230,zd+1850+math.sin(a)*r),26,18) for a,r in((0,190),(math.pi/2,230),(math.pi/4,130),(-math.pi/4,130))]+[buis((0,-1230,zd+1600),(0,-1230,zd+1700),14)]); reeks('Spits - vergulde sterren',st_,Mk,G2,'goud'); reeks('Spits - dakkapel opening',box(-255,255,-1130,-1090,zd+230,zd+1070),Mk,G2,'zwart'); zt=zh(34.4)*1000
zet('Spits - hals',_tr(draai([(130,zt-40),(300,zt),(310,zt+90),(240,zt+130)]),schuif(*o,0)),G2,'zwart'); zet('Spits - vaas',_tr(draai([(200,zt+130),(110,zt+230),(75,zt+420),(130,zt+500),(130,zt+540)]),schuif(*o,0)),G2,WIT); zet('Spits - vergulde bol',_tr(draai([(125,zt+530),(150,zt+560),(255,zt+640),(320,zt+760),(338,zt+850),(338,zt+885),(300,zt+895),(290,zt+1000),(215,zt+1110),(90,zt+1185),(28,zt+1210),(0,zt+1290)]),schuif(*o,0)),G2,'goud'); log('toren')
# ================================================================ 3. kerkzaal [L][F]
XW=13.2; Y0,Y1=4.2,48.1; ZE=12.2; HEL=.815; XR=13.4; ZN=ZE+HEL*XR; XK=6.5; ZK=ZN-HEL*XK; YK=53.8; massa('Kerkzaal',[(-XW,Y0),(XW,Y0),(XW,Y1),(-XW,Y1)],ZE-.05,G3)
RM=bpv(1300,7650,950,0,rond=True); RP=[]                     # venster: 2,6 x 7,65 m, onderkant 3,45 m
PY=[5.1,11.1,17.15,23.2,29.2,35.2,41.2,47.25]; BY=[(a+b)/2 for a,b in zip(PY,PY[1:])]
def muur(nm,A,B,P,grp,ops=(),blind=(),klad=True):
    M_,L_,_=vlak(A,B); g=[]
    for u,z,S in ops: s_=mal(S,u*1000,z*1000); g.append(s_); GAT.setdefault(nm,[]).append(_tr(pp(s_,-100,420),M_))
    vrij=[s_.union(rol(s_)) for s_ in g]; bekleed(assen(M_),P.difference(shapely.union_all(vrij)) if g else P,RB(),grp); return M_,L_
def rol(s_):                                     # rollaag boven de boog + dorpel
    a=s_.bounds; return s_.buffer(225).intersection(sbox(a[0]-300,a[3]-950,a[2]+300,a[3]+300)).union(sbox(a[0]-120,a[1]-160,a[2]+120,a[1]))
def rollaag(S,h0=950,d=215):
    a=S.bounds; R_=S.buffer(d).difference(S.buffer(6)).intersection(sbox(a[0]-300,a[3]-h0,a[2]+300,a[3]+300)); r=[]; cz=a[3]-1650
    n=46; w0=math.radians(20)
    for i in range(n): t0,t1=[w0+(math.pi-2*w0)*j/n for j in(i,i+1)]; w=Polygon([(0,cz),(6e3*math.cos(t0),cz+6e3*math.sin(t0)),(6e3*math.cos(t1),cz+6e3*math.sin(t1))]); r.append(pp(R_.intersection(w).buffer(-4.5,join_style=2),-10-(i%3),30))
    return comp(r)
ML={}
for sd in(-1,1):
    A,B=((-XW,Y1),(-XW,Y0)) if sd<0 else ((XW,Y0),(XW,Y1)); u=(lambda y:Y1-y) if sd<0 else (lambda y:y-Y0); L_=(Y1-Y0)*1000; P=sbox(0,0,L_,ZE*1000); nm='Zijgevel '+('links' if sd<0 else 'rechts'); G=G3+'/'+nm
    ops=[(u(y),3.45,RM) for y in BY[:6]]; dr=[(u(BY[5]),0.,sbox(-550,0,550,2350)),(u(BY[3]),.9,sbox(-450,0,450,1100)),(u(BY[4]),.9,sbox(-450,0,450,1100))] if sd<0 else [(u(BY[2]),0.,sbox(-550,0,550,2350))]
    if sd<0: P=P.difference(sbox(0,0,u(PY[6]-.55)*1000,ZE*1000))                                   # laatste travee is gecementeerd [F]
    M_,_,_=vlak(A,B); g=[]
    for uu,z,S in ops+dr: s_=mal(S,uu*1000,z*1000); GAT.setdefault('Kerkzaal',[]).append(_tr(pp(s_,-100,420),M_)); g.append(s_.union(rol(s_)) if z>3 else s_)
    pil=[sbox((u(y)-.55)*1000,0,(u(y)+.55)*1000,11900) for y in PY]; bekleed(assen(M_),P.difference(shapely.union_all(g+pil)),RB(),G)
    if sd<0: zet('Zijgevel links - gecementeerde travee',_tr(box(0,u(PY[6]+.55)*1000,-14,10,0,ZE*1000),M_).fuse(_tr(box(u(PY[6]-.55)*1000-1,u(PY[6]-.55)*1000,-10,10,0,100),M_)),G,'cement')
    for i,y in enumerate(BY[:6]): (ML.setdefault('blind',[]) if (i==5 and sd<0) else ML.setdefault('ruit',[])).append(M_*schuif(u(y)*1000,0,3450))
    ML.setdefault('pil',[]); ML['pil']+=[M_*schuif(u(y)*1000,0,0) for y in PY]; ML.setdefault('deur',[]); ML['deur']+=[M_*schuif(d[0]*1000,0,0) for d in dr if d[1]==0]; ML.setdefault('klein',[]); ML['klein']+=[M_*schuif(d[0]*1000,0,900) for d in dr if d[1]>0]
    ML.setdefault('goot',[]).append((M_,L_)); ML.setdefault('hwa',[]); ML['hwa']+=[M_*schuif((u(y)+.72)*1000,0,0) for y in(PY[1],PY[4],PY[7])]
GV='3 Kerkzaal/Vensters en steunberen'; al=ML['ruit']+ML['blind']
reeks('Kerkvenster - rollaag',rollaag(RM),al,GV,'kerk0'); reeks('Kerkvenster - hardstenen dorpel',lijst([(-90,-150),(-90,-60),(200,30),(200,-150)],-1400,1400),al,GV,'hardsteen')
bl=[]
for e in(-1,1): bl+=[box(min(e*1305,e*1420),max(e*1305,e*1420),-16,60,z,z+230) for z in(300,1700,3100,4500,5900)]
reeks('Kerkvenster - natuurstenen blokjes',comp(bl),al,GV,'zandsteen')
kr_=RM.difference(RM.buffer(-65)).union(shapely.union_all([sbox(x-26,0,x+26,7700) for x in(-433,433)]+[sbox(-1300,z-26,1300,z+26) for z in(1100,2200,3300,4400,5500,6700)])).intersection(RM); reeks('Kerkvenster - ijzeren raam',pp(kr_,235,285),ML['ruit'],GV,'ijzer'); reeks('Kerkvenster - glas',pp(RM.buffer(-10),255,262),ML['ruit'],GV,'glas'); reeks('Kerkvenster - dichtgezet',pp(RM,120,300),ML['blind'],GV,'blind')
BUF0=BUF; BUF={}                                  # steunbeer een keer bekleden
bekleed((V(0,-350,0),V(1,0,0),V(0,0,1),V(0,-1,0)),sbox(-550,0,550,11900),RB(),'x')
for e in(-1,1): bekleed((V(e*550,-350 if e>0 else 0,0),V(0,e,0),V(0,0,1),V(e,0,0)),sbox(0,0,350,11900),RB(),'x')
bb,BUF=BUF,BUF0; MPi=ML['pil']; reeks('Steunbeer - kern',box(-550,550,-350,0,0,11900),MPi,GV,'bakvoeg')
for (_,kl),l in bb.items(): mesh('Steunbeer - %s'%kl,np.concatenate(l).reshape(-1,3,3),GV,kl,MPi)
reeks('Steunbeer - dekplaat',lijst([(-430,11900),(-430,11960),(0,12180),(0,11900)],-620,620),MPi,GV,'hardsteen')
reeks('Zijdeur',comp([box(-550,550,120,180,0,2350).cut([box(a,b,110,135,c,d) for a,b in((-440,-60),(60,440)) for c,d in((250,1000),(1200,2150))]),box(-4,4,112,185,0,2350)]),ML['deur'],GV,'deurgroen'); reeks('Keldervenster - kozijn',comp([box(-450,450,150,220,0,1100).cut(box(-390,390,100,300,60,1040)),box(-20,20,160,210,0,1100)]),ML['klein'],GV,'gwit'); reeks('Keldervenster - glas',box(-440,440,185,191,10,1090),ML['klein'],GV,'glas')
zet('Goten kerkzaal',comp([_tr(lijst([(-190,12180),(-240,12250),(-240,12370),(-215,12370),(-200,12270),(0,12270),(0,12100),(-60,12100)],-190,l+190),m) for m,l in ML['goot']]+[lijst([(Y0*1000+a,b) for a,b in((-190,12180),(-240,12250),(-240,12370),(-215,12370),(-200,12270),(0,12270),(0,12100),(-60,12100))],e0,e1) for e0,e1 in((-13380,-6900),(6900,13380))]),G5+'/Goten','lood'); reeks('Regenpijp',comp([buis((0,-75,100),(0,-75,12250),50)]+[box(-62,62,-135,0,z,z+40) for z in(1500,4500,7500,10500)]),ML['hwa'],G5+'/Goten','lood')
Mv,Lv,_=vlak((-XW,Y0),(XW,Y0)); bekleed(assen(Mv),shapely.union_all([sbox(0,0,(XW-W2)*1000,ZE*1000),sbox((XW+W2)*1000,0,2*XW*1000,ZE*1000)]),RB(),G3+'/Voorzijde')
Mr,Lr,_=vlak((XW,Y1),(-XW,Y1)); hoek=[Polygon([(0,0),((XW-XK)*1000,0),((XW-XK)*1000,ZK*1000),(0,(ZN-HEL*XW)*1000)]),Polygon([(2*XW*1000,0),((XW+XK)*1000,0),((XW+XK)*1000,ZK*1000),(2*XW*1000,(ZN-HEL*XW)*1000)])]
zet('Achtergevel kerkzaal - kern',_tr(comp([pp(h.intersection(sbox(0,12000,3e4,3e4)),-6,250) for h in hoek]),Mr),G3+'/Achterzijde','bakvoeg'); bekleed(assen(Mr),shapely.union_all(hoek).intersection(sbox(0,0,3e4,12000)),RB(),G3+'/Achterzijde'); bekleed(assen(Mr*schuif(0,-6,0)),shapely.union_all(hoek).intersection(sbox(0,12000,3e4,3e4)),RB(),G3+'/Achterzijde')
# wangen naast het middenschip aan de voorzijde
for e in(-1,1):
    A,B=((-XK,11.3),(-XK,5.2)) if e<0 else ((XK,5.2),(XK,11.3)); m_,l_,_=vlak(A,B); zz=lambda y:(ZE+HEL*(y-4.0))*1000; ha=Polygon([((11.3-y)*1000 if e<0 else (y-5.2)*1000,z) for y,z in((5.2,zz(5.2)),(5.2,ZK*1000),(10.9,ZK*1000))]); zet('Wang middenschip %s'%('links' if e<0 else 'rechts'),_tr(pp(ha,-8,60),m_),G3+'/Voorzijde','bakvoeg'); bekleed(assen(m_*schuif(0,-8,0)),ha,RB(),G3+'/Voorzijde')
    zet('Wang middenschip %s - goot'%('links' if e<0 else 'rechts'),_tr(box((.35 if e<0 else -.1)*1000,(6.2 if e<0 else 5.75)*1000,-260,10,ZK*1000-90,ZK*1000+90),m_),G5+'/Goten','loodwit')
# ================================================================ 4. koor [L][F]
RA=6.53; na=22; boog_=[(-RA*math.cos(math.pi*i/na),YK+RA*math.sin(math.pi*i/na)) for i in range(na+1)]; KP=[(-RA,Y1-.5)]+boog_[::1]+[(RA,Y1-.5)]; massa('Koor',KP[::-1],ZK,G4)
BLK=bpv(1300,7650,950,0,rond=True)
for i in range(na): bekleed(assen(vlak(boog_[i+1],boog_[i])[0]),sbox(0,0,vlak(boog_[i+1],boog_[i])[1],ZK*1000),RB(),G4)
MB=[]
for e in(-1,1):
    A,B=((-RA,YK),(-RA,Y1)) if e<0 else ((RA,Y1),(RA,YK)); m_,l_,_=vlak(A,B); s_=mal(BLK,l_/2,8300); GAT.setdefault('Koor',[]).append(_tr(pp(s_,-100,350),m_)); bekleed(assen(m_),sbox(0,0,l_,ZK*1000).difference(s_.union(rol(s_))),RB(),G4); MB.append(m_*schuif(l_/2,0,8300))
reeks('Koorvenster - dichtgezet',pp(BLK,22,300),MB,G4,'blind'); reeks('Koorvenster - rollaag',rollaag(BLK),MB,G4,'kerk1'); reeks('Koorvenster - dorpel',lijst([(-90,-150),(-90,-60),(200,30),(200,-150)],-1400,1400),MB,G4,'hardsteen')
def koorring(d0,d1,z0,z1,kl,nm):
    P0=Polygon(boog_+[(RA,Y1+.02),(-RA,Y1+.02)]); r=P0.buffer(d1,quad_segs=8,join_style=2).difference(P0.buffer(d0,join_style=2)).intersection(sbox(-20,Y1+.02,20,90)); s=[]
    for g in getattr(r,'geoms',[r]): s.append(Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(z1-z0)*1000)))
    zet(nm,comp(s),G4 if 'goot' not in nm else G5+'/Goten',kl)
koorring(-.02,.12,17.35,17.6,'hardsteen','Koor - lijst onder de goot'); koorring(-.02,.33,ZK-.16,ZK+.03,'loodwit','Koor - goot'); koorring(-.02,.09,0,.7,'plint','Koor - plint')
ma=vlak(boog_[9],boog_[8])[0]; zet('Koor - regenpijp',_tr(comp([buis((400,-85,50),(400,-85,17500),55)]+[box(335,465,-150,0,z,z+45) for z in(2000,5500,9000,12500,16000)]),ma),G5+'/Goten','lood')
# ================================================================ 5. daken [L]
dakunie('Dak kerk',[([(-XR,4.0),(XR,4.0),(XR,48.08),(-XR,48.08)],[(-XR,0,ZE,HEL,0),(XR,0,ZE,-HEL,0),(0,4.0,ZE,0,HEL)]),([(-XK,5.2),(XK,5.2),(XK,YK),(-XK,YK)],[(-XK,0,ZK,HEL,0),(XK,0,ZK,-HEL,0),(0,5.2,ZK,0,.86)])],12.18,'leer',G5+'/Dakvlakken')
n=36; RQ=XK+.02; kg=[]
for i in range(n): a,b=[(-RQ*math.cos(math.pi*j/n)*1000,(YK+RQ*math.sin(math.pi*j/n))*1000) for j in(i,i+1)]; kg.append(((a[0],a[1],ZK*1000),(0,YK*1000,ZN*1000),(b[0],b[1],ZK*1000)))
kd=[(b,a,c) if False else (c,b,a) for a,b,c in kg]; ap=[(-RQ*1000,YK*1000,ZK*1000)]
zet('Koordak - kegel',veelvlak([[k[0] for k in kg]+[kg[-1][2]]]+[[kg[-1][2],(0,YK*1000,ZN*1000),kg[0][0]]]+[list(k)[::-1] for k in kg]),G5+'/Dakvlakken','leer1')
yn=5.2+(ZN-ZK)/.86; nk=[((0,yn,ZN),(0,YK,ZN)),((-XK,5.2,ZK),(0,yn,ZN)),((XK,5.2,ZK),(0,yn,ZN))]+[((e*XR,4.0,ZE),(e*XK,4.0+XR-XK,ZK)) for e in(-1,1)]; zet('Dak - noklood',comp([buis(mm(a),mm(b),70) for a,b in nk]+[Part.makeSphere(160,V(0,YK*1000,ZN*1000))]),G5+'/Dakvlakken','lood')
al_=math.degrees(math.atan(HEL)); PX=[(754.6,1294.9),(805.8,1258.6),(851.4,1223.4)]; luik=comp([box(-1350,1350,-1050,1050,-60,260).cut(box(-1270,1270,-970,970,150,300))]+[box(x-55,x+55,-1000,1000,175,235) for x in range(-1200,1201,200)]); ML_=[]
for px,py in PX:
    x_,y_=[float(c) for c in LK.lok(78470+px/20,390090-py/20)]; x_=abs(x_)
    for e in(-1,1): ML_.append(App.Placement(V(e*x_*1000,y_*1000,(ZN-HEL*x_)*1000),App.Rotation(V(0,1,0),e*al_)).toMatrix())
reeks('Rookluik',luik,ML_,G5+'/Rookluiken','staal'); print('rookluiken',[(round(m.A14/1000,1),round(m.A24/1000,1)) for m in ML_])
zet('Dakraam',_tr(comp([box(-600,600,-330,330,-30,110)]),App.Placement(V(-11800,10500,(ZN-HEL*11.8)*1000),App.Rotation(V(0,1,0),-al_)).toMatrix()),G5+'/Dakvlakken','loodwit'); log('daken')
# ================================================================ 6. bijgebouwen [L]
def bij(nm,x0,x1,y0,y1,zg,zn,ops=()):
    massa(nm,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],zg,G6); xm=(x0+x1)/2; h=(zn-zg)/(x1-xm)
    dakunie(nm+' - dak',[([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],[(x0-.1,0,zg,h,0),(x1+.1,0,zg,-h,0)])],zg-.02,'leer',G6)
    m_,l_,_=vlak((x1,y1),(x0,y1)); PG=Polygon([(0,0),(l_,0),(l_,zg*1000),(l_/2,zn*1000),(0,zg*1000)]); g=[]
    for u,z,w,hh in ops: s_=sbox((u-w/2)*1000,z*1000,(u+w/2)*1000,(z+hh)*1000); g.append(s_); GAT.setdefault(nm,[]).append(_tr(pp(s_,-100,300),m_))
    bekleed(assen(m_*schuif(0,0,0)),PG.difference(shapely.union_all(g)) if g else PG,RB(),G6); zet(nm+' - dakrand',_tr(comp([staaf((-60,-40,zg*1000),(l_/2,-40,zn*1000+30),110,60),staaf((l_+60,-40,zg*1000),(l_/2,-40,zn*1000+30),110,60)]),m_),G6,'loodwit'); return m_
m_=bij('Sacristie links',-11.75,-6.35,48.1,58.1,5.5,6.75,[(1.6,1.1,1.0,1.7),(3.8,1.1,1.0,1.7)]); MR=[m_*schuif(u*1000,0,1100) for u in(1.6,3.8)]
bekleed(assen(vlak((-11.75,58.1),(-11.75,48.1))[0]),sbox(0,0,1e4,5500),RB(),G6)
m_=bij('Bijgebouw rechts',6.35,12.05,48.1,60.05,5.35,6.8,[(1.7,1.1,1.0,1.7),(4.0,0,1.1,2.4)]); MR.append(m_*schuif(1700,0,1100)); md=m_*schuif(4000,0,0); bekleed(assen(vlak((6.35,60.05),(6.35,54.5))[0]),sbox(0,0,5550,5350),RB(),G6); bekleed(assen(vlak((12.05,48.1),(12.05,60.05))[0]),sbox(0,0,11950,5350),RB(),G6)
reeks('Raam bijgebouw - kozijn',comp([box(-500,500,90,160,0,1700).cut(box(-430,430,0,300,70,1630)),box(-430,430,100,150,1080,1130),box(-20,20,105,145,60,1640),lijst([(-60,-80),(-60,-20),(90,10),(90,-80)],-560,560)]),MR,G6,WIT); reeks('Raam bijgebouw - glas',box(-440,440,120,126,60,1640),MR,G6,'glas'); zet('Bijgebouw rechts - deur',_tr(box(-550,550,100,160,0,2400).cut(box(-400,400,90,115,250,2200)),md),G6,'deurgroen')
for e,nm in((-1,'links'),(1,'rechts')):          # lage aanbouwen naast de voorgevel
    a,b=sorted((e*6.9,e*11.9)); massa('Aanbouw '+nm,[(a,.3),(b,.3),(b,4.2),(a,4.2)],7.6,G6); m1,l1,_=vlak((a,.3),(b,.3)); bekleed(assen(m1),sbox(0,0,l1,7600),RB(),G6); A,B=((b,.3),(b,4.2)) if e>0 else ((a,4.2),(a,.3)); m2,l2,_=vlak(A,B); zy=lambda y:7600+(y-.3)*430; Ph=Polygon([(0,0),(l2,0),(l2,zy(4.2 if e>0 else .3)),(0,zy(.3 if e>0 else 4.2))]); bekleed(assen(m2),Ph,RB(),G6)
    p=[(a,.2,7.56),(b,.2,7.56),(b,4.2,9.28),(a,4.2,9.28)]; zet('Aanbouw %s - dak'%nm,veelvlak([[mm(q) for q in((a,.3,7.55),(a,4.2,7.55),(b,4.2,7.55),(b,.3,7.55))],[mm(q) for q in((a,.3,7.6),(b,.3,7.6),(b,4.2,9.28),(a,4.2,9.28))],[mm(q) for q in((a,.3,7.55),(b,.3,7.55),(b,.3,7.6),(a,.3,7.6))],[mm(q) for q in((b,4.2,7.55),(a,4.2,7.55),(a,4.2,9.28),(b,4.2,9.28))],[mm(q) for q in((a,4.2,7.55),(a,.3,7.55),(a,.3,7.6),(a,4.2,9.28))],[mm(q) for q in((b,.3,7.55),(b,4.2,7.55),(b,4.2,9.28),(b,.3,7.6))]]),G6,'leidonker'); dakvlak([(a,.2,7.56),(b,.2,7.56),(b,4.2,9.28),(a,4.2,9.28)],'lei',G6); zet('Aanbouw %s - goot'%nm,bx(a,b,.08,.24,7.45,7.6),G6,'lood')
for nm,(g,l) in MAS.items(): s=fuse(l); c=GAT.get(nm,[]); zet(nm+' - massa',s.cut(c) if c else s,g,'bakvoeg')
# ================================================================ 7. voorplein [L][F]: steeg tussen de buurpanden, 7 lage treden
ST=Polygon([(-2.25,-20),(-3.75,-8.05),(-6.8,-8.35),(-7.85,-8.45),(-7.05,-7.3),(-7.3,-.2),(-6.95,.02),(6.95,.02),(7.4,-1.4),(7.35,-6.1),(6.3,-6.2),(3.95,-7.6),(4.25,-9.5),(5.9,-20)]).buffer(0); NT=7; YT=-7.4; TR=1.25; HT_=.125
def plaat(P,z0,z1): return comp([prisma([(x*1000,y*1000) for x,y in list(g.exterior.coords)[:-1]],z0*1000,z1*1000) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.01])
zet('Bordes - klinkers',plaat(ST.intersection(sbox(-20,YT,20,1)),-1.3,0),G7,'klinker'); tr=[];kl=[]
for i in range(NT): y1=YT-i*TR; y0=y1-TR; z=-HT_*(i+1); kl.append(plaat(ST.intersection(sbox(-20,y0-.0,20,y1-.32 if False else y1)),-1.35,z)); tr.append(plaat(ST.intersection(sbox(-20,y1-.012,20,y1+.30)),z-.02,z+HT_+.012))
zet('Trap - bestrate treden',comp(kl),G7,'klinker'); zet('Trap - hardstenen banden',comp(tr),G7,'trede'); yb=YT-NT*TR; zb=-HT_*NT
def helling(x0,x1,y0,z0,y1,z1): return profiel([(y0*1000,z0*1000),(y1*1000,z1*1000),(y1*1000,z1*1000-300),(y0*1000,z0*1000-300)],x0*1000,x1*1000)
zet('Grote Markt - bestrating',comp([helling(-2.6,6.3,-20,zb-.10,yb,zb),helling(-26,30,-52,-1.62,-20,zb-.10)]),G7,'klinker')
lan=comp([buis((0,0,0),(0,-620,60),17),buis((0,0,-350),(0,-520,30),12),box(-60,60,-20,0,-450,150),Part.makeCone(45,130,330,V(0,-620,110)).cut(Part.makeCone(35,120,330,V(0,-620,110))).common(comp([box(-300,300,-627,-613,0,900),box(-7,7,-900,-300,0,900)])),Part.makeCone(165,40,150,V(0,-620,440)),Part.makeCone(30,8,90,V(0,-620,590)),Part.makeCone(30,48,40,V(0,-620,75))]); LM=[]
for (A,B,us) in(((-2.25,-20),(-3.75,-8.05),(5.5,11.2)),((4.25,-9.5),(5.9,-20),(1.0,6.4))): m_,l_,_=vlak(B,A) if False else vlak(A,B); nx=-m_.A12; LM+=[(m_ if (nx>0)==(A[0]<0) else vlak(B,A)[0])*schuif((u if (nx>0)==(A[0]<0) else l_/1000-u)*1000,0,3400) for u in us]
reeks('Wandlantaarn steeg',lan,LM,G7,'lantgroen'); reeks('Wandlantaarn steeg - glas',Part.makeCone(36,118,322,V(0,-620,112)),LM,G7,'lamp')
zet('Grote Markt - natuurstenen paaltjes',comp([_tr(draai([(150,0),(150,60),(120,80),(105,700),(125,740),(125,790),(95,850),(0,880)]),schuif(x,-21600,-1020)) for x in(-900,3300)]),G7,'hardsteen')
exec(compile(open(ROOT+'/scripts/buurpanden.py').read(),'buurpanden.py','exec'))
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate(l); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD)
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()
