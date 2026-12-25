"""De twee huizen aan weerszijden van de steeg (aankleding). Omtrek en dak: 3DBAG (CC BY 4.0). Gevelindeling: foto's van 2010 en 2023, ca. 0,15 m. Wordt met exec ingelezen door bouw_de_maagd.py."""
_B=np.load(ROOT+'/scripts/lokaal/buurt_front.npz'); BL='8 Buurpanden/Links'; BR='8 Buurpanden/Rechts'
def bag(n,muur,dak,groep,naam,buiten):
    """muren en daken van een 3DBAG-pand: kern plus losse stenen, leien of pannen; buiten(n) = zichtbare muur"""
    T_=_B['t'][_B['i']==n].astype(float)*1000; vl={}
    mesh(naam+' - kern',T_,groep,'bakvoeg')
    for q in T_:
        c=np.cross(q[1]-q[0],q[2]-q[0]); L=np.linalg.norm(c)
        if L<2e4: continue
        c/=L; vl.setdefault((tuple(np.round(c*25)),round(float(c@q[0])/60)),[]).append((q,c,L))
    for l in vl.values():
        c=sum(a*L for _,a,L in l); c/=np.linalg.norm(c); steil=abs(c[2])<.05
        if steil and not buiten(c) or c[2]<-.1: continue
        plat=c[2]>.97; u=np.cross([0,0,1.],c) if not plat else np.array([1.,0,0]); u/=np.linalg.norm(u); v=np.cross(c,u); o=l[0][0][0].copy()
        if steil: o=o+v*(-2000-o[2])
        P=shapely.union_all([Polygon([((p-o)@u,(p-o)@v) for p in q]).buffer(1.5,join_style=2) for q,_,_ in l])
        if P.area<3e5 or plat: continue
        if not steil: b=P.bounds; o=o+u*b[0]+v*b[1]; P=shapely.affinity.translate(P,-b[0],-b[1])
        bekleed((V(*o),V(*u),V(*v),V(*c)),P,[(i*68.,(i+1)*68.,muur) for i in range(200)] if steil else DAKRIJ[dak],groep)
def raam(x0,z0,x1,z1,kol=(),rij=(),y=-60,b=75,r=30):
    """kozijn met roeden; kol en rij als deel van breedte en hoogte"""
    P=sbox(x0,z0,x1,z1); k=[P.difference(P.buffer(-b,join_style=2))]+[sbox(x0+(x1-x0)*a-r,z0,x0+(x1-x0)*a+r,z1) for a in kol]+[sbox(x0,z0+(z1-z0)*a-r,x1,z0+(z1-z0)*a+r) for a in rij]
    return pp(shapely.union_all(k).intersection(P),y-30,y+40),box(x0+10,x1-10,y,y+8,z0+10,z1-10)
def voorgevel(naam,A,B,z0,z1,gat,rij,groep,voeg='bakvoeg'):
    M,L,_=vlak(A,B); P=sbox(0,z0,L,z1).difference(shapely.union_all([sbox(*g) for g in gat])); zet(naam+' - voorgevel kern',_tr(pp(P,-120,300),M),groep,voeg); D_=M*schuif(0,-120,0)
    bekleed(assen(D_),P,rij,groep)
    for e in(0,1): N_=M*(App.Matrix(0,1,0,0, -1,0,0,0, 0,0,1,0, 0,0,0,1) if e==0 else App.Matrix(0,-1,0,L, 1,0,0,0, 0,0,1,0, 0,0,0,1)); bekleed(assen(N_),sbox(-300,z0,120,z1) if e==0 else sbox(-120,z0,300,z1),rij,groep)
    def z(nm,l,kl): zet(naam+' - '+nm,_tr(comp(l),M),groep,kl)
    return z,L
def lat(pr,x0,x1,y=-120): return lijst([(a+y,b) for a,b in pr],x0,x1)
RIJ=lambda s:[(i*68.-2000,(i+1)*68.-2000,s) for i in range(220)]
# ---------------------------------------------------------------- links: bakstenen winkelhuis met natuurstenen banden (eind 19e eeuw)
bag(281,'bakr','leik',BL,'Buurpand links',lambda c:c[0]>.6); C3=(1150,3275,5400)
W=[(x-480,5300,x+480,7900) for x in C3]; g=W+[(1750,-300,5300,2620),(1750,2700,5300,3500),(250,-1300,1250,2500)]; z,L=voorgevel('Buurpand links',(-8.34,-24.70),(-1.85,-23.79),-1.5,9.35*1000,g,RIJ('rood'),BL)
vrij=lambda a,b,ex:[(p,q) for p,q in zip([0]+[e[1] for e in ex],[e[0] for e in ex]+[L]) if q-p>60]
st=[]; bw=[(x-480,x+480) for x in C3]
for h in(5560,6060,6560,7060,7560): st+=[box(p-(0 if p>1 else 14),q+(14 if q>L-1 else 0),-136,-90,h,h+150) for p,q in vrij(0,0,bw)]
for h in(-250,350,950,1550,2150,2750,3350): st+=[box(5420,L+14,-136,-90,h,h+150),box(1290,1700,-136,-90,h,h+150)]
z('stenen banden',st,'bandsteen')
z('stenen lijsten',[lat([(0,a),(-e*.5,a+25),(-e,a+70),(-e,b-20),(0,b)],-e*.6,L+e*.6) for a,b,e in((5140,5300,110),(4480,4640,90),(4180,4480,30),(3640,3800,120),(8400,8520,60),(-1500,-650,50))]+[box(x-90,x+90,-230,-120,4150,4480) for x in(1450,1750,5450,6300)],'bandsteen')
z('balkonveld',[box(0,L,-128,-100,4640,5140)],'bandsteen'); hk=[]
for x in C3:
    P=sbox(x-520,4690,x+520,5090); r=[P.difference(P.buffer(-35,join_style=2))]
    for i in range(5): cx=x-416+208*i; r+=[shapely.affinity.rotate(sbox(cx-12,4640,cx+12,5140),a,origin=(cx,4890)) for a in(-46,46)]+[shapely.Point(cx,4890).buffer(75).difference(shapely.Point(cx,4890).buffer(50))]
    hk.append(pp(shapely.union_all(r).intersection(P),-165,-128))
z('gietijzeren hekjes',hk,'ijzer'); z('diamantkoppen',[veelvlak([[(x-a,-120,h-a),(x+a,-120,h-a),(x+a,-120,h+a),(x-a,-120,h+a)][::-1]]+[[p,q,(x,-200,h)] for p,q in(((x-a,-120,h-a),(x+a,-120,h-a)),((x+a,-120,h-a),(x+a,-120,h+a)),((x+a,-120,h+a),(x-a,-120,h+a)),((x-a,-120,h+a),(x-a,-120,h-a)))]) for a in(95,) for h in(8080,) for x in(2090,2330,4220,4460,6200)]+[box(x-130,x+130,-160,-120,4780,5000) for x in(2210,4340,6250)],'bandsteen')
z('raamlateien',[box(x-620,x+620,-170,-60,7900,8180) for x in C3]+[pp(shapely.Point(0,0).buffer(1).union(Polygon([(x-560,8180),(x+560,8180),(x+430,8330),(x-430,8330)])),-150,-60) for x in C3],'bandsteen')
k=[raam(*w,kol=(.5,),rij=(.7,)) for w in W]; z('ramen kozijn',[a for a,_ in k],'gwit'); z('ramen glas',[b for _,b in k],'glaslicht')
a,b=raam(1750,-300,5300,2620,kol=(.5,),b=90); c,d=raam(1750,2700,5300,3500,kol=(.12,.31,.5,.69,.88),rij=(.33,.66),b=60,r=18); z('winkelpui kozijn',[a,c,box(1700,5350,-200,-120,-420,-300),lat([(0,3500),(-60,3520),(-110,3590),(-110,3640),(0,3650)],1650,5400)],'gwit'); z('winkelpui glas',[b,d],'glas')
z('deur',[box(250,1250,-80,-30,-1300,1500).cut([box(330,1170,-90,-60,-300,1400)]),box(250,1250,-85,-20,1500,1580)],'deurgroen'); z('deur bovenlicht',[box(260,1240,-60,-50,1580,2490),box(330,1170,-66,-58,-300,1400)],'glas')
z('fries',[box(0,L,-150,-100,8520,8600)]+[box(x-60,x+60,-300,-120,8980,9200) for x in np.arange(150,L,290)]+[lat([(0,8620),(-90,8650),(-130,8800),(-330,9060),(-330,9200),(0,9200)],x-e-75,x-e+75) for x in(170,2210,4340,L-20) for e in(0,170) if x-e>0],'creme'); z('fries baksteen',[box(p,q,-140,-110,8620,8960) for p,q in((300,1900),(2400,4050),(4500,6300))],'rood1')
z('daklijst',[lat([(0,9200),(-330,9200),(-360,9260),(-430,9300),(-430,9420),(-400,9440),(0,9440)],-200,L+230)],'gwit'); M1,_,_=vlak((-8.34,-24.70),(-1.85,-23.79))
dx=3275; kap=pp(Polygon([(dx-800,11250),(dx+800,11250),(dx+800,11350),(dx,11720),(dx-800,11350)]),-100,900); a,b=raam(dx-430,9750,dx+430,11050,kol=(.5,),rij=(.62,),y=40,b=60)
z('dakkapel',[box(dx-640,dx-430,-30,1500,9440,11050),box(dx+430,dx+640,-30,1500,9440,11050),box(dx-430,dx+430,-10,60,9440,9750),box(dx-700,dx+700,-60,1500,11050,11250),kap,a]+[draai([(0,9560),(95,9560),(95,9640),(70,9680),(70,10880),(100,10940),(100,11050),(0,11050)]).translated(V(dx+e*535,-60,0)) for e in(-1,1)],'gwit'); z('dakkapel glas',[b],'glaslicht'); z('dakkapel dak',[pp(Polygon([(dx-840,11340),(dx,11730),(dx+840,11340),(dx+840,11390),(dx,11790),(dx-840,11390)]),-130,1500)],'lood')
z('schoorsteenpijp',[buis((4300,2600,10500),(4300,2600,12900),110),buis((4300,2600,12650),(4300,2600,12720),170),buis((4300,2600,12850),(4300,2600,12960),200)],'ijzer')
# steegzijde links
Ms,Ls,_=vlak((-1.85,-23.79),(-3.17,-12.91)); s=lambda nm,l,kl,M=Ms,g=BL,n='Buurpand links': zet(n+' - '+nm,_tr(comp(l),M),g,kl)
s('steegzijde goot',[lijst([(-20,9450),(-200,9500),(-210,9640),(-180,9640),(-160,9540),(-20,9540)],-100,Ls+100)],'loodwit'); s('steegzijde regenpijp',[buis((Ls-500,-75,-1200),(Ls-500,-75,9480),50)]+[box(Ls-565,Ls-435,-140,0,h,h+40) for h in(500,3500,6500)],'zink')
def kast(x): return [box(x,x+950,-110,0,150,2150).cut(box(x+70,x+880,-120,-70,220,2080))],[box(x+70,x+880,-85,-78,220,2080)]
kk=[kast(x) for x in(2300,3400,4500)]; s('affichekasten',[q for a,_ in kk for q in a],'ijzer'); s('affiches',[q for _,b in kk for q in b],'affiche'); s('steegzijde plint',[box(0,Ls,-35,0,-1500,-500)],'bandsteen')
# ---------------------------------------------------------------- rechts: wit huis met crème kozijnen (18e eeuw)
bag(370,'zijb','panr',BR,'Buurpand rechts',lambda c:c[0]<-.3 or c[1]>.7)
W1=[(430,-680,1650,2460),(3330,-680,4480,2460)]; W2_=[(620,3620,1860,5780),(2760,3620,4000,5780)]; W3=[(620,6500,1860,7200),(2760,6500,4000,7200)]; DD=(2030,-1350,3080,2340)
z,L=voorgevel('Buurpand rechts',(6.24,-22.28),(11.01,-21.53),-1.6,7980,W1+W2_+W3+[DD],RIJ('witb'),BR,'witb1')
ks=[raam(*w,kol=(.5,),rij=(.27,.52,.76)) for w in W1]+[raam(*w,kol=(1/2.,),rij=(.36,.68)) for w in W2_]+[raam(*w,kol=(.5,)) for w in W3]; z('ramen kozijn',[a for a,_ in ks],'gwit'); z('ramen glas',[b for _,b in ks],'glas')
om=[]
for w in W1+W2_+W3: P=sbox(*w); om+=[pp(P.buffer(110,join_style=2).difference(P),-150,-60),box(w[0]-160,w[2]+160,-205,-100,w[1]-120,w[1]-10)]
z('omlijstingen',om+[box(DD[0]-230,DD[0],-190,-60,-1400,2700),box(DD[2],DD[2]+230,-190,-60,-1400,2700),box(DD[0]-230,DD[2]+230,-190,-60,2340,2760),box(DD[0]-270,DD[0]+20,-215,-60,2560,2640),box(DD[2]-20,DD[2]+270,-215,-60,2560,2640)],'creme')
z('deurlijst',[lat([(0,2760),(-90,2780),(-160,2880),(-330,2960),(-330,3040),(-300,3060),(0,3090)],DD[0]-330,DD[2]+330)],'grijssteen'); z('kroonlijst',[lat([(0,7250),(-25,7260),(-25,7560),(-70,7590),(-90,7700),(-250,7800),(-260,7900),(0,7910)],-40,L+40)],'creme'); z('goot',[lat([(-60,7900),(-330,7900),(-350,8020),(-310,8020),(-290,7950),(-60,7950)],-120,L+120)],'loodwit')
z('deur',[box(DD[0]+20,DD[2]-20,-60,-10,-1330,1350).cut([box(DD[0]+20+a,DD[0]+20+a+370,-70,-45,b,c) for a in(90,550) for b,c in((-1150,-500),(-380,150),(270,1200))]),box(DD[0]+490,DD[0]+520,-70,-55,-1330,1350)],'deurblauwz'); z('deur bovenlicht',[box(DD[0],DD[2],-55,-48,1420,2340)],'glas')
cx=(DD[0]+DD[2])/2; z('deur bovenlicht hekwerk',[pp(shapely.union_all([shapely.Point(cx+a,1880+b).buffer(q).difference(shapely.Point(cx+a,1880+b).buffer(q-22)) for a,b,q in((0,0,190),(0,300,95),(0,-300,95),(-320,0,120),(320,0,120),(-340,310,80),(340,310,80),(-340,-310,80),(340,-310,80))]),-85,-65)],'goud'); z('deur kalf en knop',[box(DD[0],DD[2],-100,-20,1350,1420),box(DD[0],DD[2],-160,0,-1420,-1330)],'hardsteen')
z('plint',[box(-14,DD[0]-230,-150,-110,-1600,-900),box(DD[2]+230,L+14,-150,-110,-1600,-900)],'hardsteen')
Mr2,Lr2,_=vlak((4.51,-10.84),(6.24,-22.28)); s('steegzijde wit pleisterwerk',[pp(Polygon([(0,-1500),(Lr2,-1500),(Lr2,1150),(Lr2-2500,1250),(0,2000)]),-32,0)],'gwit',Mr2,BR,'Buurpand rechts'); s('steegzijde zwarte plint',[pp(Polygon([(0,-1500),(Lr2,-1500),(Lr2,-450),(0,150)]),-45,0)],'plint',Mr2,BR,'Buurpand rechts')
kk=[kast(x) for x in(Lr2-3600,Lr2-2450)]; s('affichekasten',[q.translated(V(0,-32,-350)) for a,_ in kk for q in a],'ijzer',Mr2,BR,'Buurpand rechts'); s('affiches',[q.translated(V(0,-32,-350)) for _,b in kk for q in b],'affiche',Mr2,BR,'Buurpand rechts'); s('steegzijde goot',[lijst([(-10,6640),(-170,6690),(-180,6830),(-150,6830),(-130,6740),(-10,6740)],-60,Lr2+60)],'loodwit',Mr2,BR,'Buurpand rechts')
Mq,Lq,_=vlak((3.94,-7.60),(4.41,-10.55)); s('muur bij de trap',[box(0,Lq,-32,0,-1300,2780),box(-20,Lq+20,-70,30,2780,2850)],'gwit',Mq,BR,'Buurpand rechts'); s('muur bij de trap - plint',[box(0,Lq,-45,0,-1300,200)],'plint',Mq,BR,'Buurpand rechts')
log('buurpanden')
