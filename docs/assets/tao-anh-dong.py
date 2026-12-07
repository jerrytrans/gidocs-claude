# Dựng ảnh động minh họa cho README từ kết quả THẬT của công cụ GIDocs (gọi ngày 07/12/2026).
# Builds the README demo GIF from REAL GIDocs tool output (captured 2026-12-07).
# Chạy / run: python3 docs/assets/tao-anh-dong.py <thư mục phông Lexend .ttf>
import sys
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = sys.argv[1] if len(sys.argv) > 1 else '.'
W, H = 960, 510
NEN, BE_MAT, CHU, PHU, VIEN, CHINH = '#FAF8F4', '#FFFFFF', '#14171C', '#5A5E66', '#E3DED4', '#6E1423'
HL = {'het': ('#5C6068', '#EDEDEE'), 'mot_phan': ('#A3520C', '#FBEEE2'), 'con': ('#1E7A4A', '#E6F3EC')}

def f(w, s): return ImageFont.truetype(f'{FONT_DIR}/Lexend-{w}.ttf', s)
F_CHU, F_DAM, F_NHO, F_TIEU = f('Regular', 17), f('SemiBold', 17), f('Regular', 14), f('SemiBold', 20)

HOI = 'Luật Đất đai 2013 còn hiệu lực không? Thu hồi sổ đỏ cấp sai quy định ở Điều nào?'
CONG_CU = ['GIDocs · kiem_tra_hieu_luc', 'GIDocs · doc_dieu']
# (kiểu, chữ, nhãn hiệu lực)
DONG = [
    ('dam', '45/2013/QH13 Luật Đất đai', 'het'),
    ('chu', 'Được thay thế bởi 31/2024/QH15 (có hiệu lực từ 01/01/2025).', None),
    ('dam', '31/2024/QH15 Luật Đất đai', 'mot_phan'),
    ('chu', 'Điều 152 khoản 2 điểm d: thu hồi Giấy chứng nhận đã cấp "không đúng', None),
    ('chu', 'thẩm quyền, không đúng đối tượng sử dụng đất, không đúng diện tích đất…"', None),
    ('nhan', 'Điều 152', 'con'),
    ('link', 'gidocs.app/van-ban/luat-31-2024-qh15-dat-dai/dieu-152', None),
    ('nho', 'Thông tin tham khảo, không thay thế ý kiến luật sư.', None),
]
TEN_HL = {'het': 'Hết hiệu lực', 'mot_phan': 'Hết hiệu lực một phần', 'con': 'Còn hiệu lực'}

def nhan(d, x, y, loai):
    mau, nen = HL[loai]; t = TEN_HL[loai]
    w = d.textlength(t, font=F_NHO) + 28
    d.rounded_rectangle([x, y, x + w, y + 24], 12, fill=nen)
    d.ellipse([x + 9, y + 9, x + 15, y + 15], fill=mau)
    d.text((x + 20, y + 4), t, font=F_NHO, fill=mau)
    return w

def khung(go=len(HOI), cong=0, dong=0):
    im = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(im)
    d.text((32, 24), 'Claude + GIDocs', font=F_TIEU, fill=CHINH)
    d.text((W - 32 - d.textlength('Tra cứu pháp luật Việt Nam', font=F_NHO), 30), 'Tra cứu pháp luật Việt Nam', font=F_NHO, fill=PHU)
    # câu hỏi
    q = HOI[:go]
    qw = min(W - 140, d.textlength(q, font=F_CHU) + 36)
    d.rounded_rectangle([W - 32 - qw, 70, W - 32, 112], 18, fill=CHINH)
    d.text((W - 32 - qw + 18, 80), q, font=F_CHU, fill='#FFFFFF')
    if go < len(HOI): return im
    # công cụ
    x = 32
    for c in CONG_CU[:cong]:
        w = d.textlength(c, font=F_NHO) + 26
        d.rounded_rectangle([x, 134, x + w, 162], 14, outline=VIEN, fill=BE_MAT)
        d.text((x + 13, 140), c, font=F_NHO, fill=PHU); x += w + 10
    if not dong: return im
    d.rounded_rectangle([32, 180, W - 32, H - 28], 16, fill=BE_MAT, outline=VIEN)
    y = 200
    for kieu, t, hl in DONG[:dong]:
        if kieu == 'nhan':
            d.text((56, y + 3), t, font=F_DAM, fill=CHU); nhan(d, 56 + d.textlength(t, font=F_DAM) + 12, y, hl); y += 38; continue
        font = {'dam': F_DAM, 'chu': F_CHU, 'link': F_CHU, 'nho': F_NHO}[kieu]
        d.text((56, y), t, font=font, fill={'link': CHINH, 'nho': PHU}.get(kieu, CHU))
        if kieu == 'link': d.line([56, y + 22, 56 + d.textlength(t, font=font), y + 22], fill=CHINH, width=1)
        if hl: nhan(d, 56 + d.textlength(t, font=font) + 12, y - 1, hl)
        y += 34 if kieu != 'dam' else 32
        if kieu in ('chu',) and t.endswith('2025).'): y += 12
    return im

khung_hinh, thoi_gian = [], []
for i in range(0, len(HOI) + 1, 3):
    khung_hinh.append(khung(go=i)); thoi_gian.append(45)
khung_hinh.append(khung()); thoi_gian.append(500)
for c in (1, 2):
    khung_hinh.append(khung(cong=c)); thoi_gian.append(700)
for n in range(1, len(DONG) + 1):
    khung_hinh.append(khung(cong=2, dong=n)); thoi_gian.append(600)
thoi_gian[-1] = 5000
khung_hinh = [k.convert('P', palette=Image.ADAPTIVE, colors=64) for k in khung_hinh]
khung_hinh[0].save('docs/assets/minh-hoa.gif', save_all=True, append_images=khung_hinh[1:], duration=thoi_gian, loop=0, optimize=True)
khung(cong=2, dong=len(DONG)).save('docs/assets/minh-hoa.png')
print('ok', len(khung_hinh))
