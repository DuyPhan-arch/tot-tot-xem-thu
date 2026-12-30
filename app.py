"""Tót Tót, bản xem thử giao diện. Chạy: streamlit run app.py"""
import hashlib
import html
import re
from pathlib import Path

import streamlit as st

import du_lieu_mau as dl
from hinh_ve import betot
from tra_loi_mau import phien_moi, tra_loi

GOC = Path(__file__).parent / "giao_dien"
st.set_page_config(page_title="Tót Tót", page_icon="📦", layout="wide", initial_sidebar_state="collapsed")
st.html("""<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Be+Vietnam+Pro:wght@400;600&display=swap');
:root {color-scheme: light;}
.stApp {background: #fff;}
[data-testid="stHeader"], [data-testid="stSidebar"], [data-testid="stToolbar"] {display: none;}
.block-container {padding: 0 !important; max-width: none !important;}
[data-testid="stVerticalBlock"] {gap: 0;}
</style>""")

# tên giao diện: (đường dẫn, tiêu đề, gợi ý thử)
TRANG = {
    "TrangChu": ("", "Trang chủ", "Thử mã DH10001 đến DH10005, 4 số cuối 1234."),
    "TraCuu": ("tra-cuu", "Tra cứu đơn", "Thử mã DH10001 đến DH10005, 4 số cuối 1234."),
    "DichVu": ("dich-vu", "Dịch vụ và phí", "Đổi khu vực, cân nặng rồi bấm Tính phí."),
    "HoTro": ("ho-tro", "Hỗ trợ", "Bấm vào từng câu hỏi."),
    "Chat": ("chat", "Chat với Tót", "Tót trả lời theo mẫu, chưa nối AI. Đơn mẫu DH10001 đến DH10005, số 1234."),
    "ChatXong": ("chat-xong", "Kết thúc chat", ""),
    "DangNhap": ("dang-nhap", "Đăng nhập", "Bấm Đăng nhập là vào, đừng nhập mật khẩu thật."),
    "DonCuaToi": ("don-cua-ban", "Đơn của bạn", "Bấm vào một đơn để xem chi tiết."),
    "NVDangNhap": ("noi-bo", "Nội bộ: Đăng nhập", "Tên vanhanh01, cskh01 hoặc qc01 mở ba trang khác nhau. Không cần mật khẩu."),
    "NVYeuCau": ("noi-bo-yeu-cau", "Nội bộ: Xử lý yêu cầu", "Bấm thử các nút lọc."),
    "NVKhachCho": ("noi-bo-khach-cho", "Nội bộ: Khách chờ", "Bấm thử các nút lọc."),
    "NVQC": ("noi-bo-qc", "Nội bộ: QC chấm lại", "Đổi điểm QC, tổng điểm tự tính lại."),
    "ManHinh": ("man-hinh", "Mọi màn hình", ""),
}
KHAC = {
    "TraCuuKhac": "Tra cứu đơn, các kết quả khác", "ChatKhac": "Chat, các tình huống khác",
    "ChatGoiLai": "Chat, xin số để gọi lại", "DichVuKhac": "Dịch vụ và phí, các trường hợp khác",
    "DangNhapKhac": "Đăng nhập, các trường hợp khác", "NVDangNhapKhac": "Đăng nhập nhân viên, các trường hợp khác",
    "NVYeuCauKhac": "Xử lý yêu cầu, các trường hợp khác", "NVKhachChoKhac": "Khách chờ, các trường hợp khác",
    "NVQCKhac": "QC chấm lại, các trường hợp khác",
}

JS = r"""
export default function ({ parentElement, data, setTriggerValue }) {
  let g = parentElement.querySelector('#goc');
  // Chừa chỗ cho huy hiệu Streamlit ở góc dưới khi chạy trên mạng
  g.classList.toggle('mang', location.hostname.endsWith('.streamlit.app') || location.hash === '#mang');
  const moi = g.dataset.ma !== data.ma;
  if (moi) {
    g.innerHTML = data.html; g.dataset.ma = data.ma;
    if (g.dataset.trang !== data.trang) {
      g.dataset.trang = data.trang;
      const m = document.querySelector('[data-testid="stMain"]'); if (m) m.scrollTo(0, 0);
    } else if (data.trang === 'Chat') { const o = g.querySelector('.go input'); if (o && innerWidth > 820) o.focus(); }
  }
  const gui = (x) => {
    const o = {};
    g.querySelectorAll('.tt input:not([type=radio]):not([type=password])').forEach((e, i) => { o[e.id || 'o' + i] = e.value; });
    const kv = g.querySelector('.chon input:checked'); if (kv) o.chon = kv.parentElement.textContent.trim();
    setTriggerValue('viec', { ...x, o });
  };
  const LOC = { 'Đang đi': /trung chuyển|Chờ giao/, 'Chưa giao được': /không thành công/, 'Đã giao': /Giao thành công/,
    'Quá hạn': /Quá hạn/, 'Đang xử lý': /Hạn 24|HẠN/, 'Đã xong': /Đã xong/, 'Chưa ai nhận': /Chờ \d+ phút/,
    'Đang nhận': /đang nhận/, 'Đã liên hệ': /Đã liên hệ/ };
  g.onclick = (e) => {
    const b = e.target.closest('a,button'); if (!b) return;
    if (b.closest('.mk')) { const i = b.parentElement.querySelector('input'); const an = i.type === 'password';
      i.type = an ? 'text' : 'password'; i.dataset.mk = 1; b.textContent = an ? 'Ẩn' : 'Hiện'; e.preventDefault(); return; }
    e.preventDefault();
    const m = b.closest('.ds') && b.querySelector('b');
    g.querySelectorAll('[data-mk]').forEach((i) => { i.type = 'password'; });
    const h = b.getAttribute('href');
    gui({ toi: h && h !== '#' ? h : '', chu: b.textContent.trim(), ma: m ? m.textContent : '' });
  };
  g.onkeydown = (e) => {
    if (e.key !== 'Enter' || e.isComposing || e.target.tagName !== 'INPUT' || e.target.type === 'radio') return;
    e.preventDefault();
    const n = (e.target.closest('form,.tim') || g).querySelector('.nut'); if (n) n.click();
  };
  g.onsubmit = (e) => e.preventDefault();
  g.onchange = (e) => {
    const l = e.target.closest('.loc label');
    if (l) { const k = Object.keys(LOC).find((x) => l.textContent.startsWith(x));
      g.querySelectorAll('.ds>li').forEach((li) => { li.style.display = !k || LOC[k].test(li.textContent) ? '' : 'none'; }); }
    const p = g.querySelector('.p3');
    if (p && e.target.tagName === 'SELECT') {
      let t = 0;
      p.querySelectorAll('tbody tr').forEach((r) => { const v = r.querySelector('select').value;
        if (v === 'Đạt' || v === 'Không áp dụng') t += +r.querySelector('small').textContent.match(/(\d+)$/)[1]; });
      if (!p.querySelector('.hai select').value.startsWith('Không có')) t = 0;
      p.querySelectorAll('.tong strong')[1].textContent = t;
    }
  };
}
"""
khung = st.components.v2.component("tot_tot", html='<div id="goc"></div>', js=JS)

THANH = """<style>
.xt{background:#10241F;color:#fff;font:400 14px/1.4 'Be Vietnam Pro',sans-serif;display:flex;flex-wrap:wrap;gap:0 16px;align-items:center;justify-content:space-between;padding:0 max(5%,16px);min-height:44px;box-sizing:border-box}
.xt a{color:#FFC93C;font-weight:600;display:inline-flex;align-items:center;min-height:44px;white-space:nowrap}
.tt{--z:1;zoom:var(--z);min-height:calc((100dvh - 44px)/var(--z))!important}.tt:has(.khung){height:calc((100dvh - 44px)/var(--z))!important}
@media(min-width:1281px){.xt,.tt .dau,.tt .mo,.tt .nhanh,.tt .hop,.tt .vaoo,.tt .xong,.tt .mh{padding-left:max(5%,calc(50% - 576px));padding-right:max(5%,calc(50% - 576px))}
.mo .lon{right:max(14px,calc(50% - 626px))}.mo .hoi{right:max(390px,calc(50% - 250px));top:auto;bottom:391px}}
@media(min-width:1600px) and (min-height:820px){.tt{--z:1.15}}
@media(min-width:1800px) and (min-height:900px){.tt{--z:1.3}}
@media(min-width:2300px) and (min-height:1100px){.tt{--z:1.55}}
.tt main>div[style*="repeat(3"]{grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))!important}
@media(max-width:820px){.mang .phong{padding-bottom:64px!important}.tt main[style*="padding:56px"]{padding:24px 16px!important}.tt main[style*="padding:56px"] h1{font-size:36px!important}.xt{flex-wrap:nowrap;font-size:13px}.tt{min-height:calc(100dvh - 58px)!important}.tt:has(.khung){height:calc(100dvh - 58px)!important}.xt{height:58px}}
</style>"""
S = st.session_state


def doc(ten):
    return (GOC / f"{ten}.html").read_text("utf-8")


def thay(chu, mau, moi):
    """Thay đúng một chỗ; báo lỗi ngay nếu giao diện đã đổi."""
    kq, n = re.subn(mau, lambda _: moi, chu, count=1, flags=re.S)
    if n != 1:
        raise ValueError(f"Không tìm thấy chỗ cần thay: {mau}")
    return kq


def o_don(ma):
    mat, tt, mau, tieu_de, chi_tiet, nut = dl.DON[ma]
    nen, chu = mau.split(";")
    return (f'<article class="mot"><div class="mdau"><div class="mat">{betot(mat)}</div>'
            f'<span class="nhan" style="background:{nen};color:{chu}">{tt}</span></div>'
            f'<h2>{ma} {tieu_de}</h2><p>{chi_tiet}</p><a class="nut" href="Chat">{nut}</a></article>')


MOT = """<style>.mot{background:#DDF1E8;border-radius:16px;padding:28px;display:flex;flex-direction:column;gap:14px;align-items:flex-start;max-width:640px;width:100%;margin:auto}
.mot h2{margin:0;font:800 32px/1.2 'Baloo 2',sans-serif;color:#0A4D45}.mot p{margin:0;font-size:17px}.mdau{display:flex;align-items:center;justify-content:space-between;width:100%}.mat{width:120px;margin:-6px 0 0 -14px}.mat svg{display:block;width:100%}.mot .nhan{align-self:center}</style>"""


def ve_tra_cuu():
    ma, so = S.get("tra", ("", ""))
    h = doc("TraCuu").replace('value="DH10001"', f'value="{html.escape(ma)}" placeholder="DH10001"')
    h = h.replace('value="1234"', f'value="{html.escape(so)}" placeholder="1234"')
    co = dl.tra_don(ma, so)
    if co == "DH10001":
        return h
    if co:
        khoi = o_don(co)
    elif ma or so:
        khoi = (f'<article class="mot"><div class="mat">{betot("khong")}</div><h2>Mình chưa tìm thấy đơn</h2>'
                '<p>Mã đơn và số điện thoại chưa khớp. Bạn kiểm tra lại cả hai giúp mình nhé.</p></article>')
    else:
        khoi = (f'<article class="mot"><div class="mat">{betot("tra")}</div><h2>Tót tìm đơn nào cho bạn?</h2>'
                '<p>Nhập mã đơn và 4 số cuối điện thoại người gửi hoặc người nhận nhé.</p></article>')
    return MOT + thay(h, r'(?<=<section class="hop kq" aria-live="polite">).*?(?=</section>)', khoi)


def ve_dich_vu():
    kv, chu = S.get("phi", ("Nội tỉnh", "2"))
    h = doc("DichVu").replace('value="2"', f'value="{html.escape(chu)}"')
    if kv == "Ngoại tỉnh":
        h = h.replace(" checked>Nội tỉnh", ">Nội tỉnh").replace(">Ngoại tỉnh</label>", " checked>Ngoại tỉnh</label>")
    kg = dl.doc_kg(chu)
    if not kg:
        ruot = ('<p>Mình chưa tính được</p><b style="font:800 24px/1.2 \'Baloo 2\',sans-serif">Cân nặng phải là số lớn hơn 0.</b>'
                f'<div class="bt">{betot("khong")}</div>')
    elif not (phi := dl.tinh_phi(kv, kg)):
        ruot = ('<p>Mình chưa có phí cho mức này</p><b style="font:800 24px/1.2 \'Baloo 2\',sans-serif">Để nhân viên báo phí cho bạn nhé.</b>'
                f'<a class="nut" href="Chat" style="align-self:flex-start;margin-top:14px">Hỏi nhân viên</a><div class="bt">{betot("cham")}</div>')
    else:
        tong, dau, n, them = phi
        ruot = (f'<p>Phí tạm tính</p><strong>{dl.tien(tong)}</strong><dl><dt>1 kg đầu</dt><dd>{dl.tien(dau)}</dd>'
                + (f'<dt>Thêm {n} kg</dt><dd>{dl.tien(them)}</dd>' if n else "") + f'</dl><div class="bt">{betot("vui")}</div>')
    return thay(h, r'(?<=<div class="phi" aria-live="polite">).*?(?=</div></section>)', ruot)


def ve_chat():
    p, tin = S.chat, []
    for loai, mat, chu in p["tin"]:
        if loai == "ban":
            tin.append(f'<li class="ban"><div class="bb"><p>{html.escape(chu)}</p></div></li>')
        elif loai == "tot":
            tin.append(f'<li>{betot(mat)}<div class="bb"><p>{html.escape(chu)}</p></div></li>')
        else:
            _, _, _, tieu_de, chi_tiet, _ = dl.DON[chu]
            buoc = ("<ol><li><b>19/12</b>Đã lấy hàng</li><li><b>20/12</b>Nhập kho khai thác</li><li><b>21/12</b>Đang trung chuyển</li>"
                    "<li><b>22/12</b>Dự kiến giao</li></ol>") if chu == "DH10001" else ""
            tin.append(f'<li>{betot(mat)}<div class="bb don"><h2>{chu} {tieu_de}</h2><p>{chi_tiet}</p>{buoc}<a href="TraCuu">Xem chi tiết đơn</a></div></li>')
    h = thay(doc("Chat"), r'(?<=<ul class="thu">).*?(?=</ul></div><div class="goi">)', "".join(tin))
    return thay(h, r'(?<=<div class="goi">).*?(?=</div><form class="go">)',
                "".join(f'<button type="button">{html.escape(x)}</button>' for x in p["goi"]))


def ve_chat_xong():
    yc, h = S.get("yc_xong"), doc("ChatXong")
    if yc:
        for cu, moi in zip(("YC0012", "Chưa nhận được hàng", "DH10003"), yc):
            h = h.replace(f"<dd>{cu}</dd>", f"<dd>{moi}</dd>")
        return h
    khoi = ('<section class="gui"><h2>Bạn cần Tót nữa không?</h2><p>Phiên này không có yêu cầu nào cần gửi đi.</p><div>'
            '<a class="nut" href="Chat">Chat tiếp với Tót</a><a class="nut phu" href="TrangChu">Về trang chủ</a></div></section>')
    return thay(h, r'<section class="gui">.*?</section>', khoi)


def ve_man_hinh():
    def nhom(ten, ds):
        return f"<section><h2>{ten}</h2><ul>" + "".join(f'<li><a href="{k}">{t}</a></li>' for k, t in ds) + "</ul></section>"
    kh = [(k, v[1]) for k, v in TRANG.items() if not k.startswith("NV") and k != "ManHinh"]
    nv = [(k, v[1].replace("Nội bộ: ", "")) for k, v in TRANG.items() if k.startswith("NV")]
    kh += [(k, v) for k, v in KHAC.items() if not k.startswith("NV")]
    nv += [(k, v) for k, v in KHAC.items() if k.startswith("NV")]
    hoi = ["Nhìn trang chủ, bạn có biết ngay phải làm gì không?", "Bạn có tìm được đơn DH10004 mà không cần ai chỉ không?",
           "Tót nói chuyện đã dễ gần và dễ hiểu chưa?", "Trang nội bộ có thiếu thông tin nào bạn cần khi làm việc không?",
           "Có chỗ nào khó đọc hoặc khó bấm trên điện thoại không?"]
    css = re.search(r"<style>.*?</style>", doc("ChatXong"), re.S)[0]
    return css + """<style>.mh{padding:36px max(5%,16px);display:flex;flex-direction:column;gap:28px}.mh h1{margin:0;font:800 46px/1.1 'Baloo 2',sans-serif;color:#0A4D45}
.mh h2{margin:0 0 8px;font:800 24px/1.2 'Baloo 2',sans-serif;color:#0A4D45}.luoi{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:32px}
.mh ul{list-style:none;margin:0;padding:0}.mh li{border-bottom:1.5px solid #DDF1E8}.mh li a{display:flex;align-items:center;min-height:44px;font-weight:600}.mh ol{margin:0;padding-left:22px}.mh ol li{border:0;padding:5px 0}
.gy{background:#DDF1E8;border-radius:16px;padding:24px;align-self:start}@media(max-width:820px){.mh h1{font-size:36px}}</style>""" + (
        '<div class="tt"><main class="mh"><h1>Mọi màn hình</h1><div class="luoi">' + nhom("Website cho khách hàng", kh)
        + nhom("Nội bộ, chỉ dành cho nhân viên", nv) + '<section class="gy"><h2>Nhờ nhóm góp ý</h2><ol>'
        + "".join(f"<li>{x}</li>" for x in hoi) + "</ol></section></div></main></div>")


VE = {"TraCuu": ve_tra_cuu, "DichVu": ve_dich_vu, "Chat": ve_chat, "ChatXong": ve_chat_xong, "ManHinh": ve_man_hinh}


def di(ten):
    if ten in KHAC:
        S.man_khac = ten
        st.switch_page(P["Khac"])
    st.switch_page(P[ten])


def xu_ly(ten, v):
    toi, chu, o = v.get("toi", ""), v.get("chu", ""), v.get("o", {})
    if toi in ("ManHinh",) or ten == "ManHinh":
        di(toi)
    if "ăng xuất" in chu:
        S.pop("khach", None)
        di("NVDangNhap" if ten.startswith("NV") else "DangNhap")
    if ten in ("TrangChu", "TraCuu") and chu == "Tra cứu":
        S.tra = (o.get("ma", "").strip().upper()[:20], o.get("so", "").strip()[:4])
        di("TraCuu") if ten == "TrangChu" else st.rerun()
    if ten == "TraCuu" and chu in ("Mình chưa nhận được", "Nhờ nhân viên kiểm tra", "Nhờ giao lại", "Báo nhân viên", "Hỏi Tót về đơn này", "Hỏi Tót"):
        # Mang đơn đang xem sang khung chat để khách không phải nhập lại
        ma = dl.tra_don(*S.get("tra", ("", "")))
        if ma:
            S.chat["xac_minh"] = S.chat["ma"] = ma
            cau = {"Mình chưa nhận được": "Tôi chưa nhận được hàng", "Nhờ nhân viên kiểm tra": f"Đơn {ma} giao chậm",
                   "Nhờ giao lại": "Tôi muốn nhân viên giao lại đơn này", "Báo nhân viên": "Tôi muốn gặp nhân viên"}
            tra_loi(S.chat, cau.get(chu, f"Cho tôi hỏi về đơn {ma}"))
        di("Chat")
    if ten == "DichVu" and chu == "Tính phí":
        S.phi = (o.get("chon", "Nội tỉnh"), o.get("kg", "")[:10])
        st.rerun()
    if ten == "DichVu" and chu in ("Hỏi nhân viên", "Hỏi Tót về phí"):
        tra_loi(S.chat, "Hỏi nhân viên về phí" if chu == "Hỏi nhân viên" else "Hỏi phí")
        di("Chat")
    if ten == "Chat":
        if chu.lower() == "kết thúc chat" or (chu == "Gửi" and o.get("o0", "").strip().lower() == "kết thúc"):
            S.yc_xong = S.chat["yeu_cau"]
            S.chat = phien_moi()
            di("ChatXong")
        if chu == "Xem chi tiết đơn":
            S.tra = (S.chat["xac_minh"], dl.SO_MAU)
            di("TraCuu")
        if not toi:
            cau = o.get("o0", "").strip()[:500] if chu == "Gửi" else chu
            if cau:
                tra_loi(S.chat, cau)
            st.rerun()
    if ten == "DangNhap" and chu == "Đăng nhập" and toi == "DonCuaToi":
        S.khach = True
    if ten == "DonCuaToi" and v.get("ma"):
        S.tra = (v["ma"], dl.SO_MAU)
        di("TraCuu")
    if ten == "NVDangNhap" and chu == "Đăng nhập":
        t = o.get("t", "").lower()
        di("NVKhachCho" if t.startswith("cskh") else "NVQC" if t.startswith("qc") else "NVYeuCau")
    if toi in TRANG or toi in KHAC:
        di(toi)
    st.toast("Bản xem thử: phần này chưa hoạt động, nhóm xem hình thức trước nhé.")


def hien(ten):
    S.setdefault("chat", phien_moi())
    if ten == "Khac":
        that = S.get("man_khac", "TraCuuKhac")
        h, goi_y = doc(that), KHAC[that]
    else:
        that = ten
        h, goi_y = (VE[ten]() if ten in VE else doc(ten)), TRANG[ten][2]
    if S.get("khach"):  # đã đăng nhập: nút góc phải đổi thành tên khách
        h = h.replace('href="DangNhap">Đăng nhập</a><details>', 'href="DonCuaToi">Khách Mẫu</a><details>').replace(
            'href="DangNhap">Đăng nhập</a></nav>', 'href="DonCuaToi">Đơn của bạn</a></nav>')
    thanh = f'<div class="xt"><span>Bản xem thử. {goi_y}</span><a href="ManHinh">Mọi màn hình</a></div>'
    trang = thanh + h + THANH
    v = khung(data={"html": trang, "trang": that, "ma": hashlib.md5((trang + str(len(S.chat["tin"]))).encode()).hexdigest()},
              key="khung_" + ten, on_viec_change=lambda: None)
    if v.viec:
        xu_ly(ten, v.viec)


def tao(ten, duong, tieu_de):
    def chay():
        hien(ten)
    chay.__name__ = "trang_" + ten
    return st.Page(chay, title=tieu_de, url_path=duong or None, default=not duong)


P = {k: tao(k, v[0], v[1]) for k, v in TRANG.items()}
P["Khac"] = tao("Khac", "truong-hop-khac", "Trường hợp khác")
st.navigation(list(P.values()), position="hidden").run()
