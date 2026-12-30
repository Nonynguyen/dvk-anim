import json,numpy as np
D={}
def F(f,butt,head,blade,dep,cf,gR,gL,pel,ch,dRA,dLA,dRL,dLL,dT,plant,note,conf=None,**L):
    b=np.array(blade,float);n=np.hypot(*b);b=(b/n).round(2).tolist() if n else [0,0]
    e={k:[list(p) for p in v] for k,v in L.items()}
    e.update(axe=dict(butt=list(butt),head=list(head),blade=b,depth=dep,conf=cf),grip=dict(R=gR,L=gL),yaw=dict(pelvis=pel,chest=ch),depth=dict(RA=dRA,LA=dLA,RL=dRL,LL=dLL,T=dT),plant=plant,conf={**dict(RA=.8,LA=.8,RL=.8,LL=.8,T=.7),**(conf or {})},note=note);D[str(f)]=e
hid76='R hand hidden behind hood/shoulder; R elbow placed on the visible band and spike, wrist on the shaft line near the butt. L palm cradles shaft with open fingers.'
lo=dict(RA=.45)
F(76,(945,430),(430,710),(.48,.88),.3,.9,.17,.79,-75,-105,[-.2,-.2],[.2,-.1],[-.2,0],[.1,-.1],.2,'RL',hid76,lo,RA=[(825,405),(903,405),(862,472)])
F(77,(945,435),(425,705),(.48,.88),.3,.85,.17,.79,-75,-103,[-.2,-.2],[.2,-.1],[-.2,0],[.1,-.1],.2,'RL',hid76,lo,RA=[(828,408),(905,402),(864,473)])
F(78,(945,443),(430,705),(.48,.88),.3,.9,.17,.79,-75,-100,[-.2,-.1],[.2,-.1],[-.2,0],[.1,-.1],.2,'RL',hid76,lo,RA=[(828,410),(908,402),(862,478)])
F(79,(925,440),(422,707),(.48,.88),.25,.8,.17,.78,-72,-97,[-.1,-.1],[.2,-.1],[-.2,0],[.1,-.1],.2,'RL',hid76,lo,RA=[(835,418),(905,415),(845,480)],T=[(765,440),(822,475),(843,644)])
F(80,(882,437),(415,703),(.45,.89),.1,.75,.17,.76,-70,-90,[0,.1],[.2,-.1],[-.1,0],[.1,-.1],.2,'RL','Butt and R hand hidden behind the hood: butt extrapolated along visible shaft with length between 79 and 82.',dict(RA=.4),RA=[(838,422),(890,425),(808,472)],T=[(770,450),(828,482),(836,631)])
F(82,(793,405),(397,705),(.4,.92),-.35,.95,.18,.62,-60,-45,[.3,.3],[.2,.1],[0,0],[.2,-.2],.3,'RL','Butt disc visible, so butt end nearer camera from here.')
F(83,(765,390),(398,705),(.4,.92),-.4,.95,.27,None,-55,-30,[.3,.3],[.2,.1],[0,0],[.2,-.2],.3,'RL','L fingers just leaving the shaft.')
F(84,(755,372),(410,706),(.38,.92),-.45,.95,.35,None,-50,-20,[.3,.2],[.2,.1],[0,0],[.2,-.2],.3,'RL','L hand clearly open in front of the body, off the shaft; R holds alone.')
F(86,(808,440),(390,706),(.45,.89),-.4,.95,.41,.24,-25,15,[.2,.3],[.3,.3],[.1,0],[.3,-.2],.2,'RL','L gauntlet back over the shaft near the butt; R has slid down.',RA=[(814,418),(665,470),(628,548)])
F(88,(950,438),(370,738),(.45,.89),.1,.95,.44,.14,-15,-5,[.1,.4],[.3,.5],[.1,-.1],[.4,-.4],.2,'RL','Both hands on. L elbow is the big cuff at (995,570).',RA=[(809,402),(658,475),(692,545)],LA=[(975,450),(995,565),(885,490)])
F(89,(1020,385),(440,735),(.45,.89),.2,.95,.46,.13,-10,0,[.1,.4],[.3,.5],[.1,-.1],[.3,-.3],.2,'RL','Existing L knee and ankle were collapsed onto one point. L shoulder hidden behind forearm.',RA=[(804,379),(697,462),(738,525)],LL=[(830,600),(890,735),(898,825)])
F(90,(1095,295),(540,710),(.5,.87),.3,.95,.53,.15,-5,12,[.1,.4],[.3,.5],[.1,-.1],[.1,0],.15,'RL','Held two frames, start of the swing. Blade passes in front of the R boot.',dict(RL=.6),RA=[(800,355),(700,440),(760,495)],LA=[(955,395),(1085,435),(1045,370)],LL=[(842,572),(880,715),(885,825)],T=[(945,310),(885,385),(797,553)])
F(92,(1061,196),(1385,143),(-.15,-.99),.8,.8,None,.15,20,45,[.4,.2],[.1,.1],[-.1,-.4],[0,0],-.1,'L','Hit frame. R hand is at (1070,365) by the L elbow, off the shaft. Only 240 px of shaft visible past L fist: strong foreshortening, head nearer camera (large). Butt hidden behind L forearm. Black pieces in the arc are smear, not the axe.',dict(LA=.85),T=[(885,215),(890,300),(877,530)])
F(93,(1000,308),(1332,5),(-.6,-.8),.6,.65,None,.15,30,70,[.4,.2],[.1,.2],[-.1,-.4],[0,0],-.1,'L','Axe head out of picture: neck at the top edge, blade direction inferred between 92 and 95 (only the poll shows, on the right). L arm mostly behind R forearm. R hand close to L wrist, contact uncertain; treated as off.',dict(RA=.7,LA=.5),RA=[(818,300),(900,305),(1005,287)],LA=[(940,335),(1008,372),(1040,280)],T=[(785,330),(862,320),(901,510)])
F(95,(970,455),(1212,146),(-.75,-.66),.55,.75,None,.15,75,120,[.2,0],[-.4,.1],[.1,-.5],[-.1,-.1],.1,'L','R hand open, off the shaft. L arm behind torso; only a bit of L gauntlet shows at (1025,410) by the shaft. Butt hidden, extrapolated.',dict(LA=.35),RA=[(850,250),(968,225),(1015,258)],LA=[(840,365),(910,435),(995,415)],T=[(730,340),(825,318),(928,482)])
F(96,(893,523),(1182,178),(-.72,-.69),.1,.65,None,.2,100,132,[.1,-.1],[-.4,0],[.2,-.4],[-.1,-.1],.1,'L','R hand open, off the shaft. L arm and lower third of shaft hidden behind torso: L hand and butt interpolated between 95 and 98 along the visible line.',dict(LA=.3),RA=[(868,252),(983,235),(1012,282)],LA=[(828,382),(858,472),(945,460)],RL=[(924,465),(862,562),(697,665)],T=[(745,310),(835,315),(935,479)])
F(98,(765,590),(1142,275),(-.5,-.86),-.3,.75,None,.25,135,152,[-.1,0],[.1,-.1],[-.3,.4],[-.1,.1],.1,'L','R hand still open at (985,340), off the shaft. L arm now visible on screen left, fist behind the R shin at about (860,520). Butt hidden behind R boot.',dict(LA=.65),RA=[(895,257),(995,285),(988,328)],LA=[(825,392),(785,492),(842,528)],T=[(770,305),(860,322),(910,514)])
F(99,(693,640),(1085,373),(.55,.84),-.5,.95,None,.3,145,157,[-.2,-.2],[.2,0],[-.3,.4],[-.1,.2],.1,'L','Axe rolled about its shaft between 98 and 99: blade now lower right, poll up. R hand hidden behind the hip pouch, probably still off.',dict(RA=.55,RL=.7),RA=[(918,285),(1005,345),(1020,395)],LA=[(780,380),(722,497),(808,565)],RL=[(960,500),(1040,605),(905,662)],T=[(760,330),(855,328),(903,524)])
F(101,(597,633),(1068,549),(.3,.95),-.55,.8,None,.3,150,165,[-.3,-.3],[.2,0],[-.4,.3],[-.1,.3],.15,'L','Neck of axe hidden behind R thigh; position set from visible shaft line and dark head at (1100,530). R forearm hidden: existing wrist was on the hip pouch. R hand assumed travelling behind the torso back to the shaft.',dict(RA=.35),RA=[(925,330),(995,445),(960,545)],LA=[(772,380),(692,500),(738,592)],RL=[(950,510),(1045,615),(1038,760)],T=[(770,325),(833,324),(892,514)])
F(102,(570,585),(985,690),(.05,1),-.6,.75,.62,.3,150,167,[-.4,-.1],[.2,0],[-.3,.1],[-.2,.3],.2,'RL','Shaft visible at (830,645) and (950,680), blade tip at (950,770): axe is behind both legs, head hidden behind R shin. R hand fully hidden; regrip time is somewhere in 101..107. Held 3 frames.',dict(RA=.3),RA=[(915,360),(945,465),(855,632)],LA=[(752,395),(674,502),(712,597)],T=[(770,345),(823,342),(890,521)])
F(105,(575,597),(937,722),(-.05,1),-.7,.8,.62,.3,152,170,[-.4,-.1],[.2,0],[-.3,.1],[-.2,.3],.3,'RL','Neck seen between the legs at (930,718), blade below at (920,780). R arm hidden.',dict(RA=.35),RA=[(920,410),(942,520),(832,672)])
hR='R hand visible gripping the shaft at the edge of the L thigh; R upper arm hidden behind torso. Axe head hidden behind pelvis/R leg, length interpolated.'
c1=dict(RA=.5)
F(107,(573,630),(932,713),(0,1),-.7,.65,.64,.29,155,173,[-.4,-.1],[.2,0],[-.2,.1],[-.2,.3],.35,'RL',hR,c1,RA=[(920,440),(950,551),(835,668)])
F(108,(573,636),(935,704),(0,1),-.7,.65,.63,.29,157,175,[-.4,-.1],[.2,0],[-.2,.1],[-.2,.3],.35,'RL',hR,c1,RA=[(928,452),(952,564),(832,664)],LA=[(776,469),(688,535),(664,635)])
F(109,(573,641),(938,698),(0,1),-.7,.65,.62,.29,160,178,[-.4,-.1],[.2,0],[-.2,.1],[-.2,.3],.35,'RL',hR,c1,RA=[(936,464),(958,574),(827,662)])
F(110,(575,647),(945,645),(0,1),-.7,.6,.61,.29,163,180,[-.4,-.1],[.2,0],[-.2,.1],[-.1,.3],.35,'RL',hR,c1,RA=[(944,478),(964,583),(825,650)],LA=[(786,472),(710,540),(672,638)])
F(112,(578,645),(955,630),(0,1),-.68,.6,.6,.29,167,-177,[-.4,-.1],[.2,0],[-.2,.1],[-.1,.2],.35,'RL',hR,c1,RA=[(944,487),(958,594),(822,643)],LA=[(790,463),(718,530),(680,635)])
F(113,(576,643),(960,631),(0,1),-.68,.6,.6,.29,170,-175,[-.4,-.1],[.2,0],[-.2,.1],[-.1,.2],.35,'RL',hR+' Existing track drifted from the body 113-115; pose barely changes from 112.',c1,RA=[(948,490),(954,602),(825,642)],LA=[(792,460),(720,525),(680,632)],T=[(865,425),(873,461),(901,652)])
F(114,(587,626),(985,591),(-.05,1),-.65,.8,.62,.29,175,-168,[-.4,-.1],[.2,.1],[-.2,.1],[-.1,.2],.35,'RL','Poll of the axe seen at (1008,575) right of the hip: neck just inside it. R arm hidden behind belly.',dict(RA=.35),RA=[(954,491),(957,595),(850,607)],LA=[(803,448),(718,512),(685,605)])
F(115,(589,602),(988,592),(-.1,.99),-.65,.8,.62,.28,-178,-162,[-.4,-.1],[.2,.1],[-.1,.1],[-.1,.2],.35,'RL','As 114, poll at (1012,580).',dict(RA=.35),RA=[(958,490),(964,601),(850,600)],LA=[(812,440),(726,485),(690,585)])
F(116,(583,537),(983,625),(-.2,.98),-.65,.8,.65,.27,-172,-155,[-.4,-.1],[.2,.1],[-.1,.1],[0,.2],.35,'RL','Poll at (1015,605). R arm hidden behind belly. Held 3 frames.',dict(RA=.35),LA=[(825,432),(740,460),(692,545)])
F(119,(587,466),(912,655),(-.45,.89),-.72,.6,.7,.23,-165,-145,[-.3,-.1],[.2,.2],[-.1,.1],[.1,.1],.3,'RL','Axe head completely hidden behind torso; length interpolated. R arm hidden.',dict(RA=.35),RA=[(960,484),(945,580),(835,603)])
F(120,(593,433),(880,652),(-.55,.84),-.74,.6,.7,.22,-163,-142,[-.3,-.1],[.2,.2],[-.1,.1],[.1,.1],.3,'RL','Head hidden; R fingertips just visible at (802,605).',dict(RA=.4),RA=[(960,482),(938,575),(815,608)])
F(121,(607,412),(840,660),(-.65,.76),-.76,.6,.75,.2,-160,-138,[-.3,-.1],[.2,.2],[-.1,.1],[.1,.1],.3,'RL','Head hidden behind L thigh; R hand at the shaft at (795,602).',dict(RA=.45),RA=[(960,480),(930,572),(812,602)])
F(122,(653,378),(787,680),(-.85,.5),-.8,.75,.75,.2,-155,-130,[-.2,-.1],[.2,.2],[-.1,.1],[.1,.1],.3,'RL','Neck behind L thigh, blade shows either side of it at (715,655) and (785,755). R hand visible on shaft above thigh.',dict(RA=.5),RA=[(960,478),(915,565),(782,605)])
F(125,(708,360),(731,675),(-.98,.2),-.82,.8,.73,.19,-150,-120,[-.1,-.1],[.1,.2],[-.1,0],[.1,.1],.3,'RL','Shaft seen strongly end-on, butt toward camera. Neck behind L knee.',dict(RA=.55))
F(126,(735,357),(703,668),(-1,-.05),-.83,.85,.7,.19,-147,-117,[-.1,-.1],[.1,.2],[-.1,0],[.1,.1],.3,'RL','Neck just behind L knee.',dict(RA=.6))
F(127,(762,357),(675,655),(-.97,-.25),-.83,.9,.69,.19,-140,-112,[-.1,-.1],[.1,.2],[-.1,0],[.1,.1],.25,'RL','L foot unloading.',dict(RA=.6))
F(128,(793,357),(615,605),(-.82,-.57),-.82,.97,.67,.2,-135,-110,[0,0],[.1,.2],[0,0],[.1,.1],.2,'R','L foot off the ground. R arm mostly behind L thigh; R hand visible on shaft.',dict(RA=.6))
F(131,(812,340),(567,590),(-.8,-.6),-.75,.97,.64,.19,-125,-105,[0,0],[.1,.1],[0,0],[.1,.1],.1,'R','Existing L knee was 40 px low.',dict(RA=.6),LL=[(881,550),(718,545),(712,712)],T=[(968,305),(985,390),(916,540)])
F(133,(820,287),(535,590),(-.8,-.6),-.65,.97,.64,.17,-115,-102,[0,0],[.1,.1],[0,0],[.1,.1],0,'R','L leg: kneecap at (740,480), boot sole at (690,690).',LL=[(880,520),(748,503),(722,652)])
F(135,(825,237),(535,577),(-.8,-.6),-.55,.97,.63,.17,-102,-102,[0,0],[.1,.1],[0,0],[.1,.1],0,'R','Existing L leg was a copy of the R leg. True L knee is at belly height, shin vertical; R thigh behind it. R toe only, last contact.',dict(RL=.7),LL=[(872,490),(782,467),(765,618)],RL=[(885,505),(858,660),(900,782)],T=[(970,248),(945,343),(883,485)])
F(136,(850,180),(545,557),(-.8,-.6),-.45,.97,.71,.16,-95,-100,[0,0],[.1,.1],[0,0],[.1,0],-.1,'none','Existing L leg was a copy of the R leg. L knee at (812,450) in front of the belly, shin folded back to boot at (890,600). Toe just clear of the floor.',dict(LL=.75),LL=[(868,482),(815,458),(880,592)],T=[(1025,310),(955,345),(856,483)])
F(138,(868,158),(560,545),(-.8,-.6),-.4,.97,.68,.16,-95,-105,[0,0],[.1,.1],[0,0],[.1,0],-.1,'none','L leg passes in front of the R thigh; existing one ran 120 px too low.',LL=[(850,477),(832,467),(932,597)])
F(139,(883,133),(577,535),(-.8,-.6),-.35,.97,.69,.17,-98,-110,[0,0],[.1,.1],[0,0],[.2,0],-.1,'none','L knee cap at (850,505).',LL=[(805,472),(862,508),(965,618)])
F(140,(907,100),(610,520),(-.8,-.6),-.3,.97,.76,.18,-100,-115,[0,0],[.1,.1],[0,0],[.2,0],-.1,'none','L knee cap at (885,508). Existing guess ran knee 70 px down the shin.',LL=[(800,478),(890,518),(1005,618)])

def U(f,ax=None,ll=None,**L):
    e=D[str(f)]
    if ax:e['axe']['butt'],e['axe']['head']=ax
    if ll is not None:e['depth']['LL']=ll
    for k,v in L.items():e[k]=[list(p) for p in v]
U(83,([768,395],[402,710]));U(84,([760,378],[415,718]));U(86,([812,447],[395,713]));U(88,([948,445],[374,746]));U(89,([1022,392],[445,744]));U(90,([1098,302],[544,717]))
U(76,LA=[(800,565),(640,640),(565,625)]);U(77,LA=[(805,565),(640,640),(568,620)]);U(78,LA=[(812,565),(650,635),(568,615)]);U(79,LA=[(835,575),(645,635),(560,620)]);U(80,LA=[(850,580),(645,625),(560,610)])
U(131,ll=[.3,0]);U(133,ll=[.6,0]);U(135,ll=[.75,.1]);U(136,ll=[.9,.1]);U(138,ll=[.95,.1]);U(139,ll=[.85,.1]);U(140,ll=[.75,.1])
for e in D.values():e['note']+=' Grip values are fractions along the shaft as seen on screen; perspective stretches the nearer end.'

def O(f,db,dh):
    a=D[str(f)]['axe'];b,h=(np.array(a[k],float) for k in('butt','head'));u=(h-b)/np.hypot(*(h-b));n=np.array([-u[1],u[0]])
    a['butt']=(b+n*db).round().astype(int).tolist();a['head']=(h+n*dh).round().astype(int).tolist()
O(83,7,3);O(84,10,2);O(86,10,0);O(88,0,3);O(89,3,14);O(90,7,5);O(140,-7,18);O(138,0,3);O(139,0,3);O(82,-2,3)
for f,d in((82,-.2),(83,-.25),(84,-.3),(86,-.25)):
    D[str(f)]['axe']['depth']=d;D[str(f)]['note']+=' Axe depth uncertain here: short on-screen length suggests strong foreshortening (up to 0.6), but the grip-wrap position on the shaft suggests near 0.'
json.dump(D,open('kiem/b.json','w'),indent=0);print(len(D))
