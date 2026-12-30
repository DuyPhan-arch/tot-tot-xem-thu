# Phần dùng chung cho website theo bộ nhận diện Tót Tót (logo, Bé Tót lấy nguyên nét vẽ gốc)
import re,pathlib
G,M,C,N,I,X='#0A4D45','#DDF1E8','#FF5A3C','#FFC93C','#10241F','#41574F'
D="font-family:'Baloo 2',sans-serif;font-weight:800"
def logo(c='#FFFFFF',a=C,st='width:148px'): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 10 516 168" role="img" aria-label="Tót Tót" style="display:block;{st}" color="{c}" fill="none" stroke="{c}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"><path d="M44 42V124Q44 148 68 148M24 82H70"/><circle cx="131" cy="115" r="33"/><path d="M132 52L150 25" stroke="{a}" stroke-width="21"/><path d="M212 42V124Q212 148 236 148M192 82H238"/><path d="M312 42V124Q312 148 336 148M292 82H338"/><circle cx="399" cy="115" r="33"/><path d="M368 137L368 168L395 153Z" stroke-width="10" fill="currentColor"/><path d="M400 52L418 25" stroke="{a}" stroke-width="21"/><path d="M486 42V124Q486 148 510 148M466 82H512"/></svg>'
MAT={'tra':'<g stroke="#10241F"><path d="M73 85V92M94 85V92" stroke-width="9"/></g>','vui':'<g stroke="#10241F"><path d="M60 98Q66 89 72 98M84 98Q90 89 96 98" stroke-width="6.5"/></g>','cham':'<g stroke="#10241F"><path d="M61 97H71M85 97H95" stroke-width="7"/></g>','khong':'<g stroke="#10241F"><path d="M67 91V101" stroke-width="9"/><path d="M85 96H94" stroke-width="7"/></g>','chao':'<g stroke="#10241F"><path d="M67 90V100M89 90V100" stroke-width="9"/></g>','giao':'<g stroke="#10241F"><path d="M74 91V101M95 91V101" stroke-width="9"/></g><path d="M12 78H22M4 97H18M12 116H22" stroke-width="7"/>'}
def betot(m,cls='',alt=''):
    a=f'role="img" aria-label="{alt}"' if alt else 'aria-hidden="true"'
    return f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160" {a} color="{G}" fill="none" stroke="{G}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(9 10) scale(.91)"><circle cx="78" cy="96" r="37" fill="#fff" stroke-width="16"/><path d="M47 118L47 149L74 134Z" stroke-width="10" fill="currentColor"/><path d="M79 33L97 6" stroke="{C}" stroke-width="21"/>{MAT[m]}</g></svg>'
def ic(d): return f'<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="flex:none">{d}</svg>'
CSS=f'''body{{margin:0}}*{{box-sizing:border-box}}
a{{color:{G}}}a:hover{{color:{I}}}
.tt{{min-height:100vh;display:flex;flex-direction:column;background:#fff;color:{I};font-family:'Be Vietnam Pro',sans-serif;font-size:16px;line-height:1.5}}
.tt :focus-visible{{outline:3px solid {C};outline-offset:2px}}
.dau{{background:{G};display:flex;align-items:center;gap:36px;padding:0 max(5%,16px);height:72px;position:relative;z-index:3}}
.dau nav{{display:flex;gap:4px;flex:1}}
.dau nav a,.dau .vao{{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:22px;color:#fff;text-decoration:none;font-weight:600;font-size:15px;white-space:nowrap}}
.dau nav a:hover{{background:#1B6158;color:#fff}}.dau nav a[aria-current]{{background:{M};color:{G}}}
.dau .vao{{border:1.5px solid #fff;padding:0 20px}}.dau .vao[aria-current]{{background:{M};color:{G};border-color:{M}}}.dau .vao:hover{{background:#fff;color:{G}}}
.dau details{{display:none;margin-left:auto}}.dau summary{{list-style:none;width:44px;height:44px;display:flex;align-items:center;justify-content:center;cursor:pointer}}.dau summary::-webkit-details-marker{{display:none}}
.dau details nav{{position:absolute;left:0;right:0;top:100%;background:{G};flex-direction:column;padding:8px 16px 16px}}
@media (max-width:1000px){{.dau{{height:64px}}.dau>nav,.dau>.vao{{display:none}}.dau details{{display:block}}}}
.nut{{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;border:0;border-radius:24px;padding:0 26px;background:{C};color:{I};{D};font-size:19px;text-decoration:none;cursor:pointer;white-space:nowrap}}.nut:hover{{background:#FF7459;color:{I}}}
.phu{{background:#fff;color:{G};border:1.5px solid {G}}}.phu:hover{{background:{M};color:{G}}}.xanh{{background:{G};color:#fff}}.xanh:hover{{background:{I};color:#fff}}
.nhan{{display:inline-flex;align-items:center;font-weight:600;font-size:15px;padding:6px 16px;border-radius:999px;white-space:nowrap;align-self:flex-start}}
.o{{display:flex;flex-direction:column;gap:6px;min-width:0}}.o label{{font-size:14px;font-weight:600}}
.o input{{width:100%;height:48px;border:1.5px solid #6B8079;border-radius:24px;padding:0 18px;font:400 16px 'Be Vietnam Pro',sans-serif;color:{I};background:#fff}}
.chan{{background:{N};color:{I};font-weight:600;font-size:14px;text-align:center;padding:9px 16px}}
'''
MENU=[('Trang chủ','TrangChu.dc.html'),('Tra cứu đơn','TraCuu.dc.html'),('Dịch vụ và phí','DichVu.dc.html'),('Hỗ trợ','HoTro.dc.html'),('Chat với Tót','Chat.dc.html')]
def dau(cur,ten=None):
    vt,vu=(ten,"DonCuaToi.dc.html") if ten else ("Đăng nhập","DangNhap.dc.html")
    vc=" aria-current=page" if cur in ("Đăng nhập","Đơn của bạn") else ""
    n=''.join(f'<a href="{u}"{" aria-current=page" if t==cur else ""}>{t}</a>' for t,u in MENU)
    return f'<header class="dau"><a href="TrangChu.dc.html" aria-label="Về trang chủ" style="display:block;flex:none">{logo()}</a><nav aria-label="Menu chính">{n}</nav><a class="vao" href="{vu}"{vc}>{vt}</a><details><summary aria-label="Mở menu"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><nav aria-label="Menu">{n}<a href="{vu}"{vc}>{"Đơn của bạn" if ten else vt}</a></nav></details></header>'
CHAN='<footer class="chan">Bé Tót đang tập giao, chưa nhận đơn thật nha!</footer>'
def trang(f,title,w,h,css,body):
    t=f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&amp;family=Be+Vietnam+Pro:wght@400;600&amp;display=swap">
<style>
{CSS}{css}</style>
</helmet>
<div class="tt">{body}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview": {{"width": {w}, "height": {h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
    if f.startswith('DT'): t=re.sub(r'href="(TrangChu|TraCuu|ChatXong|Chat|DichVu|HoTro|DangNhap|DonCuaToi)\.dc','href="DT\\1.dc',t)
    d=pathlib.Path(__file__).parent; (d/f'{f}.dc.html').write_text(t,'utf-8')
    (d/f'xem-{f}.html').write_text(t.replace('<script src="./support.js"></script>',''),'utf-8')
# Khung đăng nhập, dùng chung cho khách và nhân viên
c1=f'''.vaoo{{flex:1;background:{M};display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:48px;align-items:center;padding:32px max(5%,16px)}}
.chao{{display:flex;flex-direction:column;gap:12px}}.chao svg{{width:280px;height:280px;margin:-30px 0 0 -34px}}
.chao h1{{margin:0;{D};font-size:52px;line-height:1.1;color:{G};text-wrap:balance}}.chao p{{margin:0;font-size:18px;max-width:440px}}
.hopdn{{background:#fff;border-radius:16px;padding:32px;display:flex;flex-direction:column;gap:18px;margin:0;min-width:0}}
.hopdn h2{{margin:0;{D};font-size:32px;line-height:1.2;color:{G}}}.hopdn p{{margin:0}}
.mk{{position:relative}}.mk input{{padding-right:76px}}.mk button{{position:absolute;right:6px;top:2px;height:44px;border:0;background:none;padding:0 14px;font:600 15px 'Be Vietnam Pro',sans-serif;color:{G};cursor:pointer;text-decoration:underline}}
.loi{{color:#B32A10;font-weight:600;font-size:15px}}.sai input{{border:2px solid #B32A10}}
.nho{{border-top:1.5px solid {M};padding-top:16px;font-size:15px}}.nho a{{font-weight:600}}
@media (max-width:1000px){{.vaoo{{grid-template-columns:minmax(0,1fr);gap:18px;align-content:start;padding-top:20px;padding-bottom:28px}}.chao{{display:grid;grid-template-columns:92px 1fr;align-items:center;gap:4px 12px}}.chao svg{{width:104px;height:104px;margin:0 0 0 -8px}}.chao h1{{font-size:34px}}.chao p{{grid-column:1/-1;font-size:16px}}.hopdn{{padding:22px 20px}}}}
'''
def dn(loi='',i='',ai='khach01',toi='DonCuaToi.dc.html'):
    s=' class="o sai"' if loi else ' class="o"'; e=f' aria-invalid="true" aria-describedby="l{i}"' if loi else ''
    return f'<div{s}><label for="t{i}">Tên đăng nhập</label><input id="t{i}" type="text" autocomplete="username"{e} value="{ai if loi else ""}"></div><div{s}><label for="m{i}">Mật khẩu</label><div class="mk"><input id="m{i}" type="password" autocomplete="current-password"{e}><button type="button" aria-label="Hiện mật khẩu">Hiện</button></div></div>'+(f'<p class="loi" id="l{i}">{loi}</p>' if loi else '')+f'<a class="nut" href="{toi}">Đăng nhập</a>'
