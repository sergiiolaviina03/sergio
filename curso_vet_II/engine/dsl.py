"""Mini-lenguaje de escenas. Un elemento visual aparece en la PRÓXIMA frase (say) que se escriba."""
class _I:
    def __init__(s,sc,d): s.sc=sc; s.d=d; sc.items.append(d)
    def hide(s): s.d['hide']=len(s.sc.beats); return s
class Card(_I):
    def line(s,t,red=False,b=False):
        s.d['lines'].append(dict(t=t,show=len(s.sc.beats),red=red,b=b)); return s
class Table(_I):
    def row(s,cells,red=False):
        s.d['rows'].append(dict(c=cells,show=len(s.sc.beats),red=red)); return s
class Chain(_I):
    def step(s,t,red=False):
        s.d['steps'].append(dict(t=t,show=len(s.sc.beats),red=red)); return s
class Img(_I):
    def mark(s,x,y,t,dir='dl',len_=100):
        s.d['marks'].append(dict(x=x,y=y,t=t,dir=dir,len=len_,show=len(s.sc.beats))); return s
class QA(_I):
    def answer(s): s.d['ashow']=len(s.sc.beats); return s
class Mn(_I):
    def part(s,k,v): s.d['parts'].append(dict(k=k,v=v,show=len(s.sc.beats))); return s
class Map(_I):
    def branch(s,t,side,slot,kids=(),w=None):
        b=dict(t=t,side=side,slot=slot,show=len(s.sc.beats),kids=[],**({'w':w} if w else {}))
        s.d['branches'].append(b)
        for k in kids: s._kid(b,k,show=None)
        return b
    def _kid(s,b,k,show):
        if isinstance(k,str): k=dict(t=k)
        else: k=dict(k)
        if show is not None: k['show']=show
        b['kids'].append(k)
    def kid(s,b,k,red=False):
        k=dict(t=k,red=red) if isinstance(k,str) else dict(k)
        k['show']=len(s.sc.beats); b['kids'].append(k); return s
class Scene:
    def __init__(s,title,chapter,color,chapter_title=None):
        s.title=title; s.chapter=chapter; s.color=color; s.items=[]; s.beats=[]; s.ct=chapter_title or title
    def say(s,text,src='',pause=0):
        b=dict(say=text,src=src.split() if src else [])
        if pause: b['pause']=pause
        s.beats.append(b); return len(s.beats)-1
    def _n(s): return len(s.beats)
    def h(s,text,sub=None,area='full'): return _I(s,dict(type='h',text=text,sub=sub,area=area,show=s._n()))
    def sub(s,text,area='full'): return _I(s,dict(type='sub',text=text,area=area,show=s._n()))
    def card(s,title=None,area='full',cls=''): return Card(s,dict(type='list',title=title,lines=[],area=area,cls=cls,show=s._n()))
    def table(s,head,area='full',cls=''): return Table(s,dict(type='table',head=head,rows=[],area=area,cls=cls,show=s._n()))
    def chain(s,area='full'): return Chain(s,dict(type='chain',steps=[],area=area,show=s._n()))
    def img(s,f,cap='',w=800,area='full',h=None): return Img(s,dict(type='img',src='file:///home/user/sergio/curso_vet_II/'+s.dir+'/fuente_img/'+f,cap=cap,w=w,h=h,area=area,marks=[],show=s._n()))
    def alert(s,text,title='ALERTA CLÍNICA',area='full'): return _I(s,dict(type='alert',text=text,title=title,area=area,show=s._n()))
    def note(s,text,area='full'): return _I(s,dict(type='note',text=text,area=area,show=s._n()))
    def qa(s,q,a,area='full'): return QA(s,dict(type='qa',q=q,a=a,area=area,show=s._n(),ashow=10**6))
    def mnemo(s,word,area='full'): return Mn(s,dict(type='mnemo',word=word,parts=[],area=area,show=s._n()))
    def svg(s,svg,w=800,area='full'): return _I(s,dict(type='svg',svg=svg,w=w,area=area,show=s._n()))
    def map(s,center,color,slots=5,**kw): return Map(s,dict(type='map',center=center,color=color,slots=slots,branches=[],show=s._n(),**kw))
    def build(s):
        for it in s.items:
            if it['type']=='qa' and it['ashow']==10**6: it['ashow']=0
        return dict(title=s.title,chapter=s.chapter,chapter_title=s.ct,color=s.color,items=s.items,beats=s.beats)
Scene.dir='T1_Degeneracion_valvular_cronica'
