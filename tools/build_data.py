# PUMA F1 27FW 坐定單（Ferrari＋McLaren Replica／Fanwear Special Edition H2）：
# 從台幣定價 Excel＋兩本原廠型錄 PDF 產生 data.js、imgs.js、rp.js、big/。
# 來源（不進 git，放 sources/）：
#   f1.xlsx  ＝ Drive「New 27FW_Ferrari&McLaren RPFW SE H2」的「27FW_Ferrari&McLaren RPFW SE H2_NTD Pricing.xlsx」
#   sf.pdf   ＝「27AW Scuderia Ferrari Replica Specials_No Prices.pdf」
#   mcl.pdf  ＝「27AW McLaren Replica Fanwear Specials H2_No Prices.pdf」
#   hi/      ＝ pdftoppm -r 120 -jpeg sf.pdf hi/sf；pdftoppm -r 120 -jpeg mcl.pdf hi/mcl
# 用法：python3 tools/build_data.py sources
import sys, os, re, json, hashlib, io, base64, datetime, subprocess, glob
import openpyxl
from PIL import Image

SRC = sys.argv[1] if len(sys.argv) > 1 else 'sources'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
ZH = json.load(open(R + 'tools/zh.json'))
HI = os.path.join(SRC, 'hi')

TEAM = {'Scuderia Ferrari': 'Scuderia Ferrari', 'McLaren F1 Team': 'McLaren'}
GEN = {'MEN': '男', 'WOMEN': '女', 'UNISEX': '中性'}
COLOR_ZH = {'puma black': '黑', 'puma white': '白', 'toasted almond-chocolate': '杏仁棕／巧克力'}
SZ_ORDER = ['XXS', 'XS', 'S', 'M', 'L', 'XL', 'XXL', '3XL', 'ONE SIZE']
# 分站（特別版）：從英文品名判斷
GP = [('SINGAPORE', '新加坡站'), ('VEGAS', '拉斯維加斯站'), ('BRAZIL', '巴西站'), ('MEXICO', '墨西哥站')]
GP_ORDER = [g for _, g in GP]

def cat_zh(cat, sub, name):
    s = ((cat or '') + ' ' + (sub or '')).lower(); n = name.lower()
    if 'trucker' in n: return '網帽'
    if 'cap' in s: return '棒球帽'
    if 'polo' in s: return 'POLO衫'
    if 'hood' in s: return '連帽外套'
    if 'coach' in s: return '外套'
    if 'shortsleeve' in s or 'tee' in n: return 'T恤'
    return sub

# ---------- 型錄：每頁的款號 ----------
PAGES = {}  # 款號 → (deck, 頁, 英文說明)
for deck in ['sf', 'mcl']:
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', f'{SRC}/{deck}.pdf'], capture_output=True, text=True).stdout).group(1))
    for p in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), f'{SRC}/{deck}.pdf', '-'], capture_output=True, text=True).stdout
        m = re.search(r'ITEM NUMBER:\s*(\d{9})', t)
        if not m or m.group(1) in PAGES: continue
        # 英文規格：從 LAUNCH DATE 到色名
        body = t[t.index('LAUNCH'):] if 'LAUNCH' in t else t
        body = re.sub(r'\n\s*\d{2}\s+(SCUDERIA FERRARI|MCLAREN RACING).*', '', body, flags=re.S)
        body = '\n'.join(re.sub(r'\s{2,}', ' ', x).strip() for x in body.split('\n') if x.strip() and x.strip() not in ('•', '-'))
        PAGES[m.group(1)] = (deck, p, body)

def page_file(deck, p):
    fs = glob.glob(f'{HI}/{deck}-*{p}.jpg')
    fs = [f for f in fs if int(re.search(r'-(\d+)\.jpg$', f).group(1)) == p]
    return fs[0]

# ---------- Excel ----------
wb = openpyxl.load_workbook(os.path.join(SRC, 'f1.xlsx'), data_only=True)
groups = {}
for ws in wb:
    hdr = None
    for r in ws.iter_rows(values_only=True):
        if r[0] == 'Brand': hdr = [str(x or '').split('\n')[0] for x in r]; continue
        if not hdr or not r[0] or not r[9]: continue
        ix = hdr.index
        art = str(r[ix('Article No.')]); k = art[:12]
        g = groups.setdefault(k, dict(team=TEAM.get(r[0], r[0]), line=r[1], gen=GEN.get(str(r[5]).upper(), '中性'), ptype=r[6],
                                      cat=r[7], sub=r[8], art9=art[:9], cc=art[9:12], name=r[ix('Description')], color=r[ix('Color')],
                                      launch=r[ix('Launch Date')], srp=r[15], sizes=[]))
        sz = str(r[ix('Size')]).strip().upper()
        if sz not in g['sizes']: g['sizes'].append(sz)

# ---------- 圖片 ----------
os.makedirs(R + 'big', exist_ok=True)
for f in os.listdir(R + 'big'): os.remove(R + 'big/' + f)
IMG, RP, RPI = {}, {}, {}
def save_big(im, key, maxside=1400, q=90):
    w, h = im.size; s = min(1, maxside / max(w, h))
    if s < 1: im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    im.save(R + f'big/{key}.jpg', quality=q, optimize=True)
    return im.size
def thumb(im):
    t = im.copy(); t.thumbnail((110, 110), Image.LANCZOS)
    b = io.BytesIO(); t.save(b, 'JPEG', quality=78); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def product(deck, p):
    # 型錄每頁左邊是規格色塊，右邊灰底框是商品圖：取 x 26%～52%、y 12%～64% 再修到灰框
    im = Image.open(page_file(deck, p)).convert('RGB'); W, H = im.size
    c = im.crop((round(.255 * W), round(.12 * H), round(.52 * W), round(.64 * H)))
    # 灰底框：每列／每欄淺灰（約 RGB 225～240、無彩度）像素超過一半的範圍
    import numpy as np
    a = np.asarray(c).astype(int); mx = a.max(2); mn = a.min(2)
    gray = (mx - mn < 8) & (mn > 205) & (mx < 245)
    rows = np.where(gray.mean(1) > .5)[0]; cols = np.where(gray.mean(0) > .5)[0]
    bb = (cols[0], rows[0], cols[-1] + 1, rows[-1] + 1) if len(rows) and len(cols) else None
    return c.crop(bb) if bb else c

# 原廠型錄的商品圖多半是保密模糊圖
BLUR_NOTE = '原廠型錄的商品圖是保密模糊圖，實際商品以原廠出貨為準'
CLEAR = {'701247833', '701247834'}   # 墨西哥站兩款是清楚的線稿
# 型錄顏色與 Excel 不同（網站暫照 Excel，待 Marc 確認）
COLOR_NOTE = {'701247708': '原廠型錄顏色寫「001 - Vine」，Excel 寫 Puma Black，圖也看起來是淺色，顏色待確認',
              '701247583': 'Excel 與型錄顏色都寫 Puma Black，但型錄模糊圖看起來是淺色，以原廠出貨為準'}

pages_done = {}
data = []
for g in groups.values():
    zh = ZH.get(g['art9'], {})
    key = f"{g['art9']}-{g['cc']}"
    name = g['name'].upper()
    gp = next((z for e, z in GP if e in name), '')
    it = dict(id=key, sheet=g['team'], style=g['art9'], sku=key, en=g['name'], zh=zh.get('zh', ''),
              color=COLOR_ZH.get(str(g['color']).lower(), g['color']) + f"（{g['color']}）", cc=g['cc'],
              gen=g['gen'], cat=cat_zh(g['cat'], g['sub'], g['name']), div='APP' if g['ptype'] == 'Apparel' else 'ACC', part='top',
              price=int(g['srp'] or 0), theme='', act='', grp='特別版・' + gp if gp else '特別版',
              line='Replica' if g['line'] == 'Replica' else 'Fanwear', season='新款')
    it['series'] = it['sheet'] + '｜' + it['grp']
    d = g['launch']
    if isinstance(d, (datetime.date, datetime.datetime)): y, m, dd = d.year, d.month, d.day
    else:
        mm = re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})', str(d)); m, dd, y = int(mm.group(1)), int(mm.group(2)), int(mm.group(3))
    it['mon'] = f'{y}/{m:02d}'; it['launch'] = f'{y}/{m}/{dd} 上市'
    run = sorted(g['sizes'], key=lambda z: SZ_ORDER.index(z) if z in SZ_ORDER else 99)
    it['run'] = key; it['sizes'] = run
    it['fab'] = f"材質：{zh['fab']}" if zh.get('fab') else ''
    it['ov'] = zh.get('ov', ''); it['dt'] = '\n'.join('・' + x for x in zh.get('dt', '').split('\n') if x)
    notes = []
    pg = PAGES.get(g['art9'])
    if pg:
        deck, p, body = pg
        it['dtEn'] = g['name'] + '\n' + body
        im = product(deck, p)
        h = hashlib.md5(im.tobytes()).hexdigest()[:12]
        save_big(im, h); IMG[h] = thumb(im); it['doll'] = h
        pk = f'pg_{deck}_{p:02d}'
        if pk not in pages_done:
            pages_done[pk] = save_big(Image.open(page_file(deck, p)).convert('RGB'), pk, maxside=2000, q=86)
        RP[pk] = list(pages_done[pk])
        RPI[key] = [[pk, f'原廠型錄第 {p} 頁（款式說明）']]
        if g['art9'] not in CLEAR: notes.append(BLUR_NOTE)
    else:
        notes.append('原廠型錄沒有這款，商品圖待原廠提供')
    if g['art9'] in COLOR_NOTE: notes.append(COLOR_NOTE[g['art9']])
    if notes: it['note'] = '；'.join(notes)
    data.append(it)

TEAM_ORDER = ['Scuderia Ferrari', 'McLaren']
data.sort(key=lambda i: (TEAM_ORDER.index(i['sheet']), i['mon'], GP_ORDER.index(i['grp'].split('・')[-1]) if '・' in i['grp'] else 9, i['div'] != 'APP', i['style']))
for n, i in enumerate(data, 1): i['no'] = n

today = datetime.date.today().isoformat()
js = lambda o: json.dumps(o, ensure_ascii=False)
open(R + 'data.js', 'w').write(f"// PUMA F1 27FW 坐定單商品資料（Ferrari＋McLaren Special Edition H2，{len(data)} 款色／{len(set(i['style'] for i in data))} 款），tools/build_data.py 產生，{today}。\n"
                               f"window.SDR_ITEMS={js(data)};\n")
open(R + 'imgs.js', 'w').write('window.SDR_IMG=' + js(IMG) + ';\n')
open(R + 'rp.js', 'w').write(f"// 原廠型錄頁：X2_RP 圖檔鍵→[寬,高]；X2_RPI 款色 id→[[圖檔鍵, 說明]]。tools/build_data.py 產生，{today}。\n"
                             f"window.X2_RP={js(RP)};\nwindow.X2_RPI={js(RPI)};\n")
print(len(data), 'items;', 'no page:', [i['id'] for i in data if 'doll' not in i])
for i in data: print(i['no'], i['id'], i['sheet'], i['grp'], i['cat'], i['gen'], i['price'], i['launch'], i['sizes'], i.get('doll'))
