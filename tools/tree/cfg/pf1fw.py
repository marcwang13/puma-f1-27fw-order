REPO='/home/claude/puma-f1-27fw-order'; KEY='pf1-27fw'
TITLE='PUMA F1 27FW 系列樹狀圖'; WM='PUMA F1'; H1='27FW 分站特別版 系列樹狀圖'
LINK='https://marcwang13.github.io/puma-f1-27fw-order/'; PDF='PUMA_F1_27FW_系列樹狀圖.pdf'
ROOT='PUMA F1 27FW'; ROOTSUB='2027 下半季分站特別版'; COLS=2
FOOT='資料來源：PUMA F1 27FW 訂貨系統（原廠 Special Edition H2 商品資料），2026/12 版。建議售價＝台灣建議售價（NTD）。角色標籤為艾盟仕內部整理，供選貨參考。'
T={'Scuderia Ferrari':'法拉利','McLaren':'麥拉倫'}
def series(x): return T[x['sheet']]+' '+x['series'].split('・')[-1]
def intro(name,v): return ''
BOOKS=[dict(k=k,t=f'{z} {k}',sub='Special Edition H2',season='27FW',col=c,lines=[dict(name=z,match=(lambda kk:lambda x:x['sheet']==kk)(k))])
 for k,z,c in [('Scuderia Ferrari','法拉利','#b3121f'),('McLaren','麥拉倫','#d96a00')]]
P={
'法拉利 拉斯維加斯站':dict(role='主力',pos='這次法拉利款最多的一站：T 恤、教練外套與兩位車手帽。',intro='圓領短袖 T 恤、尼龍梭織教練外套，與 Leclerc、Hamilton 車手棒球帽。',key='Leclerc／Hamilton 車手棒球帽'),
'法拉利 新加坡站':dict(role='限定款',pos='Leclerc 車手帽，亞洲站，台灣車迷熟悉。',intro='Charles Leclerc 新加坡站車手棒球帽。'),
'法拉利 巴西站':dict(role='限定款',pos='Hamilton 車手網帽，單一尺寸。',intro='Lewis Hamilton 巴西站車手網帽（Trucker），100% 棉。'),
'麥拉倫 新加坡站':dict(role='主力',pos='麥拉倫款最多的一站：金屬感滿版印花 POLO、車手外套與 Norris、Piastri 帽。',intro='全身金屬感滿版印花、反光箔印贊助商 logo；DryCELL 經編 POLO 與女款短版 T、輕薄梭織車手連帽外套，Piastri（81）、Norris（4）車手帽。',key='Norris／Piastri 車手帽、新加坡站 POLO'),
'麥拉倫 墨西哥站':dict(role='限定款',pos='萬壽菊靈感的 T 恤＋棒球帽成套。',intro='100% 棉 T 恤（正面 México、背面 F1 Ciudad de México 2027 印花）與成套棉斜紋棒球帽。'),
}
