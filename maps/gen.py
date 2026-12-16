import json,sys,urllib.parse
sys.path.insert(0,'.')
from places import P
from cats import C
from xml.sax.saxutils import escape as x
g=json.load(open('geo.json'))
fix={'Danjo Garan':[34.2128,135.5809],'Manpukuya Namba':[34.6655,135.5015],'Yakiniku Club Umeda':[34.7030,135.4985],'Round1 Stadium Sennichimae':[34.6653,135.5045],'1-13-33 Nishihonmachi Nishi-ku Osaka':[34.6825,135.4930],'Randen Arashiyama Station':[35.0153,135.6779],'Nankai Namba Station':[34.6627,135.5016]}
approx={'Manpukuya Namba','Yakiniku Club Umeda','Round1 Stadium Sennichimae','1-13-33 Nishihonmachi Nishi-ku Osaka','plat hostel keikyu asakusa karin','Tambaguchi Station Kyoto','ZEN Chopsticks Gion','Maikoya Nishiki'}
g.update(fix)
city={'Tokyo':'Tokyo','Kanazawa':'Kanazawa','Kyoto':'Kyoto','Koyasan':'Koyasan','Osaka':'Osaka'}
cat={m:k for k,v in C.items() for m in v[3]}
out=['<?xml version="1.0" encoding="UTF-8"?>','<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Japan trip 2027</name>']
for i,(k,(em,ic,co,_)) in enumerate(C.items()):
    out.append(f'<Style id="c{i}"><IconStyle><color>{co}</color><scale>1.1</scale><Icon><href>http://maps.google.com/mapfiles/kml/shapes/{ic}.png</href></Icon></IconStyle></Style>')
sid={k:f'c{i}' for i,k in enumerate(C)}
n_=0
for k,(em,ic,co,_) in C.items():
    out.append(f'<Folder><name>{x(em+" "+k)}</name>')
    for (L,d,n,q,note,new) in P:
        if cat[n]!=k: continue
        la,lo=g[q][:2]; n_+=1
        gm="https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote(n+' '+city.get(L,'Japan'))
        status='maybe' if L=='Maybe' else 'not planned' if L=='Not planned' else 'planned'
        desc=f"{d}. {note}".strip()+(" (pin is approximate; use the search link)" if (q in approx or (len(g[q])>2 and g[q][2]=="approx")) else "")+f"\n{gm}"
        out.append(f'<Placemark><name>{x(em+" "+d+" · "+("★ " if new else "")+n)}</name><description>{x(desc)}</description><styleUrl>#{sid[k]}</styleUrl>'
          f'<ExtendedData><Data name="Category"><value>{x(k)}</value></Data><Data name="City"><value>{x(L if L in city else "")}</value></Data><Data name="Day"><value>{x(d)}</value></Data><Data name="Status"><value>{status}</value></Data></ExtendedData>'
          f'<Point><coordinates>{lo},{la},0</coordinates></Point></Placemark>')
    out.append('</Folder>')
out.append('</Document></kml>')
open('japan-trip-2027.kml','w').write('\n'.join(out)); print(n_)
