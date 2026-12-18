# Ghép src/index.template.html + sounds/*.wav + photos/*.jpg + credits.json thành index.html (một tệp)
import base64,json,os,sys
sys.stdout.reconfigure(encoding='utf-8')
ids=['cat','dog','cow','duck','chicken','pig','sheep','frog']
cred=json.load(open('credits.json',encoding='utf-8'))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
sounds={k:[b(f'sounds/{k}{n}.wav') for n in (1,2,3)] for k in ids}
photos={k:['data:image/jpeg;base64,'+b(f'photos/{k}{n}.jpg') for n in (1,2,3,4)] for k in ids}
data="const SOUNDS = %s;\n  const PHOTOS = %s;\n  const CREDITS = %s;"%(json.dumps(sounds),json.dumps(photos),json.dumps(cred,ensure_ascii=False))
t=open('src/index.template.html',encoding='utf-8').read().replace('/*__DATA__*/',data)
open('index.html','w',encoding='utf-8').write(t)
print(len(t)//1024,'KB')
