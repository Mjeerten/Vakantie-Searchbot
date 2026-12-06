import json,sys,urllib.parse
sys.path.insert(0,'.')
from places import P
from xml.sax.saxutils import escape as x
g=json.load(open('geo.json'))
fix={'Danjo Garan':[34.2128,135.5809],'Manpukuya Namba':[34.6655,135.5015],'Yakiniku Club Umeda':[34.7030,135.4985],'Round1 Stadium Sennichimae':[34.6653,135.5045],'1-13-33 Nishihonmachi Nishi-ku Osaka':[34.6825,135.4930],'Randen Arashiyama Station':[35.0153,135.6779],'Nankai Namba Station':[34.6627,135.5016]}
approx={'Manpukuya Namba','Yakiniku Club Umeda','Round1 Stadium Sennichimae','1-13-33 Nishihonmachi Nishi-ku Osaka','plat hostel keikyu asakusa karin','Tambaguchi Station Kyoto','ZEN Chopsticks Gion','Maikoya Nishiki'}
g.update(fix)
col={'Stays':'ff0000ff','Tokyo':'ff2f6bff','Kanazawa':'ff00a5ff','Kyoto':'ff3cb44b','Koyasan':'ffb48246','Osaka':'ffd030f0','Maybe':'ff9e9e9e','Not planned':'ff5a5a5a'}
city={'Tokyo':'Tokyo','Kanazawa':'Kanazawa','Kyoto':'Kyoto','Koyasan':'Koyasan','Osaka':'Osaka','Stays':'Japan','Maybe':'Japan','Not planned':'Japan'}
out=['<?xml version="1.0" encoding="UTF-8"?>','<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Japan trip 2027</name>']
for L,c in col.items(): out.append(f'<Style id="{L}"><IconStyle><color>{c}</color><Icon><href>http://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon></IconStyle></Style>')
n_=0
for L in col:
    out.append(f'<Folder><name>{L}</name>')
    for (LL,d,n,q,note,new) in P:
        if LL!=L: continue
        la,lo=g[q][:2]; n_+=1
        gm="https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote(n+' '+city[L])
        desc=f"{d}. {note}".strip()+(" (pin is approximate; use the search link)" if q in approx else "")+f"\n{gm}"
        out.append(f'<Placemark><name>{x(d+" · "+("★ " if new else "")+n)}</name><description>{x(desc)}</description><styleUrl>#{L}</styleUrl><Point><coordinates>{lo},{la},0</coordinates></Point></Placemark>')
    out.append('</Folder>')
out.append('</Document></kml>')
open('japan-trip-2027.kml','w').write('\n'.join(out)); print(n_)
