import sys,subprocess,importlib.util,dark
sp=importlib.util.spec_from_file_location('v8','ep008.voice.py');V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
o,E=V.build();T=[0]+[round(x[0]-.22,2) for x in o[1:]]+[round(E,2),round(E+2.7,2)];v=[x[0] for x in o]
S=[[0,'low'],[1.75,'paper'],[2.4,'low'],[T[1],'cut'],[T[1]+.5,'step'],[T[1]+1.2,'step'],[T[2],'cut'],[T[3],'boom'],[T[4],'cut'],[T[4]+.1,'creak'],[T[5],'cut'],[T[5]+.1,'low'],[T[6],'cut'],[T[7],'cut'],[T[8],'cut'],[T[8]+.15,'whoosh'],[T[10],'cut'],[v[10]+.1,'whoosh'],[v[10]+.2,'paper'],[v[10]+.35,'paper'],[v[10]+.1,'boom'],[T[12],'beep'],[T[13]+.0,'flick'],[T[13]+1.05,'boom'],[T[13]+1.05,'creak'],[T[14],'low']]
S+=[[T[7]+.2+i*.17,'pin'] for i in range(9)]
S+=[[v[9]-.05+i*.3,'paper'] for i in range(8)]
t=T[1]
while t<T[10]:S.append([t,'heart']);t+=.95 if t<T[7] else .7
dark.mix(S,T[-1],'work/m8.wav',[(a,x,1.0) for a,x,*_ in o],turn=.2,calm=(T[11]-.15,T[13]+.02),hi0=4)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m8.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
