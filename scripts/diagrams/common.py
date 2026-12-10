"""Hand-authored SVG primitives; outline Japanese text for portable rendering."""
from pathlib import Path
from html import escape
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

BLACK = '#000000'
RED = '#C62828'
GREEN = '#16803C'
FONT = os.environ.get('DIAGRAM_FONT', '/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc')
font = TTFont(FONT, fontNumber=0)
glyphs = font.getGlyphSet()
cmap = font.getBestCmap()
units = font['head'].unitsPerEm

class Drawing:
    def __init__(self, title, height=1120):
        self.height = height
        self.items = [f'<title>{escape(title)}</title>', '<rect width="1200" height="100%" fill="#FFFFFF"/>']
    def add(self, s): self.items.append(s)
    def path(self, d, color=BLACK, width=6, fill='none'):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')
    def line(self,x1,y1,x2,y2,color=BLACK,width=6): self.path(f'M{x1} {y1} L{x2} {y2}',color,width)
    def circle(self,x,y,r,fill='white',width=5):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="black" stroke-width="{width}"/>')
    def text(self,x,y,s,size=28,anchor='start'):
        scale=size/units
        names=[cmap[ord(c)] for c in s]
        length=sum(font['hmtx'][n][0] for n in names)*scale
        if anchor=='middle': x-=length/2
        if anchor=='end': x-=length
        self.add(f'<g aria-label="{escape(s,quote=True)}" fill="black" transform="translate({x} {y}) scale({scale} {-scale})">')
        advance=0
        for name in names:
            pen=SVGPathPen(glyphs); glyphs[name].draw(pen)
            self.add(f'<path transform="translate({advance} 0)" d="{pen.getCommands()}"/>')
            advance+=font['hmtx'][name][0]
        self.add('</g>')
    def header(self,title,subtitle):
        self.text(56,76,title,44)
        self.text(56,126,subtitle,28)
        self.line(56,155,1144,155,width=3)
    def lamp(self,x,y,r=36):
        self.circle(x,y,r)
        a=r*0.70710678
        self.line(x-a,y-a,x+a,y+a,width=5)
        self.line(x-a,y+a,x+a,y-a,width=5)
    def contact(self,x,y): self.circle(x,y,7,width=4)
    def switch_mark(self,x,y,three=False):
        self.circle(x,y,12,'black',3)
        if three: self.text(x+22,y+12,'3',32)
    def legend(self,y):
        self.line(60,y,110,y)
        self.text(126,y+10,'黒：電源側・接地側（L／N）',26)
        self.line(630,y,680,y,RED)
        self.text(696,y+10,'赤：返り線・渡り線',26)
        self.text(60,y+53,'色は学習用の区分です。実際の心線色を指定するものではありません。',26)
    def save(self,name):
        p=Path(__file__).parent / f'{name}.svg'
        p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{self.height}" viewBox="0 0 1200 {self.height}" role="img">'+''.join(self.items)+'</svg>')
        return p
