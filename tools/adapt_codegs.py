# 2XU H2-27 的 Code.gs（tools/Code.gs.2xu_base）→ PUMA F1 27FW 坐定單版（一般預訂、不限量，同 27SS 現貨站但沒有 STOCK／avail／over_stock）
import os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
s = open(R + 'tools/Code.gs.2xu_base').read()
def rep(a, b, cnt=None):
    global s
    n = s.count(a)
    if n == 0 or (cnt is not None and n != cnt): print('!! count', n, 'for', a[:100]); sys.exit(1)
    s = s.replace(a, b)
rep("'分頁', 'Drop', '款號'", "'車隊', '上市', '款號'", 2)
rep("4分頁 5Drop", "4車隊 5上市", 1)
rep("// 2XU 尺寸順序同網站 SZ_ORDER（含 M1/M2/L1/L2 壓縮尺寸、T＝Tall 加長、OSFA 單一尺寸）\nconst SIZE_ORDER = ['XXS', 'XS', 'S', 'M', 'M1', 'M2', 'L', 'L1', 'L2', 'XL', '2XL', 'XXL', '3XL', 'XXXL', '4XL', 'XST', 'ST', 'MT', 'LT', 'XLT', 'XXLT', 'OSFA', 'FREE', 'FREE SIZE', 'F'];",
    "// 尺寸順序同網站 SZ_ORDER\nconst SIZE_ORDER = ['XXS', 'XS', 'S', 'M', 'L', 'XL', 'XXL', '3XL', 'ONE SIZE'];", 1)
rep('（照 DSTC／WAAC：系統帳號 emerswhlsystem.marc@gmail.com 名下，逐步說明見 upl9/2xu_as/STEPS.md）', '（照 DSTC／WAAC／PUMA F1 27SS：系統帳號 emerswhlsystem.marc@gmail.com 名下）', 1)
rep('#111111', '#c8102e')
rep('2XU_H2-27_訂單本_', 'PUMA_F1_27FW_坐定單_訂單本_', 1)
rep('2XU H2-27 正式訂貨', 'PUMA F1 27FW 坐定單')
rep("name: '2XU 台灣'", "name: 'PUMA F1 台灣'")
rep('2XU 業務', 'PUMA F1 業務')
left = [l for l in s.split('\n') if '2XU' in l]
open(R + 'apps-script/Code.gs', 'w').write(s)
print('ok; 剩下 2XU：', len(left)); [print('  ', l[:140]) for l in left]
