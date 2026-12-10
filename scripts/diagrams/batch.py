"""Original concept schematics. No exam images or device silhouettes are used.

Coordinates use common.py's outlined Japanese text and electrical primitives.
All schematics use a 1200 x 800 canvas; prototypes retain their approved sizes.
"""
from common import Drawing, BLACK, RED, GREEN, font, cmap, units


def width(s, size):
    return sum(font['hmtx'][cmap[ord(c)]][0] for c in s) * size / units


def txt(d, x, y, s, size=28, anchor='start'):
    w = width(s, size)
    left = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    if left < 54 or left + w > 1146:
        raise ValueError(f'text exceeds margins: {s} ({left:.0f}..{left+w:.0f})')
    d.text(x, y, s, size, anchor)


def rect(d, x, y, w, h):
    d.path(f'M{x} {y} h{w} v{h} h{-w} Z', width=4)


def arrow(d, x1, y1, x2, y2):
    from math import atan2, cos, sin
    d.line(x1, y1, x2, y2, width=4)
    a = atan2(y2-y1, x2-x1)
    for delta in (-0.5, 0.5):
        d.line(x2, y2, x2-18*cos(a+delta), y2-18*sin(a+delta), width=4)


def dot(d, x, y):
    d.circle(x, y, 6, 'black', 3)


def resistor(d, x, y, label='負荷', w=150):
    rect(d, x, y-25, w, 50)
    txt(d, x+w/2, y-48, label, anchor='middle')


def meter(d, x, y, label):
    d.circle(x, y, 42)
    txt(d, x, y+11, label, 30, 'middle')


def earth(d, x, y, color=GREEN):
    d.line(x, y-40, x, y, color)
    for dy, half in [(0, 40), (15, 26), (30, 12)]:
        d.line(x-half, y+dy, x+half, y+dy, color, 5)


def legend(d, red=False, green=False):
    d.line(60, 636, 100, 636)
    txt(d, 112, 646, '黒：電路・記号', 26)
    if red:
        d.line(390, 636, 430, 636, RED)
        txt(d, 442, 646, '赤：返り線・渡り線', 26)
    if green:
        d.line(800, 636, 840, 636, GREEN)
        txt(d, 852, 646, '緑：保護接地 PE', 26)


def note(d, text, y=590):
    txt(d, 600, y, text, 28, 'middle')


def steps(d, labels, y=310):
    count = len(labels)
    boxw = 300 if count == 3 else 225
    for i, label in enumerate(labels):
        x = 60+i*(1080/count)
        rect(d, x, y, boxw, 110)
        for j, line in enumerate(label.split('|')):
            txt(d, x+boxw/2, y+46+j*39, line, 28, 'middle')
        if i < count-1:
            arrow(d, x+boxw+10, y+55, x+1080/count-12, y+55)


def switch(d, x, y, closed=False):
    d.line(x, y, x+80, y if closed else y-42, width=5)
    d.contact(x, y)
    d.contact(x+80, y)


def outlet(d, x, y, annotation='2'):
    r = 36
    d.circle(x,y,r)
    d.path(f'M{x} {y-r} A{r} {r} 0 0 0 {x} {y+r} Z', width=3, fill=BLACK)
    for dy in [-12, 12]:
        d.line(x, y+dy, x+34, y+dy, width=5)
    txt(d, x+55, y+45, annotation, 28)


def basic(d, earth_wire=False, counts=False):
    txt(d, 75, 280, 'L', 32)
    txt(d, 75, 475, 'N', 32)
    d.line(125,270,360,270)
    switch(d,360,270)
    d.path('M440 270 H950 V334',RED)
    d.lamp(950,370)
    d.path('M125 465 H950 V406')
    txt(d,400,215,'片切スイッチ',28,'middle')
    txt(d,680,245,'返り線',28,'middle')
    txt(d,1040,330 if earth_wire else 380,'電灯',28,'middle')
    if earth_wire:
        txt(d,75,560,'PE',30)
        d.line(145,550,1080,550,GREEN)
        d.line(1080,550,1080,425,GREEN)
        d.contact(1080,425)
        txt(d,1050,405,'接地端子',26,'middle')
        txt(d,600,598,'NとPEは役割の異なる導体',28,'middle')
    elif counts:
        for x,y,up,down in [(260,270,'Lの接続群','電源・SW送り：2本'),(700,270,'返り線の接続群','SW返り・電灯：2本'),(650,465,'Nの接続群','電源・電灯：2本')]:
            dot(d,x,y)
            txt(d,x,y+70,up,26,'middle')
            txt(d,x,y+110,down,26,'middle')
    else:
        txt(d,600,560,'① N → 電灯　② L → スイッチ　③ 返り線 → 電灯',28,'middle')
    legend(d,red=True,green=earth_wire)


def four(d):
    txt(d,75,290,'L',30); txt(d,75,555,'N',30)
    d.line(110,280,200,280)
    d.line(200,280,310,240,width=5)
    d.line(310,240,480,240,RED); d.line(310,380,480,380,RED)
    # Four-way drawn in the straight state. Terminal groups are 1/3 and 2/4.
    d.line(480,240,680,240,width=5); d.line(480,380,680,380,width=5)
    d.line(680,240,830,240,RED); d.line(680,380,830,380,RED)
    d.line(940,280,830,240,width=5)
    d.path('M940 280 H1060 V374',RED)
    d.lamp(1060,410); d.path('M110 545 H1060 V446')
    for x,y,label in [(200,280,'0'),(310,240,'1'),(310,380,'3'),(480,240,'1'),(480,380,'3'),(680,240,'2'),(680,380,'4'),(830,240,'1'),(830,380,'3'),(940,280,'0')]:
        d.contact(x,y); txt(d,x,y-20,label,26,'middle')
    txt(d,255,450,'3路 A',28,'middle')
    txt(d,580,450,'4路（直結状態）',28,'middle')
    txt(d,885,450,'3路 B',28,'middle')
    txt(d,580,495,'切替で 1－4 ／ 3－2 の交差状態になる',28,'middle')
    legend(d,red=True)


def ground_circuit(d, kind):
    txt(d,90,270,'L',30); txt(d,90,390,'N',30)
    d.path('M130 260 H650 V320')
    d.path('M130 380 H900 V320 H850')
    rect(d,600,220,360,230)
    resistor(d,650,320,'機器内部',200)
    txt(d,780,425,'金属製外箱',30,'middle')
    d.contact(960,420); d.path('M967 420 H1050 V540',GREEN)
    earth(d,1050,580)
    txt(d,750,520,'接地端子 → PE → 接地極',28,'middle')
    if kind=='d-earth':
        txt(d,70,530,'D種：300V以下',30)
        txt(d,70,580,'原則 100Ω以下',30)
    elif kind=='c-earth':
        txt(d,70,530,'C種：300V超',30)
        txt(d,70,580,'原則 10Ω以下',30)
    else:
        txt(d,70,540,'N：通常の負荷電流',28)
        txt(d,70,584,'PE：保護のための導体',28)
    legend(d,green=True)


def measure(d, mode):
    # A and V have distinct insertion topology; all instruments are symbolic.
    txt(d,75,270,'電源',28)
    if mode=='current':
        d.line(130,300,358,300); meter(d,400,300,'A'); d.line(442,300,780,300)
        resistor(d,780,300,'負荷',190); d.path('M970 300 H1060 V490 H130 V300')
        note(d,'電流計 A は回路に直列に入れる',575)
    else:
        d.line(130,300,760,300); resistor(d,760,300,'負荷',210)
        d.path('M970 300 H1060 V520 H130 V300')
        d.path('M680 300 V420 H778'); d.path('M862 420 H1030 V300')
        meter(d,820,420,'V')
        dot(d,680,300); dot(d,1030,300)
        note(d,'電圧計 V は負荷の両端へ並列に接続する',590)


def clamp_diagram(d):
    txt(d,75,260,'L',30); txt(d,75,460,'N',30)
    d.path('M120 250 H960 V300'); d.path('M120 450 H960 V400')
    rect(d,880,300,160,100)
    txt(d,960,362,'負荷',30,'middle')
    d.circle(450,250,65); txt(d,450,262,'',30)
    d.path('M450 315 V350 H620'); meter(d,665,350,'A')
    txt(d,450,195,'負荷電流：1本を挟む',30,'middle')
    note(d,'往復線をまとめて挟むと負荷電流は打ち消される',555)
    note(d,'漏れ電流の測定とは目的・計器の感度が異なる',605)


def insulation(d, terminals=False):
    txt(d,95,215,'停電・無電圧確認後の模式図',30)
    meter(d,280,360,'MΩ')
    d.path('M280 318 V260 H760')
    d.path('M280 402 V520 H880',GREEN)
    txt(d,350,245,'L：対象電路へ',28)
    txt(d,350,562,'E：大地側へ',28)
    resistor(d,760,260,'対象電路',180)
    d.line(940,260,1020,260)
    d.path('M880 520 H1020 V545',GREEN); earth(d,1020,585)
    # A dashed barrier is the insulation, not a conductive connection.
    for y in range(330,470,30): d.line(880,y,880,y+12,width=3)
    txt(d,720,410,'絶縁',30,'middle')
    txt(d,620,600,'G：表面漏れの影響を除く端子（搭載機種）' if terminals else '直流試験電圧を加え、微小電流から抵抗を求める',26,'middle')
    legend(d,green=True)

def build(cid, c):
    d = Drawing(c['title'],height=800)
    d.header(c['title'],'学習用模式図｜器具の外形・実際の寸法や心線色は省略')
    caption = draw(d,cid)
    d.line(56,680,1144,680,width=3)
    txt(d,600,737,caption,28,'middle')
    txt(d,1144,780,cid,26,'end')
    return d.save(cid)


def draw(d, cid):
    if cid in ('multi-basic','multi-earth','multi-count'):
        basic(d, cid=='multi-earth',cid=='multi-count')
        return {'multi-basic':'電源・負荷・スイッチの端子を導体ごとに結ぶ',
                'multi-earth':'接地側 N と保護接地 PE を分けて接続する',
                'multi-count':'この例は3接続群・各2本。実際は送り線なども加算する'}[cid]
    if cid=='multi-four':
        four(d)
        return '3路の間に4路を入れ、渡り線2本の接続を切り替える'
    if cid=='drawing-notes':
        steps(d,['共通条件|電線・施工方法','個別条件|場所・器具仕様','適用条件|両方を照合'])
        note(d,'VVF 2.0-3C → 種類・導体径・心数を分けて読む')
        return '省略された条件は共通注意事項へ戻って確認する'
    if cid=='drawing-route':
        txt(d,160,260,'盤 A・回路1',30,'middle')
        d.path('M130 300 H600 V420 H1030')
        dot(d,600,300); d.line(600,300,990,300)
        d.lamp(1030,420); d.lamp(990,300)
        d.circle(600,420,30); txt(d,600,432,'①',28,'middle')
        txt(d,360,355,'電源まで追う',28,'middle')
        txt(d,790,485,'①から負荷まで追う',28,'middle')
        note(d,'番号 → 回路 → 器具 → 電源の対応を照合する')
        return '指定番号と回路番号を区別して経路を確認する'
    if cid in ('drawing-material','metal-conduit'):
        for y,label in [(290,'管相互：カップリング'),(480,'管と箱：コネクタ')]:
            d.line(100,y-20,440,y-20); d.line(100,y+20,440,y+20)
            rect(d,440,y-40,140,80)
            if y==290:
                d.line(580,y-20,1050,y-20); d.line(580,y+20,1050,y+20)
            else:
                rect(d,580,y-90,470,180)
            txt(d,600,y-(115 if y==480 else 80),label,30,'middle')
        return '附属品は接続する対象と施工機能で選ぶ'
    if cid in ('drawing-tool','crimper'):
        steps(d,['接続構成|材質・太さ・本数','工具・ダイス|表示と適合範囲','圧着後|刻印と接続確認'])
        note(d,'リングスリーブ → 適合するリングスリーブ用圧着工具')
        return '工具は柄の色だけでなく用途と適合範囲で判断する'
    if cid=='drawing-count':
        outlet(d,240,330,'2'); txt(d,240,455,'器具：1個',32,'middle')
        txt(d,240,510,'差込口：2口',30,'middle')
        for i,label in enumerate(['L','N','PE']):
            y=265+i*85
            d.line(580,y,1000,y,GREEN if label=='PE' else BLACK)
            txt(d,1030,y+10,label,28)
        txt(d,800,545,'この例の導体：3本',30,'middle')
        legend(d,green=True)
        return '器具数・口数・導体数を別々に数える'
    if cid=='drawing-review':
        steps(d,['指定場所|図面番号を照合','問いの向き|適切・不適切','接続と仕様|経路を再確認'])
        note(d,'電源 → 開閉器 → 負荷 → 戻りの順にたどる')
        return '答えと図面上の根拠を一つずつ対応させる'
    if cid=='symbol-light':
        d.lamp(260,330,55); d.circle(800,330,55); txt(d,800,343,'DL',32,'middle')
        txt(d,260,455,'電灯の基本記号',30,'middle')
        txt(d,800,455,'DL：ダウンライトの傍記例',28,'middle')
        note(d,'取付方法や器具の詳細は図面の凡例で確認する')
        return '記号の形と付記文字を組み合わせて器具を読む'
    if cid=='symbol-switch':
        for x,suffix,label in [(230,'','片切'),(600,'3','3路'),(970,'4','4路')]:
            d.switch_mark(x,320)
            if suffix: txt(d,x+25,333,suffix,32)
            txt(d,x,440,label,32,'middle')
        note(d,'3路2個：2か所操作　／　3路＋4路＋3路：3か所操作')
        return '添字の3・4は器具の個数ではなくスイッチの種類を表す'
    if cid=='symbol-route':
        for y,label,dash in [(240,'天井隠ぺい配線',None),(350,'床隠ぺい配線','28 18'),(460,'露出配線','4 14')]:
            if dash:
                seg, gap = map(int,dash.split())
                for x in range(100,560,seg+gap):
                    d.line(x,y,min(x+seg,560),y,width=5)
            else: d.line(100,y,560,y,width=5)
            txt(d,650,y+12,label,32)
        note(d,'線種は敷設方法を示す。図面固有の凡例も確認する')
        return '同じ経路でも線種によって敷設場所・方法が異なる'
    if cid=='symbol-machine':
        meter(d,240,320,'M'); txt(d,240,445,'電動機',30,'middle')
        meter(d,600,320,'Wh'); txt(d,600,445,'電力量計',30,'middle')
        earth(d,960,330,BLACK); txt(d,960,445,'接地',30,'middle')
        note(d,'盤名・回路番号・電圧・相数は傍記と盤図で確認')
        return '機器記号と接続先の表示を合わせて読む'
    if cid=='symbol-wire':
        txt(d,600,300,'VVF　2.0　－　3C',44,'middle')
        for x,label,sub in [(300,'VVF','ケーブルの種類'),(600,'2.0','導体直径 2.0mm'),(900,'3C','心数 3本')]:
            arrow(d,x,340,x,405)
            txt(d,x,460,sub,28,'middle')
        note(d,'単線の mm（直径）と、より線の mm²（断面積）を区別')
        return '電線の表記は種類・太さ・本数に分けて読む'
    if cid=='polarity':
        for y,label in [(280,'非接地側 L → 中心接触片'),(470,'接地側 N → 受金ねじ部')]:
            txt(d,100,y,label,32)
            d.line(100,y+40,1040,y+40)
            d.contact(1040,y+40)
        note(d,'ランプレセプタクルの電気的な接続先を示す')
        return '接地側の指定は W 表示などと器具構造で確認する'
    if cid=='voltage-measure':
        for x,top,bottom,value in [(230,'L1','N','100V'),(600,'N','L2','100V'),(970,'L1','L2','200V')]:
            txt(d,x,230,top,32,'middle')
            txt(d,x,570,bottom,32,'middle')
            d.line(x,270,x,348); meter(d,x,390,'V'); d.line(x,432,x,510)
            d.contact(x,270); d.contact(x,510)
            txt(d,x+65,402,value,28)
        note(d,'各図は2点間への電圧計の接続を示す',625)
        return '単相3線式は L－N 間100V、L1－L2 間200V'
    if cid=='tester':
        steps(d,['測定量を選ぶ|V・A・Ω','端子を選ぶ|表示と定格を確認','レンジを選ぶ|測定条件に合わせる'])
        note(d,'抵抗測定：停電・残留電荷の影響除去後に行う')
        return '測定量・端子・レンジを測定のたびに確認する'
    if cid=='clamp':
        clamp_diagram(d)
        return '負荷電流は原則として導体1本をクランプして測る'
    if cid in ('megger','megger-terminals'):
        insulation(d,cid=='megger-terminals')
        return '絶縁抵抗は停電した対象へ適切な試験電圧を加えて測る'
    if cid=='kirchhoff':
        arrow(d,130,350,550,350); dot(d,550,350)
        arrow(d,550,350,930,230); arrow(d,550,350,930,490)
        txt(d,300,300,'5A',36,'middle'); txt(d,800,220,'2A',36,'middle')
        txt(d,800,530,'3A',36,'middle')
        note(d,'流入 5A ＝ 流出 2A ＋ 3A')
        return '接続点では流れ込む電流と流れ出す電流の合計が等しい'
    if cid=='switch-circuit':
        d.line(130,380,450,380); resistor(d,450,380,'抵抗 R',250); d.line(700,380,1050,380)
        d.path('M320 380 V260 H560'); switch(d,560,260,True); d.path('M640 260 H840 V380')
        dot(d,320,380); dot(d,840,380)
        txt(d,600,215,'閉じた理想スイッチ',30,'middle')
        note(d,'導線で抵抗の両端がつながると、抵抗の電圧は0V')
        return 'スイッチの開閉後に同電位の点をまとめて回路を整理する'
    if cid=='service':
        steps(d,['電力系統|引込線','建物の引込口|引込口配線','分電盤|屋内配線'])
        note(d,'責任分界点は供給条件・図面の指定で確認する')
        return '引込線から分電盤まで、位置と配線区分を追う'
    if cid in ('branch-basic','dedicated'):
        rect(d,90,260,250,280); txt(d,215,370,'分電盤',34,'middle')
        txt(d,215,430,'主幹',28,'middle')
        for y,label in [(280,'照明回路'),(410,'コンセント回路'),(540,'専用回路')]:
            d.line(340,y,550,y); rect(d,550,y-28,130,56); d.line(680,y,790,y)
            txt(d,900,y+10,label,28,'middle')
        txt(d,615,220,'分岐遮断器',28,'middle')
        return '分岐回路ごとに負荷と保護装置の対応を確認する'
    if cid=='breaker-wire':
        steps(d,['遮断器|種類・定格電流','電線|種類・太さ','適合判定|規定表と条件'])
        note(d,'遮断器の定格が大きすぎると、電線を保護できない')
        return '遮断器と電線は過熱を防ぐ組合せで選ぶ'
    if cid=='outlet-rating':
        outlet(d,250,340,'15A')
        txt(d,250,485,'コンセントの定格',28,'middle')
        arrow(d,470,340,610,340)
        rect(d,650,260,400,170)
        txt(d,850,320,'分岐回路の種類',30,'middle')
        txt(d,850,380,'電圧・保護装置',30,'middle')
        note(d,'数字をそろえるだけでなく、施設条件との適合を確認')
        return 'コンセントは回路と使用する負荷の定格に合わせる'
    if cid in ('motor','phase-check'):
        for row,title,labels in [(0,'通常の接続',['U','V','W']),(1,'2線を交換',['V','U','W'])]:
            y=250+row*250
            txt(d,80,y-40,title,30)
            for i,label in enumerate(labels):
                xx=200+i*280
                txt(d,xx,y,'L'+str(i+1),28,'middle')
                arrow(d,xx,y+20,xx,y+75)
                txt(d,xx,y+120,label,32,'middle')
            txt(d,1040,y+65,'逆転' if row else '正転',32,'middle')
        return '三相電源の2線を入れ替えると回転が反転する（停電作業）'
    if cid=='mccb':
        for x,label,elems in [(290,'2P1E',[True,False]),(850,'2P2E',[True,True])]:
            txt(d,x,230,label,36,'middle')
            for i,has in enumerate(elems):
                y=310+i*150
                d.line(x-170,y,x-70,y); switch(d,x-70,y)
                d.line(x+10,y,x+70,y)
                if has: rect(d,x+70,y-25,55,50)
                else: d.line(x+70,y,x+125,y)
                d.line(x+125,y,x+170,y)
            txt(d,x,560,'2極・'+str(sum(elems))+'素子',30,'middle')
        note(d,'四角：過電流検出素子（機能を示す模式図）',620)
        return 'Pは開閉する極数、Eは過電流を検出する素子数'
    if cid=='switch-outlet':
        d.switch_mark(250,310); txt(d,250,445,'スイッチ：負荷を開閉',28,'middle')
        outlet(d,850,310,'E'); txt(d,850,445,'コンセント：電源を供給',28,'middle')
        note(d,'接地極付き E と接地端子付き ET は機能を分けて読む')
        return '開閉と給電の機能、定格、接地の表示を照合する'
    if cid=='iv':
        for x in [330,850]:
            d.circle(x,330,80); d.circle(x,330,30,'black')
        txt(d,330,475,'導体＋絶縁被覆',30,'middle')
        txt(d,850,475,'外装シースなし',30,'middle')
        note(d,'IVは通常、管など適切な保護の中へ収める')
        return '電線の絶縁被覆とケーブルの外装シースを区別する'
    if cid=='connectors':
        rect(d,220,260,180,230)
        for x in [265,350]: d.line(x,180,x,440)
        txt(d,310,560,'スリーブ：指定工具で圧着',28,'middle')
        rect(d,770,260,250,230)
        for x in [825,900,975]:
            d.line(x,180,x,420); d.contact(x,420)
        txt(d,870,560,'差込形：奥まで挿入',28,'middle')
        return '電線の材質・太さ・本数と接続器具の適合を確認する'
    if cid=='boxes':
        rect(d,410,240,400,300)
        d.line(100,340,570,340); d.path('M570 340 V440 H1050'); dot(d,570,340)
        d.line(570,340,1050,340)
        txt(d,610,210,'接続部を収容する箱',30,'middle')
        for x in [250,940]:
            d.path(f'M{x-25} 305 V375 H{x+25} V305',width=4)
        note(d,'サドル等で支持し、接続部は点検可能に保つ',610)
        return 'ボックスは接続部を収容し、支持材は配線を保持する'
    if cid=='meters':
        measure(d,'voltage')
        return 'Vは並列、Aは直列、Ωは停電した対象へ接続する'
    if cid=='splice':
        steps(d,['導体の状態|傷・素線切れ確認','指定方法で接続|緩み・抵抗増を防止','絶縁と確認|接続部を保護'])
        note(d,'ねじり合わせるだけでは適切な電線接続にならない')
        return '導電性・機械的強度・絶縁性能をそろえて確保する'
    if cid=='sleeve-size':
        for x,r in [(200,20),(300,20),(400,28)]: d.circle(x,320,r,'black')
        txt(d,300,435,'太さと本数を集計',30,'middle')
        arrow(d,500,320,650,320)
        rect(d,710,230,340,210)
        txt(d,880,300,'① スリーブサイズ',28,'middle')
        txt(d,880,380,'② ダイスの刻印',28,'middle')
        note(d,'構成表でサイズと刻印をそれぞれ判定する')
        return 'スリーブの大きさと圧着刻印を別々に確認する'
    if cid=='terminal':
        d.circle(370,350,90); d.line(320,350,420,350,width=5)
        d.path('M150 500 H350 Q500 500 500 350 Q500 220 370 220 Q240 220 240 350',width=6)
        arrow(d,310,190,405,190)
        txt(d,370,590,'時計回りに締めるねじの模式例',28,'middle')
        txt(d,850,300,'締付方向に輪を沿わせる',28,'middle')
        txt(d,850,385,'被覆をかみ込ませない',28,'middle')
        txt(d,850,470,'導体を過度に露出させない',28,'middle')
        return 'ねじ端子の構造に合う端末処理と締付けを行う'
    if cid=='cord':
        rect(d,640,250,420,300)
        d.path('M120 350 H700 V320 H950'); d.path('M120 410 H750 V450 H950')
        rect(d,680,300,100,160)
        d.contact(950,320); d.contact(950,450)
        txt(d,730,220,'張力止め',30,'middle')
        txt(d,970,510,'端子',28,'middle')
        arrow(d,300,500,170,500)
        txt(d,330,510,'引張力',28)
        return 'コードの引張力が端子へ直接伝わらないようにする'
    if cid=='waterproof':
        rect(d,400,270,400,250)
        d.path('M400 400 H320 V565 Q320 610 270 610 Q220 610 220 565 V480')
        arrow(d,170,200,170,280); arrow(d,900,200,900,280)
        txt(d,600,370,'防雨・防水の仕様',30,'middle')
        txt(d,600,435,'引込口・ふたの施工',30,'middle')
        txt(d,330,650,'引込口の保護と水がたまらない配置を確認',28)
        return '屋外器具は場所の条件と器具の仕様を対応させる'
    if cid in ('metal-work','plastic-work','flexible-work','duct-work'):
        conduit_work(d,cid)
        return {'metal-work':'管内では接続せず、管端の保護と電気的連続性を確保する',
                'plastic-work':'管と附属品の適合、支持、伸縮への配慮を確認する',
                'flexible-work':'適合する附属品を使い、必要な電気的連続性を保つ',
                'duct-work':'収容条件、支持、ふた、金属部分の接続を確認する'}[cid]
    if cid in ('d-earth','c-earth','earth-wire'):
        ground_circuit(d,cid)
        return {'d-earth':'D種は原則100Ω以下。緩和・省略は条件を一組で確認',
                'c-earth':'300VちょうどはD種の範囲。C種は300Vを超える場合',
                'earth-wire':'接地端子から接地極まで、断線・腐食を防いで接続する'}[cid]
    if cid=='earth-omit':
        d.path('M170 250 H430 V510 H170 Z',width=5)
        rect(d,220,300,160,160)
        txt(d,300,580,'二重絶縁の表示',30,'middle')
        rect(d,610,270,470,230)
        txt(d,845,335,'機器構造・電圧・設置場所',28,'middle')
        txt(d,845,405,'省略条件をすべて照合',28,'middle')
        arrow(d,460,380,575,380)
        return '省略は規定の条件を満たす場合に限り判断する'
    if cid=='leak-protection':
        rect(d,130,250,350,200); txt(d,305,325,'漏電遮断器',32,'middle')
        txt(d,305,390,'漏れを検出して遮断',28,'middle')
        rect(d,690,250,350,200); txt(d,865,325,'保護接地',32,'middle')
        txt(d,865,390,'外箱の電位上昇を抑制',28,'middle')
        txt(d,585,365,'＋',44,'middle')
        note(d,'保護の働きが異なるため、併用条件を確認する')
        return '漏電遮断器を設けても接地が一律に不要になるわけではない'
    if cid=='shock':
        steps(d,['開路|電源を切る','誤投入防止|再通電を防ぐ','検電|無電圧を確認'])
        note(d,'別回路からの給電も含め、作業対象で確認する')
        return '停電を基本とし、作業対象の無電圧を確かめる'
    if cid=='visual':
        rect(d,430,260,300,230)
        for x in [200,970]:
            d.line(x-100,350,x+100,350); d.contact(x,350)
        txt(d,200,470,'電線の傷',30,'middle')
        txt(d,580,330,'器具の破損',30,'middle')
        txt(d,580,415,'表示・使用環境',28,'middle')
        txt(d,970,470,'接続部の緩み',28,'middle')
        note(d,'外観が正常でも絶縁不良などは測定で確認する')
        return '傷・破損・緩み・過熱・接地線・表示を点検する'
    if cid=='continuity':
        meter(d,240,360,'Ω')
        d.path('M240 318 V250 H630'); switch(d,630,250,True)
        d.path('M710 250 H1000 V510 H240 V402')
        txt(d,670,210,'停電した対象のスイッチ',28,'middle')
        note(d,'閉：導通あり　／　開：導通なし',600)
        return '導通はつながりの確認であり、許容電流や絶縁の保証ではない'
    if cid=='current-measure':
        measure(d,'current')
        return '交流の有効電力は電圧・電流だけでなく力率も関係する'
    if cid=='sequence':
        steps(d,['図面照合|目視点検','導通・絶縁|接地等を測定','記録・再確認|安全確保後に通電'])
        note(d,'記録：計器／測定箇所／接続条件／測定値')
        return '測定値は測定条件と一緒に記録する'
    if cid=='megger-setup':
        steps(d,['停電・検電|無電圧を確認','機器を切離し|損傷のおそれを除く','測定範囲を設定|開閉器状態を確認'])
        note(d,'測定後は残留電荷を放電し、復旧前に接続を確認')
        return '対象の範囲と接続条件を決めてから絶縁抵抗を測る'
    if cid=='fault-location':
        txt(d,150,250,'電源側',30,'middle'); d.path('M150 280 H440 V540')
        for y,label in [(310,'分岐A'),(500,'分岐B')]:
            dot(d,440,y); d.line(440,y,560,y); switch(d,560,y)
            d.line(640,y,850,y); resistor(d,850,y,label,190)
        note(d,'分岐・接続機器を順に切り離し、測定値の変化を見る',620)
        return '配線と負荷を分けて確認し、不良の範囲を絞る'
    if cid in ('earth-meter','earth-layout'):
        earth_layout(d)
        return '3極法は E：被測定極、P：電位補助極、C：電流補助極'
    if cid=='earth-voltage':
        steps(d,['測定前|地電圧を確認','測定系を点検|電池・線・補助極','安定性を確認|接続と配置を見直す'])
        note(d,'指示が不安定 → 接地極の不良と即断しない')
        return '地電圧や測定系の不具合は接地抵抗の測定を妨げる'
    if cid=='earth-result':
        for y,title,value in [(280,'D種（原則）','100Ω以下'),(430,'C種（原則）','10Ω以下')]:
            txt(d,170,y,title,32); arrow(d,500,y-12,660,y-12)
            txt(d,790,y,value,36)
        note(d,'緩和の適用は地絡時の自動遮断装置などの条件を確認')
        return '測定値をΩにそろえ、接地工事の種類と保護条件で判定する'
    if cid=='troubleshoot':
        txt(d,600,230,'遮断器が動作',34,'middle')
        for x,label in [(240,'過負荷'),(600,'短絡'),(960,'漏電')]:
            arrow(d,600,260,x,340)
            rect(d,x-145,370,290,100); txt(d,x,430,label,32,'middle')
        note(d,'負荷や特定機器を安全に切り分け、原因を確認する')
        return '原因不明のまま遮断器を繰り返し投入しない'
    if cid=='minor-work':
        steps(d,['対象の作業|接続先と作業内容','法令の列挙|軽微な工事を照合','資格の要否|適用範囲を確認'])
        note(d,'コードへの差込接続器取付けと屋内固定配線を区別')
        return '器具の大きさや作業時間だけで軽微な工事と判断しない'
    if cid=='technical-earth':
        steps(d,['機器の条件|電圧・外箱・場所','原則の規定|接地種類と抵抗値','ただし書|緩和・省略を照合'])
        note(d,'条件の一部だけで、緩和・省略を適用しない')
        return '接地の原則と例外は、それぞれの適用条件まで読む'
    raise ValueError(f'No authored diagram for {cid}')


def conduit_work(d,cid):
    rect(d,470,250,260,280)
    if cid=='flexible-work':
        for x in range(130,450,25): d.path(f'M{x} 310 l15 15 l-15 15 l15 15 l-15 15',width=3)
    else:
        d.line(100,320,470,320,width=5); d.line(100,380,470,380,width=5)
    d.line(730,320,1080,320,width=5); d.line(730,380,1080,380,width=5)
    d.path('M100 350 H600 V450 H1080',width=5); dot(d,600,450)
    txt(d,600,220,'接続部は箱内',30,'middle')
    if cid=='metal-work':
        txt(d,270,480,'管端のばりを除去',28,'middle')
        txt(d,920,480,'接続・接地を確認',28,'middle')
    elif cid=='plastic-work':
        txt(d,260,480,'種類を合わせる',28,'middle')
        txt(d,920,480,'支持・伸縮に配慮',28,'middle')
    elif cid=='flexible-work':
        txt(d,260,480,'過度な曲げを避ける',28,'middle')
        txt(d,920,480,'附属品の適合',28,'middle')
    else:
        txt(d,260,480,'収容条件を確認',28,'middle')
        txt(d,920,480,'ふた・支持を確認',28,'middle')
    note(d,'線は導体と保護経路の関係を示す模式図',615)


def earth_layout(d):
    rect(d,100,200,1000,180)
    txt(d,600,260,'接地抵抗計（3極法）',32,'middle')
    for x,label,description in [(220,'E','E：被測定極'),(620,'P','P：電位補助極'),(1020,'C','C：電流補助極')]:
        txt(d,x,350,label,30,'middle')
        d.line(x,380,x,610,width=4)
        txt(d,x,660,description,26,'middle')
    d.line(80,550,1120,550,width=3)
    txt(d,420,450,'一直線上に配置',28,'middle')
    txt(d,830,450,'間隔は取扱条件を確認',26,'middle')
