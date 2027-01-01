"""이미 만든 괴담에 영어 자막을 얹는다(그림은 다시 그리지 않는다). python3 ensub.py → ../videos/yt-*.mp4
큰 한국어 자막은 그대로 두고, 바로 아래(아래로 내려간 장면에서는 바로 위)에 영어를 둔다."""
import json,subprocess
from PIL import ImageFont
F=ImageFont.truetype('ensub.ttf',100)
def size(x,top=66,w=950):  # 한 줄이 화면 폭을 넘지 않는 가장 큰 크기
    return min(top,int(w/(F.getlength(x)/100)*1.19))
V=json.load(open('ensub.vo.json'))
E={
'007':dict(f='AI-story-01',o='yt-horror-01-diary',title="The house where AI writes tomorrow's diary",end="Who is standing behind you?\\NTo be continued in Part 2",cut=37,
 L=["In this house, an AI writes tomorrow's diary.","Tomorrow morning, I break a cup.","Tomorrow afternoon, I get caught in the rain.","The diary had never been wrong.","Then one night, tomorrow's page came out blank.","I thought it was broken, so I tried again.","Blank again.","\"What happens to me tomorrow?\"","\"Tomorrow, you will not write a diary.\"","Then I saw writing on the back of the page.","DON'T LOOK BEHIND YOU.","It was my own handwriting."],C={8:'c',10:'r'}),
'008':dict(f='AI-story-02',o='yt-horror-02-diary',title="The house where AI writes tomorrow's diary 2",end="Watch the morning scene again.\\NSomeone is by the window.",cut=31.76,
 L=["The AI's diary for tomorrow came out blank.","I didn't look behind me.","I looked at the robot's screen instead.","Behind me stood... me.","\"I'll be the one living tomorrow.\"","That's why the page was blank.","Because tomorrow's me isn't me.","But the diary is never wrong.","So I wrote on the blank page myself.","\"Tomorrow morning, I wake up alone.\"","Tomorrow's me disappeared.","The next morning, I really was alone.","\"Good morning.\"","\"To both of you.\""],C={4:'r',12:'c',13:'c'}),
'009':dict(f='horror-elevator',o='yt-horror-03-elevator',title="The elevator that sinks when you lie",end="Who was the liar?\\NListen to the voice on the phone again.",cut=41.45,
 L=["Tell a lie, and this elevator goes down.","Tell the truth, and it goes up.","I got in after working late. Mom called.","\"Did you eat?\"","\"Yeah, I ate.\"","That was a lie. Basement 1.","\"Isn't work too hard?\"","\"Not hard at all.\"","Basement 2. The lowest floor there is.","\"Are you sure you're okay?\"","\"Of course. I'm fine.\"","The doors opened on a floor that doesn't exist.","\"Mom... I'm actually so scared.\"","Only then did it start going up.","\"Don't be scared. It's Mom.\"","The elevator went down again.","But I didn't say anything.","Then a second call came in. From MOM.","\"Don't answer it.\"","\"Gotcha.\""],C={3:'c',4:'y',6:'c',7:'y',9:'c',10:'y',12:'y',14:'c',18:'r',19:'r'},X=[(22.05,22.87,"\"Scared?\"",'r')]),
'010':dict(f='horror-yagwang',o='yt-horror-04-shoe-ghost',title="Yagwanggwi, the Korean ghost that steals shoes",end="Where are your shoes tonight?\\NIf they're outside, bring them in now.",cut=33.18,
 L=["On this floor lives a ghost that steals shoes.","It tries them on. If they fit, it takes them.","Lose your shoes, and you're cursed for a year.","\"Keep your shoes in. Hang a sieve on the door.\"","It counts the holes until the rooster crows.","That night, I heard something at my door.","\"One... two... three...\"","\"Lost count again...\"","All I could do was wait for morning.","Cock-a-doodle-doo!","Safe! I put on my shoes and opened the door.","Wait... does my apartment have a rooster?","\"Cock-a-doodle-doo...\"","\"Can I try on those shoes?\""],C={3:'c',6:'r',7:'r',9:'y',12:'r',13:'r'})}
ts=lambda t:'%d:%02d:%05.2f'%(t//3600,t%3600//60,t%60);COL={'w':'FFFFFF','c':'E4F57C','y':'7AE0FF','r':'6A6AFF'}
def go(k):
    e=E[k];Y=1420 if k in('007','008') else 1464;vo=V[k]['VO'];assert len(vo)==len(e['L']),(k,len(vo),len(e['L']));end=V[k]['T'][-1]
    H='[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: S,EnSub,50,&H00FFFFFF,&H00120B0B,&H00000000,0,1,7,0,5,20,20,0,1\nStyle: T,EnSub,44,&H00FFFFFF,&H00120B0B,&H00000000,0,1,0,0,5,20,20,0,1\n\n[Events]\nFormat: Layer,Start,End,Style,Text\n'
    R=[f"0,{ts(0)},{ts(e['cut'])},T,{{\\pos(540,306)}}{e['title']}"]
    for i,(v,x) in enumerate(zip(vo,e['L'])):
        a=v[0]-.05;b=v[0]+v[1]+.35
        if i+1<len(vo):b=min(b,vo[i+1][0]-.05)
        for X in e.get('X',[]):
            if a<X[0]<b:b=X[0]
        s=size(x);y=1510 if (k,i)==('007',10) else Y;R.append(f"0,{ts(a)},{ts(min(b,e['cut']))},S,{{\\pos(540,{y})\\fs{s}\\c&H{COL[e['C'].get(i,'w')]}&}}{x}")
    for a,b,x,c in e.get('X',[]):R.append(f"0,{ts(a)},{ts(b)},S,{{\\pos(540,{Y})\\fs66\\c&H{COL[c]}&}}{x}")
    R.append(f"0,{ts(e['cut']+.7)},{ts(end)},S,{{\\pos(540,1230)\\fs58\\fad(250,0)}}{e['end']}")
    open(f'work/en{k}.ass','w').write(H+'\n'.join('Dialogue: '+x for x in R)+'\n')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f"../videos/{e['f']}.mp4",'-vf',f'ass=work/en{k}.ass:fontsdir=.','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart',f"../videos/{e['o']}.mp4"],check=True);print(e['o'])
if __name__=='__main__':
    for k in E:go(k)
