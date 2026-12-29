import os,tempfile
os.environ['HOME']=tempfile.mkdtemp()
g={};exec(open('pkg/usr/bin/kinopolka').read().replace('\nmain()\n','\n'),g)
row='<tr class="gai"><td><a href="magnet:?xt=urn:btih:%s">m</a><a href="/torrent/%d/a">A / B (2026) %s</a></td><td>1.37&nbsp;GB</td><td><img src="/arrowup.gif" />&nbsp;%d<img src="/arrowdown.gif" />&nbsp;2</td></tr>'
x=g['group'](g['parse'](row%('a'*40,1,'BDRip',5)+row%('b'*40,2,'WEB',9)))
assert len(x)==1 and x[0]['v'][0]['s']==9 and x[0]['v'][0]['size']=='1.37 GB'
g['C']['mirrors']='bad.invalid, ok.example'
def fake(u,*a,**k):
    if 'bad' in u:raise OSError('down')
    return 'magnet:'
g['get']=fake
assert g['site']('/x','magnet:')[0]=='https://ok.example'
os.environ.pop('DISPLAY',None);os.environ.pop('WAYLAND_DISPLAY',None);g['gui_env']()
print('OK')
import threading,time,shutil
n=[];up=[]
def dl(u,path,hook):n.append(1);time.sleep(.3);open(path,'w').close()
class P:
    def __init__(s,*a,**k):up.append(1)
g['U'].urlretrieve=dl;g['subprocess'].Popen=P;g['alive']=lambda:bool(up);g['apply']=lambda:None;g['shutil'].which=lambda x:None
ts=[threading.Thread(target=g['engine']) for _ in range(2)];[t.start() for t in ts];[t.join() for t in ts]
assert len(n)==1 and len(up)==1,(n,up)
print('lock OK')
import json
reply={'preloaded_bytes':30<<20,'preload_size':25<<20}
g['get']=lambda u,d=None,t=20:json.dumps(reply)
g['buffer']('a'*40,1,0)
reply={};clock=[0]
class T:
    strftime=staticmethod(time.strftime);sleep=staticmethod(lambda x:None)
    @staticmethod
    def time():clock[0]+=10;return clock[0]
g['time']=T
try:g['buffer']('a'*40,1,0);raise SystemExit('нет ошибки')
except Exception as e:assert 'ни байта' in str(e),e
print('buffer OK')
import io
T=b'd4:infod5:filesld4:pathl5:a.mkveed4:pathl5:b.avieed4:pathl5:c.txteee4:name1:xee'
g['U'].urlopen=lambda *a,**k:io.BytesIO(T)
assert g['count']('https://ok.example/1')==2
print('count OK')
g['keep']({'h:1':{'time':1,'name':'x'}});g['edit']({'op':'bookmark','key':'h:1'});g['edit']({'op':'delete','key':'h:1'})
assert g['library']()[0]['bm'];g['edit']({'op':'unbook','key':'h:1'});assert not g['library']()
print('library OK')
g['site']=lambda p,need='':('https://ok.example','<h1>Имя</h1><table id="details"><tr><td class="header">Раздают</td><td>14</td></tr><tr><td class="header">Качают</td><td>2</td></tr><tr><td class="header">Размер</td><td>8.71 GB  (1 Bytes)</td></tr></table>')
c=g['card'](1);assert (c['s'],c['l'],c['size'],c['title'])==(14,2,'8.71 GB','Имя'),c
print('card OK')
g['site']=lambda p,need='':('https://ok.example','<tr a><a href="/download/%s">d</a><a href="magnet:?x">m</a><a href="/torrent/%s/a">N%s (2026)</a>'%((p.split("/")[3],)*3))
a=g['listing']('',0,0);assert len(a)==7 and a[0]['v'][0]['torrent']=='https://ok.example/download/16',a[0]
print('all OK')
g['time']=time
old=time.time()-10*86400
g['keep']({'a:1':{'time':old},'a:2':{'time':time.time()},'a:3':{'time':old,'bm':True}})
assert g['prune'](7,True)['n']==2;g['prune'](7,False);assert sorted(g['lib']())==['a:2','a:3']
print('prune OK')
