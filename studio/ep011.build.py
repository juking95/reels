"""ep010.html의 준비 부분(글꼴, 빛, 주인공)에 편의점 장면(ep011.scene.js)을 붙여 ep011.html을 만든다."""
s=open('ep010.html').read();a=s.index('// 엘리베이터 안')
h=s[:a].replace('ep010.t.js','ep011.t.js').replace("w=='H'?1","w=='F'?1").replace("w=='C'?3","w=='K'?3")
i=h.index('<div id=ti');j=h.index('<script src=three')
h=h[:i]+'<div id=ti class=a>사람만 세는<b>새벽 편의점</b></div><div id=cp class=a></div><div id=bk class=a>민수가 들어올 때<br>숫자 보셨어요?<small>처음부터 다시 보면 보입니다</small></div>\n'+h[j:]
open('ep011.html','w').write(h+open('ep011.scene.js').read()+'\n</script>')
