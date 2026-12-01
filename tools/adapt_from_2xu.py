# 把 2XU H2-27 的 index.html（DSTC 架構，tools/index.html.base）改成 PUMA F1 27FW 坐定單版。
# 照 puma-f1-27ss-stock-order 的 adapt_from_2xu.py 拿掉現貨扣量那幾段：這套是一般預訂，不限數量。
# 失敗會停在那一條取代，印出找不到的字串。之後 2XU／DSTC 範本有新功能要同步時，換掉 base 再跑一次。
import re, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
s = open(R + 'tools/index.html.base').read()
def rep(a, b, cnt=None):
    global s
    n = s.count(a)
    if n == 0 or (cnt is not None and n != cnt):
        print('!! count', n, 'for', a[:100]); sys.exit(1)
    s = s.replace(a, b)
def rex(a, b, cnt=None):
    global s
    n = len(re.findall(a, s))
    if n == 0 or (cnt is not None and n != cnt):
        print('!! regex count', n, 'for', a[:100]); sys.exit(1)
    s = re.sub(a, b, s)
def between(start, end, new):
    global s
    i = s.index(start); j = s.index(end, i) + len(end); s = s[:i] + new + s[j:]

# ---------- 標題、品牌、配色 ----------
rep('<title>2XU H2-27 正式訂貨</title>', '<title>PUMA F1 27FW 坐定單</title>', 1)
rep('<b>2XU</b><span>H2-27 正式訂貨</span><em>台灣經銷線上訂貨</em>', '<b>PUMA F1</b><span>27FW 坐定單</span><em>台灣經銷線上訂貨</em>', 1)
rep('--acc:#1a1a1a; --acc-ink:#ffffff; --acc-soft:#ececec;', '--acc:#c8102e; --acc-ink:#ffffff; --acc-soft:#fbe8ea;', 1)
rep('--acc:#e6e6e6; --acc-ink:#111111; --acc-soft:#2a2a2a;', '--acc:#ff6b6b; --acc-ink:#111111; --acc-soft:#3a1c1f;', 2)
rep(':root{--heat:#333333;--btn-pri:#111111;--btn-sec-bg:#f2f2f2;--btn-sec-bd:#111111;--btn-sec-fg:#111111}',
    ':root{--heat:#c8102e;--btn-pri:#c8102e;--btn-sec-bg:#fbe8ea;--btn-sec-bd:#c8102e;--btn-sec-fg:#a10d25}', 1)
rep('--heat:#9a9a9a;--btn-pri:#3a3a3a;--btn-sec-bg:#2a2a2a;--btn-sec-bd:#9a9a9a;--btn-sec-fg:#eeeeee',
    '--heat:#ff6b6b;--btn-pri:#b3122b;--btn-sec-bg:#3a1c1f;--btn-sec-bd:#ff6b6b;--btn-sec-fg:#ffd9dc', 2)
rep("const OV_COL=['#111111','#555555','#8a8a8a','#c4c4c4',", "const OV_COL=['#c8102e','#111111','#e87a8a','#7a7a7a',", 1)

# ---------- 字串、key、前綴 ----------
rep('2xu-h227-', 'pf1-27fw-')
rep("'2xu-", "'pf1f-")
rep('2XU27-', 'PF1F27-')
rep('2XU_H2-27', 'PUMA_F1_27FW_坐定單')
s = s.replace('2XU H2-27 正式訂貨', 'PUMA F1 27FW 坐定單')
rep('2XU H2-27', 'PUMA F1 27FW 坐定單')
rep('2XU 業務', 'PUMA F1 業務')
s = s.replace('傳給 PUMA F1 業務即可', '傳給業務即可')

# ---------- 資料檔 ----------
rep('<script src="of.js?v=20261123h"></script>\n', '', 1)
rex(r'(data|imgs|rp)\.js\?v=\w+', r'\1.js?v=20261201f')
rex(r'config\.js\?v=\w+', 'config.js?v=20261201f')
rep("const ttl=it=>esc(it.en||it.zh), sub2=it=>esc(it.zh||'');", "const ttl=it=>esc(it.zh||it.en), sub2=it=>esc(it.zh?it.en:'');", 1)
rep("const whenOf=it=>it.drop||'';  // 只顯示 Drop 1／2／3，不換算月份", "const whenOf=it=>it.launch||'';  // 原廠上市月份（Excel Launch Date），實際到貨以業務通知為準", 1)

# ---------- 資料待更新說明 ----------
i = s.index('function dataNotes(web){'); j = s.index('\n}\n', i) + 3
s = s[:i] + r'''function dataNotes(web){
  const nSt=new Set(ITEMS.map(i=>i.style)).size, nBlur=ITEMS.filter(i=>/模糊/.test(i.note||'')).length;
  const L=[`坐定單：Ferrari、McLaren 27FW 分站特別版（Special Edition H2）共 ${ITEMS.length} 款色／${nSt} 款，不限數量，送出後由業務彙整向原廠下單`,
    '價格：顯示台灣建議售價（NT$），金額＝建議售價 × 件數',
    '到貨：卡片上的日期是原廠上市日（各分站比賽週），實際出貨時間以業務通知為準',
    `商品說明：原廠型錄英文已翻成繁體中文（點「看商品細節與材質」${web?'，原廠英文可在細節區展開':''}）；品名、顏色中文為艾盟仕暫譯`,
    `圖片：取自原廠型錄${nBlur?`，其中 ${nBlur} 款色原廠只給保密模糊圖，實際商品以原廠出貨為準`:''}；點「型錄頁」看整頁說明`];
  return L;
}
''' + s[j:]

# ---------- 分頁＝車隊、大類、性別 ----------
rep("const SHEETS = ['Aero','Light Speed','Aero Trail','X Core','Form','Force','Ignition','Signature','Recovery','Vectr','Fluid','Basics','Propel'];",
    "const SHEETS = [...new Set(ITEMS.map(i=>i.sheet))];", 1)
rep("const MONTH_ORDER = ['Drop 1','Drop 2','Drop 3'];", "const MONTH_ORDER = [...new Set(ITEMS.map(i=>i.mon))].sort();", 1)
rep("const CG_ORDER=['上身','下身','配件']; const GEN_ORDER=['男','女','中性'];", "const CG_ORDER=['上身','配件']; const GEN_ORDER=['男','女','中性'];", 1)
rep("const AN_GROUPS=[['上身',[]],['下身',[]],['配件',[]]];", "const AN_GROUPS=[['上身',[]],['配件',[]]];", 1)
rep('<div class="lv lv-sr"><span class="lv-l">系列</span><div class="tabs" id="tabs" role="toolbar" aria-label="系列"></div></div>',
    '<div class="lv lv-sr"><span class="lv-l">車隊</span><div class="tabs" id="tabs" role="toolbar" aria-label="車隊"></div></div>', 1)
rep("let S = {sheet:'Aero',", "let S = {sheet:'Scuderia Ferrari',", 1)

# 車隊介紹（取代 2XU Story 介紹）
between("const SHEET_INTRO={", "\n};\n", r"""const SHEET_INTRO={
 'Scuderia Ferrari':{t:'Scuderia Ferrari HP 車隊 2027 下半季分站特別版（Replica Specials）。新加坡、巴西、拉斯維加斯三站，Leclerc（CL）與 Hamilton（LH）車手帽，拉斯維加斯站另有教練外套與 T 恤。',k:'拉斯維加斯站教練外套、Leclerc／Hamilton 分站車手帽'},
 'McLaren':{t:'McLaren F1 車隊 2027 下半季分站特別版。新加坡站「Golden Lap」以清晨的新加坡摩天輪為靈感，黑底配金色、木瓜橘反光箔印，有 Norris、Piastri 車手帽、POLO、車手連帽外套與女款 T 恤；墨西哥站以萬壽菊為主題，T 恤與棒球帽成套。',k:'新加坡站 Norris／Piastri 車手帽、POLO、車手連帽外套'}
};
// 系列（分站）說明：取自原廠型錄，艾盟仕翻譯整理
const GRP_INFO={
 'Scuderia Ferrari|特別版・新加坡站':'2027 新加坡大獎賽（10 月）特別版，Leclerc 車手帽。',
 'McLaren|特別版・新加坡站':'2027 新加坡大獎賽（10 月）特別版「Golden Lap」。靈感來自清晨的新加坡摩天輪：朦朧金光、天空漸層與賽道倒影，安靜的城市早晨對比比賽的腎上腺素。logo 用反光箔印，隨光線閃金色與木瓜橘。',
 '特別版・巴西站':'2027 巴西大獎賽（11 月）特別版。',
 '特別版・拉斯維加斯站':'2027 拉斯維加斯大獎賽（11 月）特別版，車手帽、教練外套與 T 恤。',
 '特別版・墨西哥站':'2027 墨西哥大獎賽（10 月）特別版，靈感來自墨西哥萬壽菊（cempasúchil），象徵生命、光明與大自然的力量；T 恤與棒球帽成套設計。'
};
const grpInfo=it=>GRP_INFO[it.sheet+'|'+it.grp]||GRP_INFO[it.grp]||'';
const GRP_RANK=g=>({'特別版・新加坡站':0,'特別版・墨西哥站':1,'特別版・巴西站':2,'特別版・拉斯維加斯站':3})[g]??9;""" + "\n")
rep("<h2>${esc(S.sheet)}<span>系列介紹（PUMA F1 27FW 坐定單 Story，中文說明由艾盟仕整理）</span></h2>", "<h2>${esc(S.sheet)}<span>車隊介紹（中文說明由艾盟仕整理）</span></h2>", 1)

# 清單分組：車隊（分頁）內依系列分組（車隊複刻／車迷系列／各站特別版）
rep("const ord=it=>(S.only?TAB_ORDER.indexOf(it.sheet)*10:0)+CG_ORDER.indexOf(cgOf(it)); arr.sort((a,b)=>ord(a)-ord(b)||(S.hot?refScore(b)-refScore(a):0));",
    "arr.sort((a,b)=>(S.only?TAB_ORDER.indexOf(a.sheet)-TAB_ORDER.indexOf(b.sheet):0)||GRP_RANK(a.grp)-GRP_RANK(b.grp)||(a.no-b.no));", 1)
rep("const k=(S.only?it.sheet+' · ':'')+cgOf(it);", "const k=(S.only?it.sheet+' · ':'')+it.grp;", 1)
rep("<div class=\"ghead\"><h2>${esc(g.k)}</h2><span>${g.items.length} 款色${themes.length?' ・ '+esc(themes.join('、')):''}</span></div>",
    "<div class=\"ghead\"><h2>${esc(g.k)}</h2><span>${g.items.length} 款色</span></div>${grpInfo(g.items[0])?`<p class=\"ginfo\">${esc(grpInfo(g.items[0]))}</p>`:''}", 1)

# ---------- 卡片 ----------
# 材質與版型（取代 2XU 的產地）
rep("${it.fab?`<div><h4>產地</h4><p>${esc(String(it.fab).replace(/^產地：/,''))}</p></div>`:''}", "${it.fab?`<div><h4>材質與版型</h4><p>${esc(it.fab)}</p></div>`:''}", 2)
# 新款／延續、上市月份、可訂量標籤
rep("${it.season==='新款'?'<span class=\"tag eb\">新款</span>':'<span class=\"tag\">延續款</span>'}${it.act?`<span class=\"tag\">${esc(it.act)}</span>`:''}${whenOf(it)?`<span class=\"tag\">${esc(whenOf(it))}</span>`:''}",
    "${it.season==='新款'?'<span class=\"tag eb\">新款</span>':'<span class=\"tag\">延續款</span>'}${whenOf(it)?`<span class=\"tag\">${esc(whenOf(it))}</span>`:''}", 1)
rep("<div class=\"meta\"><span class=\"tag c\">${esc(it.cc||'')}</span>${it.season==='新款'?'<span class=\"tag eb\">新款</span>':'<span class=\"tag\">延續款</span>'}",
    "<div class=\"meta\"><span class=\"tag c\">${esc(it.cc||'')}</span>${it.season==='新款'?'<span class=\"tag eb\">新款</span>':'<span class=\"tag\">延續款</span>'}", 1)
rep("<div class=\"code\">${esc(it.style||'')}・${esc(it.sheet)}・${esc(it.act||'')}", "<div class=\"code\">${esc(it.style||'')}・${esc(it.sheet)}・${esc(it.grp||'')}", 1)
rep("<div class=\"code\">${esc(it.style||'')}${it.sku?' ／ '+esc(it.sku):''}${it.theme&&it.theme!=='CORE'?' ／ '+esc(it.theme)+(it.drop?' '+esc(it.drop):''):''}</div>",
    "<div class=\"code\">${esc(it.sku||it.style||'')} ／ ${esc(it.grp||'')}</div>", 1)
# 圖片按鈕：實體圖 → 型錄頁
rep("<button data-pic=\"photo\"${ph.length?'':' disabled title=\"實體圖待更新\"'}${it.rpBorrow?` title=\"${esc(it.rpBorrow)}\"`:''}>${it.rpBorrowOnly?'同款實體圖':'實體圖'}${ph.length>1?' '+ph.length:''}</button>",
    "<button data-pic=\"photo\"${ph.length?'':' disabled title=\"沒有型錄頁\"'}>型錄頁</button>", 1)
rep("const sw = `<div class=\"sw\">${it.doll?'<button data-pic=\"doll\">款式圖</button>':''}", "const sw = `<div class=\"sw\">${it.doll?'<button data-pic=\"doll\">商品圖</button>':''}", 1)
rep("const kinds=[['doll','款式圖'],['prod','商品圖'],['photo','實體圖']]", "const kinds=[['doll','商品圖'],['prod','官網圖'],['photo','型錄頁']]", 1)

rep("const SZ_ORDER=['XXS','XS','S','M','M1','M2','L','L1','L2','XL','XXL','XXXL','XST','ST','MT','LT','XLT','XXLT','OSFA'];",
    "const SZ_ORDER=['XXS','XS','S','M','L','XL','XXL','3XL','ONE SIZE'];", 1)
rep("// 2XU 尺寸：一般尺寸 → 襪子 M1/M2/L1/L2 → 加長版（T＝Tall）→ 單一尺寸。每款各自一組（run＝款號），同款各色共用格子",
    "// 尺寸：每個款色一組（run＝款號-色號），列出原廠全部尺寸", 1)
i = s.rindex('</style>'); s = s[:i] + """.ginfo{margin:-4px 0 12px;color:var(--muted);font-size:13px;line-height:1.6;max-width:80ch}
""" + s[i:]

# ---------- Excel 訂單本 ----------
rep("const FIXED=['KEY','No.','款式圖','實體圖','Story','Drop','品類','性別','款號','中文品名','英文品名','顏色','色號','色碼 SKU','新款／延續','Activity','產地','商品概述','商品細節','備註','建議售價(NT$)'];",
    "const FIXED=['KEY','No.','商品圖','型錄頁','分站','上市','品類','性別','款號','中文品名','英文品名','顏色','色號','色碼 SKU','新款／延續','車隊','材質','商品概述','商品細節','備註','建議售價(NT$)'];", 1)
rep("const vals=[it.id,it.no||'',null,null,it.sheet||'',whenOf(it),it.cat||'',it.gen||'',it.style||'',it.zh||'',it.en,it.color,it.cc||'',it.sku||'',it.season||'',it.act||'',String(it.fab||'').replace(/^產地：/,''),it.ov||'',it.dt||'',[it.note,it.rpBorrow?'【同款實體圖】'+it.rpBorrow:''].filter(Boolean).join('\\n'),it.price||null];",
    "const vals=[it.id,it.no||'',null,null,it.grp||'',whenOf(it),it.cat||'',it.gen||'',it.style||'',it.zh||'',it.en,it.color,it.cc||'',it.sku||'',it.season||'',it.sheet||'',String(it.fab||'').replace(/^材質：/,''),it.ov||'',it.dt||'',it.note||'',it.price||null];", 1)
rep("'Story':12,'新款／延續':9,'Activity':9,'產地':9};", "'分站':16,'上市':12,'新款／延續':9,'車隊':14,'材質':20,'商品圖':14,'型錄頁':14};", 1)
rep("｜下單截止日、商品說明等「資料待更新說明」見「總表」G 欄。", "｜資料說明見「總表」G 欄。", 1)
rep("const SKIP=/MSRP|NT\\$|Story|Activity|新款|延續|產地|", "const SKIP=/MSRP|NT\\$|分站|上市|車隊|新款|延續|材質|", 1)
rex(r"'系列寫成「Story｜Activity」，例如 Aero｜跑步、X Core｜團體運動。", "'系列寫成「車隊｜分站」，例如 McLaren｜特別版・新加坡站。", 2)

# ---------- 交單 ----------
rep("const HO_DISC=0.5;   // 2XU 交單折數未確認，暫沿用 DSTC 5 折；可在交單檔「總表」B4 改", "const HO_DISC=0.5;   // PUMA F1 27FW 交單折數未確認，暫沿用範本 5 折；可在交單檔「總表」B4 改", 1)

rep('（2XU 折數未確認，暫沿用 5 折）', '（PUMA F1 27FW 折數未確認，暫沿用 5 折）', 1)
open(R + 'index.html', 'w').write(s)
left = [m.start() for m in re.finditer('2XU', s)]
print('ok; 剩下的 2XU 字樣', len(left))
for p in left[:20]: print('  ', s[max(0, p - 60):p + 60].replace('\n', ' '))
