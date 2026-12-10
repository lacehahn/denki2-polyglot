"""Four wall-mounted outlet symbols, independently constructed from geometry."""
from common import Drawing

def build():
    d=Drawing('コンセントの図記号',700)
    d.header('コンセントの図記号','壁付の基本形 ＋ 傍記で、口数・機能を読み分ける')
    for x,code,name,sub in [(170,'2','コンセント','2口'),(450,'3','コンセント','3口'),(730,'E','接地極付','コンセント'),(1010,'LK','抜止形','コンセント')]:
        # Wall on the left: left semicircle filled, two bars in the open half.
        y=310; r=46
        d.circle(x,y,r)
        d.path(f'M{x} {y-r} A{r} {r} 0 0 0 {x} {y+r} Z',width=0,fill='black')
        d.line(x,y-16,x+43,y-16,width=5)
        d.line(x,y+16,x+43,y+16,width=5)
        d.text(x+61,y+40,code,36)
        d.text(x,428,name,30,'middle')
        d.text(x,472,sub,30,'middle')
    d.line(56,535,1144,535,width=3)
    d.text(60,589,'2・3：口数　　E：接地極付　　LK：抜止形',30)
    d.text(60,640,'左の塗りつぶしは壁側。E（接地極）と ET（接地端子）は区別する。',26)
    return d.save('symbol-outlet')

if __name__=='__main__': build()
