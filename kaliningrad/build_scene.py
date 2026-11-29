# Generates scene.json for "The Land Russia Can't Drive To" (timed to vo.mp3)
import json
KGD = {"set": "kgd", "names": ["Kaliningrad"]}
def kgd(**kw): return {"type": "region", **KGD, **kw}
def C(name, **kw): return {"type": "region", "set": "countries", "names": name if isinstance(name, list) else [name], **kw}
def cap(text, t0=0.1): return {"type": "caption", "text": text, "y": 1530, "size": 42, "t0": t0}
def cam(a, b, ease="inOut"): return {"from": dict(zip(("lon","lat","span"), a)), "to": dict(zip(("lon","lat","span"), b)), "ease": ease}
USSR = ["Russia","Ukraine","Belarus","Lithuania","Latvia","Estonia","Moldova","Georgia","Armenia","Azerbaijan",
        "Kazakhstan","Uzbekistan","Turkmenistan","Kyrgyzstan","Tajikistan"]
NATO = ["Poland","Germany","Denmark","Norway","Finland","Sweden","Czechia","Slovakia","Hungary","Romania",
        "Netherlands","Belgium","France","United Kingdom","Luxembourg","Bulgaria","Italy","Slovenia","Croatia",
        "Spain","Portugal","Greece","Turkey","Albania","Macedonia","Montenegro","Iceland"]
GAP = [[22.55,54.40],[22.85,54.48],[23.20,54.35],[23.55,54.15],[23.75,53.95],[23.50,53.80],[23.15,53.95],[22.80,54.15],[22.55,54.25]]
GAP_A, GAP_B = [22.79,54.36], [23.50,53.95]   # Kaliningrad–PL–LT tripoint → Belarus–PL–LT tripoint (~65 km)
MOSCOW, KCITY, BALTIYSK = [37.62,55.75], [20.51,54.71], [19.91,54.65]

shots = [
 # 0 hook
 {"start":0, "end":3.4, "fadeIn":0.4, "cam":cam((62,60,130),(55,58,115)),
  "elements":[C("Russia", style="tint", t0=0.6, label="RUSSIA", labelAt=[95,63]),
              {"type":"title","text":"A PIECE OF RUSSIA…","y":420,"size":84,"t0":0.2},
              {"type":"dot","lon":20.8,"lat":54.7,"r":16,"color":"yellow","ping":True,"t0":2.2},
              cap("A piece of *Russia* that doesn't touch *Russia*.")]},
 # 1 reveal Kaliningrad
 {"start":3.4, "end":7.1, "flash":True, "cam":dict(cam((45,57,115),(21,54.7,9)), dur=1.6),
  "elements":[C("Russia", style="tint", t0=0, sfx=False),
              kgd(style="glow", t0=0.6, label="KALININGRAD", labelAt=[21,55.35], spotlight=0.35),
              {"type":"number","x":540,"y":560,"text":"1 MILLION PEOPLE","size":78,"t0":1.9},
              cap("This is *Kaliningrad*.")]},
 # 2 neighbours
 {"start":7.1, "end":9.9, "cam":cam((21,54.7,9),(21.6,54.6,11)),
  "elements":[kgd(style="solid", t0=0, sfx=False),
              C("Poland", style="zone", fill="zoneGreen", t0=0.15, label="POLAND", labelAt=[20.5,53.2]),
              C("Lithuania", style="zone", fill="zoneYellow", t0=0.8, label="LITHUANIA", labelAt=[24.0,55.3]),
              {"type":"label","lon":18.6,"lat":55.5,"text":"BALTIC SEA","size":40,"serif":True,"italic":True,"color":"#9fd4ff","t0":1.8},
              cap("Squeezed between *Poland* and *Lithuania*.")]},
 # 3 drive from Moscow
 {"start":9.9, "end":13.5, "cam":cam((22,54.7,11),(29,55.2,24)),
  "elements":[C("Russia", style="tint", t0=0, sfx=False), kgd(style="solid", t0=0, sfx=False),
              {"type":"region","set":"provinces","country":"RUS","names":["Moskva","Moskovskaya"],"style":"solid","t0":0.8},
              {"type":"pin","lon":MOSCOW[0],"lat":MOSCOW[1],"label":"MOSCOW","t0":0.8,"sfx":False},
              {"type":"path","points":[MOSCOW,[30.3,54.5],[27.6,53.9],[25.3,54.7],[22.0,54.7]],"color":"sand","width":14,
               "glow":True,"dashed":True,"arrow":True,"t0":1.0,"drawDur":1.5},
              C("Belarus", style="solid", fill="zonePurple", t0=1.9, label="BELARUS", labelAt=[28,53.3]),
              C("Lithuania", style="solid", fill="zoneYellow", t0=2.3, label="LITHUANIA", labelAt=[24.2,55.6]),
              cap("You'd have to cross *another country*.")]},
 # 4 Königsberg
 {"start":13.5, "end":17.6, "cam":cam((20.9,54.7,7),(20.6,54.7,4.5)),
  "elements":[{"type":"title","text":"HOW?","y":420,"size":110,"t0":0.1,"t1":14.8},
              {"type":"label","x":540,"y":600,"text":"GERMANY · PROVINCE OF EAST PRUSSIA","size":40,"weight":700,"anchor":"middle","color":"#f2df78","t0":2.2},
              {"type":"dot","lon":KCITY[0],"lat":KCITY[1],"r":14,"color":"yellow","ping":True,"t0":2.2},
              {"type":"pin","lon":KCITY[0],"lat":KCITY[1],"label":"KÖNIGSBERG","t0":3.1},
              cap("It used to be the German city of *Königsberg*.")]},
 # 5 1945
 {"start":17.6, "end":20.5, "flash":True, "cam":cam((20.6,54.7,4.5),(20.8,54.7,6)),
  "elements":[{"type":"number","x":540,"y":520,"text":"1945","size":160,"t0":0.2},
              kgd(style="solid", fill="hot", t0=2.0, label="SOVIET · RENAMED KALININGRAD 1946", labelAt=[21.2,55.45]),
              {"type":"pin","lon":KCITY[0],"lat":KCITY[1],"label":"KÖNIGSBERG","t0":0,"sfx":False,"color":"yellow"},
              cap("After World War Two, the *Soviet Union* took it.")]},
 # 6 USSR
 {"start":20.5, "end":23.6, "cam":cam((22,55,8),(36,56,48)),
  "elements":[C("Russia", style="solid", fill="#b5302a", opacity=0.8, t0=0.2, sfx=False, label="RUSSIAN SFSR", labelAt=[42,60]),
              C([n for n in USSR if n!="Russia"], style="solid", fill="hot", opacity=0.5, t0=0.2, label="SOVIET UNION", labelAt=[30,49.5]),
              C("Lithuania", style="outline", t0=1.8, outlineWidth=5),
              C("Lithuania", style="zone", fill="zoneYellow", t0=1.8, sfx=False, label="LITHUANIA", labelAt=[24,55.3]),
              cap("Back then, *Lithuania* was Soviet too.")]},
 # 7 1991
 {"start":23.6, "end":27.9, "cam":cam((36,56,48),(30,56,32)),
  "elements":[C(USSR, style="solid", fill="hot", opacity=0.55, t0=0, t1=26.7, sfx=False),
              {"type":"number","x":540,"y":520,"text":"1991","size":160,"t0":1.0},
              {"type":"zones","set":"countries","style":"zone","t0":3.2,"stagger":0.12,"labels":False,"items":[
                 {"names":["Russia"],"fill":"zoneRed"},{"names":["Lithuania"],"fill":"zoneYellow"},
                 {"names":["Latvia"],"fill":"zoneGreen"},{"names":["Estonia"],"fill":"zoneBlue"},
                 {"names":["Belarus"],"fill":"zonePurple"},{"names":["Ukraine"],"fill":"zoneTeal"}]},
              cap("The *Soviet Union* broke apart.")]},
 # 8 cut off
 {"start":27.9, "end":30.6, "cam":cam((30,56,32),(21.5,54.7,10)),
  "elements":[C("Russia", style="tint", t0=0, sfx=False),
              C("Lithuania", style="zone", fill="zoneYellow", t0=0, sfx=False),
              C("Belarus", style="zone", fill="zonePurple", t0=0, sfx=False),
              kgd(style="glow", t0=1.1, spotlight=0.5, pulse=True, label="KALININGRAD", labelAt=[21,55.35]),
              cap("Overnight, *Kaliningrad* was !cut off!.")]},
 # 9 Baltic Fleet
 {"start":30.6, "end":33.3, "cam":cam((20.6,54.75,4.2),(20.3,54.72,3.2)),
  "elements":[kgd(style="solid", t0=0, sfx=False),
              {"type":"pin","lon":KCITY[0],"lat":KCITY[1],"t0":1.6},
              {"type":"label","lon":KCITY[0],"lat":KCITY[1]+0.11,"text":"FLEET HQ · KALININGRAD","size":32,"weight":700,"anchor":"middle","t0":1.6},
              {"type":"pin","lon":BALTIYSK[0],"lat":BALTIYSK[1],"t0":1.9,"color":"#3f9de8"},
              {"type":"label","lon":BALTIYSK[0]+0.05,"lat":BALTIYSK[1]-0.12,"text":"MAIN BASE · BALTIYSK","size":32,"weight":700,"anchor":"middle","t0":1.9},
              {"type":"icon","icon":"ship","points":[{"lon":19.5,"lat":54.85},{"lon":19.25,"lat":54.7},{"lon":19.6,"lat":55.05}],
               "size":56,"color":"white","stagger":0.15,"t0":1.9},
              cap("Home to *Russia's Baltic Fleet*.")]},
 # 10 the twist
 {"start":33.3, "end":37.9, "flash":True, "cam":cam((22.2,54.6,9),(23.1,54.2,5.5)),
  "elements":[{"type":"title","text":"THE TWIST","y":420,"size":96,"t0":0.1,"t1":34.7},
              C(["Poland","Lithuania"], style="tint", t0=1.0, opacity=0.35, sfx=False),
              {"type":"area","names":["Suwałki Gap","Gap"],"points":GAP,"smooth":True,"style":"glow","t0":1.85},
              kgd(style="solid", fill="hot", t0=2.8),
              C("Belarus", style="solid", fill="zonePurple", t0=3.8, label="BELARUS", labelAt=[24.6,53.6]),
              cap("The strip between *Kaliningrad* and *Belarus*.")]},
 # 11 forty miles
 {"start":37.9, "end":40.2, "cam":cam((23.1,54.2,5.5),(23.15,54.17,4.8)),
  "elements":[C(["Poland","Lithuania"], style="tint", opacity=0.35, t0=0, sfx=False),
              {"type":"area","points":GAP,"smooth":True,"style":"glow","t0":0,"sfx":False},
              kgd(style="solid", fill="hot", t0=0, sfx=False), C("Belarus", style="solid", fill="zonePurple", t0=0, sfx=False),
              {"type":"ruler","from":{"lon":GAP_A[0],"lat":GAP_A[1]},"to":{"lon":GAP_B[0],"lat":GAP_B[1]},"t0":0.3,"drawDur":0.8,"width":8},
              {"type":"number","x":540,"y":520,"text":"~40 MILES","size":130,"t0":0.85},
              {"type":"label","x":540,"y":610,"text":"65 km · shortest gap between the borders","size":34,"anchor":"middle","t0":1.1},
              cap("Only about *forty miles* wide.")]},
 # 12 name it
 {"start":40.2, "end":42.1, "cam":cam((23.15,54.17,4.8),(23.15,54.15,4.2)),
  "elements":[C(["Poland","Lithuania"], style="tint", opacity=0.35, t0=0, sfx=False),
              {"type":"area","points":GAP,"smooth":True,"style":"glow","t0":0,"sfx":False,"label":"SUWAŁKI GAP","labelAt":[23.2,54.15]},
              kgd(style="solid", fill="hot", t0=0, sfx=False), C("Belarus", style="solid", fill="zonePurple", t0=0, sfx=False),
              {"type":"title","text":"THE SUWAŁKI GAP","y":420,"size":86,"t0":0.7},
              cap("It's called the *Suwałki Gap*.")]},
 # 13 Baltic states
 {"start":42.1, "end":45.9, "cam":cam((23.2,54.4,6),(23.5,56.3,16)),
  "elements":[{"type":"area","points":GAP,"smooth":True,"style":"glow","t0":0,"sfx":False},
              kgd(style="solid", fill="hot", t0=0, sfx=False), C("Belarus", style="solid", fill="zonePurple", t0=0, sfx=False),
              C("Estonia", style="zone", fill="zoneBlue", t0=1.75, label="ESTONIA", labelAt=[25.5,58.7]),
              C("Latvia", style="zone", fill="zoneGreen", t0=2.8, label="LATVIA", labelAt=[25.5,56.9]),
              C("Lithuania", style="zone", fill="zoneYellow", t0=3.35, label="LITHUANIA", labelAt=[24.0,55.3]),
              cap("The only land link for *Estonia, Latvia, Lithuania*…")]},
 # 14 rest of NATO
 {"start":45.9, "end":47.7, "cam":cam((23.5,56.3,16),(18,54,30)),
  "elements":[{"type":"area","points":GAP,"smooth":True,"style":"glow","t0":0,"sfx":False},
              C(["Estonia","Latvia","Lithuania"], style="zone", fill="zoneBlue", t0=0, sfx=False),
              C(NATO, style="tint", t0=0.5, label="NATO", labelAt=[14,51.5]),
              {"type":"path","points":[[24.1,56.95],[23.9,55.0],[23.2,54.15],[21.0,52.23]],"color":"sand","width":14,"glow":True,
               "arrow":True,"t0":0.2,"drawDur":1.2},
              cap("…to the rest of *NATO*.")]},
 # 15 Russia's problem
 {"start":47.7, "end":50.4, "cam":cam((30,55.5,34),(27,55,28)),
  "elements":[C("Russia", style="tint", fill="zoneRed", t0=0.2, label="RUSSIA", labelAt=[31,56.5]),
              kgd(style="glow", t0=1.0, pulse=True),
              cap("*Russia* has a piece it can't reach.")]},
 # 16 NATO's problem
 {"start":50.4, "end":52.6, "flash":True, "cam":cam((23,54.6,14),(23.2,54.3,10)),
  "elements":[C(["Poland","Lithuania","Latvia","Estonia","Finland","Sweden","Germany","Denmark"], style="tint", t0=0.1, label="NATO", labelAt=[20,52.6]),
              {"type":"area","points":GAP,"smooth":True,"style":"glow","t0":0.6,"pulse":True},
              cap("*NATO* has a corridor it can't lose.")]},
 # 17 payoff
 {"start":52.6, "end":57.0, "fadeOut":0.8, "cam":cam((23.2,54.3,10),(23.15,54.15,5.5)),
  "elements":[C("Russia", style="tint", fill="zoneRed", t0=0, sfx=False), kgd(style="solid", fill="hot", t0=0, sfx=False),
              C(["Poland","Lithuania"], style="tint", t0=0, sfx=False),
              {"type":"area","points":GAP,"smooth":True,"style":"glow","t0":0,"sfx":False},
              {"type":"ruler","from":{"lon":GAP_A[0],"lat":GAP_A[1]},"to":{"lon":GAP_B[0],"lat":GAP_B[1]},"t0":0.2,"drawDur":0.8,"width":8},
              {"type":"title","text":"40 MILES","y":420,"size":130,"color":"yellow","t0":0.3},
              cap("Forty miles. And *both sides are watching*.", t0=1.7)]},
]
scene = {"title":"The Land Russia Can't Drive To","width":1080,"height":1920,"fps":30,"projection":"mercator",
         "basemap":{"style":"satellite"},"geojson":{"kgd":"kaliningrad.geojson"},"countriesOverride":"countries-local-10m.geojson","borders":{"countries":True,"color":"rgba(255,255,255,0.6)","width":1.8},
         "sfxVolume":0.45,"autoSfx":True,"shots":shots}
json.dump(scene, open(__file__.replace("build_scene.py","scene.json"),"w"), indent=1, ensure_ascii=False)
print("shots:", len(shots))
