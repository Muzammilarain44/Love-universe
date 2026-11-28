import math, random
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Ellipse, Mesh, Line, Rectangle
from kivy.core.window import Window
from kivy.metrics import dp

class Universe(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.t=0; self.stage=0; self.age=0; self.angle=0; self.drag=None
        r=random.Random(42)
        self.stars=[(r.random(),r.random(),r.uniform(1,3),r.random()*6) for _ in range(150)]
        self.points=[]
        for i in range(900):
            a=r.random()*math.tau; z=r.uniform(-1,1); s=math.sqrt(1-z*z)
            self.points.append((16*math.sin(a)**3*s,(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*s,z*6,r.random()))
        self.title=Label(text='LOVE UNIVERSE',font_size='25sp',bold=True,color=(1,.8,.65,1))
        self.message=Label(text='A little magic, just for you.',font_size='17sp',halign='center',color=(1,.85,.92,1))
        self.button=Button(text='Open the surprise',size_hint=(None,None),background_normal='',background_color=(.65,.12,.35,1),font_size='18sp')
        self.button.bind(on_release=self.advance)
        for w in (self.title,self.message,self.button): self.add_widget(w)
        Clock.schedule_interval(self.tick,1/30)
    def advance(self,*args):
        self.stage=1 if self.stage==0 else 0; self.age=0; self.angle=0
    def on_touch_down(self,touch):
        if super().on_touch_down(touch): return True
        if self.stage==0 and abs(touch.x-self.center_x)<self.width*.4 and abs(touch.y-self.height*.52)<self.height*.2:
            self.advance(); return True
        self.drag=touch.x; return True
    def on_touch_move(self,touch):
        if self.drag is not None: self.angle+=(touch.x-self.drag)*.012; self.drag=touch.x
        return True
    def on_touch_up(self,touch):
        self.drag=None; return super().on_touch_up(touch)
    def tick(self,dt):
        self.t+=min(dt,.1); self.age+=min(dt,.1); w,h=self.size; cx=w/2; cy=h*.53; u=min(w,h)*.024
        self.title.pos=(0,h*.82); self.title.size=(w,h*.1)
        self.message.pos=(w*.05,h*.17); self.message.size=(w*.9,h*.12); self.message.text_size=(w*.9,None)
        self.button.size=(w*.68,dp(48)); self.button.pos=(w*.16,h*.075)
        self.button.opacity=1 if self.stage==0 or self.age>3 else 0; self.button.disabled=self.button.opacity==0
        self.button.text='Open the surprise' if self.stage==0 else 'Replay magic'
        msgs=['You make the universe brighter.','Some connections are written in the stars.','Love is a little magic in every moment.','You are one of a kind.']
        self.message.text='A little magic, just for you.' if self.stage==0 else ('Something beautiful is unfolding...' if self.age<3 else msgs[int((self.age-3)/4)%len(msgs)])
        self.canvas.before.clear()
        with self.canvas.before:
            Color(.035,.012,.075); Rectangle(pos=self.pos,size=self.size)
            for x,y,s,p in self.stars:
                Color(.85,.65,1,.35+.35*math.sin(self.t*1.4+p)); Ellipse(pos=(x*w,y*h),size=(s,s))
            if self.stage==0 or self.age<2.1:
                a=min(1,self.age/1.6) if self.stage else 0
                yy=cy+math.sin(self.t*1.7)*u*.5; ex=w*.32; ey=ex*.59
                fade=1 if not self.stage else min(1,(2.1-self.age)*2)
                def poly(coords,col):
                    Color(*col,fade); Mesh(vertices=[v for x,y in coords for v in (x,y,0,0)],indices=list(range(len(coords))),mode='triangle_fan')
                poly([(cx-ex,yy-ey),(cx+ex,yy-ey),(cx+ex,yy+ey),(cx-ex,yy+ey)],(.72,.24,.43))
                poly([(cx-ex,yy-ey),(cx,yy+ey*.15),(cx+ex,yy-ey)],(.96,.52,.66))
                poly([(cx-ex,yy+ey),(cx+ex,yy+ey),(cx,yy-ey*.35+ey*2.4*a)],(.99,.65,.75))
                Color(1,.77,.37,fade); Line(rectangle=(cx-ex,yy-ey,2*ex,2*ey),width=1.5)
                if a<.4:
                    pts=[]
                    for i in range(65):
                        q=i*math.tau/64; pts.extend([cx+u*.15*16*math.sin(q)**3,yy+u*.15*(13*math.cos(q)-5*math.cos(2*q)-2*math.cos(3*q)-math.cos(4*q))])
                    Color(.8,.05,.22,fade); Mesh(vertices=[v for i in range(0,len(pts),2) for v in (pts[i],pts[i+1],0,0)],indices=list(range(len(pts)//2)),mode='triangle_fan')
            if self.stage and self.age> .6:
                f=min(1,max(0,(self.age-.6)/2.4)); ang=self.t*.55+self.angle; beat=1+.045*math.sin(self.t*5)**6
                projected=[]
                for x,y,z,p in self.points:
                    xx=x*math.cos(ang)+z*math.sin(ang); zz=z*math.cos(ang)-x*math.sin(ang); perspective=55/(55-zz)
                    spread=1+(1-f)*1.8; projected.append((zz,cx+xx*u*.78*perspective*beat*spread,cy+y*u*.78*perspective*beat*spread,p))
                for z,x,y,p in sorted(projected):
                    s=dp(1.5)+p*dp(2); Color(1,.22+p*.53,.48+p*.25,f*(.45+.5*p)); Ellipse(pos=(x-s/2,y-s/2),size=(s,s))
class LoveApp(App):
    def build(self):
        Window.clearcolor=(.035,.012,.075,1); return Universe()
if __name__=='__main__': LoveApp().run()
