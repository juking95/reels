"""커버(표지) 만들기. 1080x1920 JPG.
python3 cover.py <영상> <초> "윗줄" "아랫줄" <저장.jpg> [x0 y0 x1 y1]
네모(x0 y0 x1 y1)는 영상에서 쓸 부분(1080x1920 기준). 안 적으면 제목 띠와 자막 사이(0 340 1080 1310).
글씨는 프로필 격자(가운데 3:4, y 240~1680)에서 안 잘리는 자리에 놓는다.
"""
import sys,subprocess,io,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))
def font(sz):
    t='/tmp/cover_font.ttf'
    if not os.path.exists(t):
        from fontTools.ttLib import TTFont
        f=TTFont(H+'/font.woff2');f.flavor=None;f.save(t)
    F=ImageFont.truetype(t,sz)
    try:F.set_variation_by_axes([900])
    except Exception:pass
    return F
def make(src,sec,a,b,out,box=(0,340,1080,1310),gain=1.25):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(sec),'-i',src,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout
    im=Image.open(io.BytesIO(raw)).convert('RGB').resize((1080,1920)).crop(box)
    AH=1400                       # 그림이 차지하는 높이
    s=max(1080/im.width,AH/im.height)
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    l=(im.width-1080)//2;t=(im.height-AH)//2
    im=im.crop((l,t,l+1080,t+AH))
    im=ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(gain)).enhance(1.12)
    im=im.filter(ImageFilter.UnsharpMask(3,70,2))
    c=Image.new('RGB',(1080,1920),(6,6,8))
    m=Image.new('L',(1,AH),255)
    for y in range(AH):
        if y>1020:m.putpixel((0,y),max(0,int(255*(1-(y-1020)/(AH-1020))**1.3)))
    c.paste(im,(0,0),m.resize((1080,AH)))
    d=ImageDraw.Draw(c)
    for txt,y,col in((a,1300,(255,255,255)),(b,1520,(255,226,40))):
        z=230
        while d.textlength(txt,font=font(z))>980:z-=4
        d.text((540,y),txt,font=font(z),fill=col,anchor='mm',stroke_width=14,stroke_fill=(0,0,0))
    c.save(out,quality=93)
if __name__=='__main__':
    v=sys.argv;box=tuple(map(int,v[6:10])) if len(v)>=10 else (0,340,1080,1310)
    make(v[1],float(v[2]),v[3],v[4],v[5],box)
