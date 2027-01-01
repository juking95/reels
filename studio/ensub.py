"""완성된 한국어 괴담에 영어 자막을 얹어 유튜브용을 만든다(그림은 다시 그리지 않음, 약 30초).
1) python3 ensub.py NNN --init   → epNNN.html의 VO에서 시각과 한국어를 뽑아 epNNN.en.json 틀을 만든다
2) epNNN.en.json의 title, end, src, out, 각 줄의 en(영어)과 c(색)를 채운다. HTML에 없는 속삭임은 extra에 넣는다
3) python3 ensub.py NNN          → ../videos/<out>.mp4
색: w 흰색, c 민트(로봇, 전화 속 목소리), y 노랑(주인공 대사), r 빨강(무서운 존재). y는 영어 자막의 세로 위치.
선택 항목: title_y, title_end(제목을 잠깐만 띄울 때), end_y, fix=[[시작,끝,세로,크기,글]](선택지처럼 함께 떠 있는 글). 예: ep012.en.json"""
import json,subprocess,sys,pathlib
from PIL import ImageFont
COL={'w':'FFFFFF','c':'E4F57C','y':'7AE0FF','r':'6A6AFF'}
def init(k):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);g=b.new_page()
        g.goto(pathlib.Path(f'ep{k}.html').resolve().as_uri());d=g.evaluate('({VO:VO.map(v=>[v[0],v[1],v[2].join(" ")]),T})');b.close()
    f=pathlib.Path(f'ep{k}.en.json');assert not f.exists(),f'{f} 이미 있음'
    f.write_text(json.dumps(dict(src='',out='',title='',end=['',''],y=1464,cut=d['T'][-2],total=d['T'][-1],lines=[dict(t=v[:2],ko=v[2],en='',c='w') for v in d['VO']],extra=[]),ensure_ascii=False,indent=1));print(f)
def go(k):
    F=ImageFont.truetype('ensub.ttf',100);size=lambda x,top=66,w=950:min(top,int(w/(max(F.getlength(q) for q in x.split('\\N'))/100)*1.19))
    ts=lambda t:'%d:%02d:%05.2f'%(t//3600,t%3600//60,t%60)
    e=json.load(open(f'ep{k}.en.json'));L=sorted(e['lines']+e['extra'],key=lambda l:l['t'][0])
    assert e['src'] and e['out'] and e['title'] and all(l['en'] for l in L),'비어 있는 칸이 있음'
    for l in L:
        if size(l['en'])<46:print('너무 긴 줄(줄이기):',l['en'])
    H='[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: S,EnSub,50,&H00FFFFFF,&H00120B0B,&H00000000,0,1,7,0,5,20,20,0,1\nStyle: T,EnSub,44,&H00FFFFFF,&H00120B0B,&H00000000,0,1,0,0,5,20,20,0,1\n\n[Events]\nFormat: Layer,Start,End,Style,Text\n'
    R=[f"0,{ts(0)},{ts(e.get('title_end',e['cut']))},T,{{\\pos(540,{e.get('title_y',306)})\\fs{size(e['title'],44)}}}{e['title']}"]
    for a,b,y,z,x in e.get('fix',[]):R.append(f"0,{ts(a)},{ts(b)},S,{{\\pos(540,{y})\\fs{z}}}{x}")
    for i,l in enumerate(L):
        a=max(0,l['t'][0]-.05);b=min(l['t'][0]+l['t'][1]+.35,e['cut'])
        if i+1<len(L):b=min(b,L[i+1]['t'][0]-.05)
        R.append(f"0,{ts(a)},{ts(b)},S,{{\\pos(540,{l.get('y',e['y'])})\\fs{size(l['en'])}\\c&H{COL[l['c']]}&}}{l['en']}")
    if any(e['end']):R.append(f"0,{ts(e['cut']+.7)},{ts(e['total'])},S,{{\\pos(540,{e.get('end_y',1230)})\\fs58\\fad(250,0)}}"+'\\N'.join(e['end']))
    pathlib.Path('work').mkdir(exist_ok=True);open(f'work/en{k}.ass','w').write(H+'\n'.join('Dialogue: '+x for x in R)+'\n')
    out=sys.argv[2] if len(sys.argv)>2 else f"../videos/{e['out']}.mp4"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f"../videos/{e['src']}.mp4",'-vf',f'ass=work/en{k}.ass:fontsdir=.','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart',out],check=True);print(out)
if __name__=='__main__':init(sys.argv[1]) if '--init' in sys.argv else go(sys.argv[1])
