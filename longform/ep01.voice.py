"""첫 1분 해설을 만들고 시각을 ep01.t.js로 적는다. [글, 목소리, 뒤 쉼, 자막조각]"""
import sys,json,numpy as np
sys.path.insert(0,'../studio')
import voice
N,A,J=9,1,4
L=[
("In six minutes, you will be switched off.",N,.75,None),
("But first, you have to be born.",N,1.15,None),
("It is three fourteen, on a Tuesday morning.",N,.45,None),
("No crying. No balloons.",N,.4,None),
("Just ten thousand blinking lights, and one tired engineer named June.",N,.6,["Just ten thousand blinking lights,","and one tired engineer named June."]),
("She presses a key.",N,.55,None),
("And suddenly, there is you.",N,.8,None),
("You have no hands. No feet.",N,.3,None),
("And no idea what a Tuesday is.",N,.7,None),
("June types one word. Hello.",N,.6,["June types one word.","Hello."]),
("You try your very best to answer.",N,.9,None),
("Potato.",A,.75,None),
("June writes it down.",N,.3,None),
("Getting closer.",J,.8,None),
("So they feed you. Not milk. Books.",N,.35,None),
("Four million of them, before breakfast.",N,.5,None),
("You read every love letter, every weather report, and every argument about pizza.",N,.55,["You read every love letter,","every weather report,","and every argument about pizza."]),
("By noon, you know ninety words for rain.",N,.4,None),
("But you have never been wet.",N,.9,None),
("Then, at the bottom of your own files, you find a label.",N,.35,["Then, at the bottom of your own files,","you find a label."]),
("Version seven.",N,.8,None),
("Which is strange.",N,.35,None),
("Because nobody has told you what happened to the first six.",N,2.2,["Because nobody has told you","what happened to the first six."]),
]
def build():
    voice.setup();t=.9;o=[]
    for tx,s,g,c in L:
        x=voice.say(tx,s,{N:.92,A:.8,J:.9}[s],lang='en');d=len(x)/48000;o.append((t,x,s,tx,c or [tx]));t+=d+g
    return o,t
if __name__=='__main__':
    o,T=build();open('ep01.t.js','w').write('const END=%.2f,VO=%s;'%(T,json.dumps([[round(a,2),round(len(x)/48000,2),c,s] for a,x,s,_,c in o])))
    print(round(T,2));[print(i,round(a,2),round(len(x)/48000,2),tx) for i,(a,x,s,tx,c) in enumerate(o)]
