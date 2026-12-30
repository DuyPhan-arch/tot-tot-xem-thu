"""Câu trả lời mẫu của Tót. Chưa nối AI: chỉ dò từ khóa.
Sau này Hưng thay hàm tra_loi() bằng phần gọi AI, các trang không phải sửa."""
import re

from du_lieu_mau import DON, SO_MAU, doc_ma, tien, tinh_phi

CHAO = ("Có Tót đây! Mình là trợ lý AI của phòng Dịch vụ khách hàng. "
        "Bạn cần tìm đơn, hỏi phí hay báo sự cố?")


def phien_moi():
    return {"tin": [("tot", "chao", CHAO)], "goi": ["Tìm đơn", "Hỏi phí", "Báo sự cố"],
            "cho": None, "ma": None, "xac_minh": None, "viec": None, "yeu_cau": None}


def tra_loi(p, chu):
    """p là phiên chat, chu là câu khách vừa nhắn."""
    p["tin"].append(("ban", "", chu))
    p["goi"] = []
    t, cho = chu.lower().strip(), p["cho"]
    p["cho"] = None

    def noi(mat, cau, *goi):
        p["tin"].append(("tot", mat, cau))
        p["goi"] = list(goi)

    ma = doc_ma(chu)
    if ma:
        p["ma"] = ma
        if "chưa nhận" in t:
            p["viec"] = "chua_nhan"
        elif re.search("giao gấp|hối|trễ|chậm", t):
            p["viec"] = "hoi_giao"
        if p["xac_minh"] == ma:
            return _ve_don(p, noi)
        p["cho"] = "so"
        return noi("tra", "Bạn cho mình 4 số cuối điện thoại người gửi hoặc người nhận nhé. "
                          "Khớp số thì mình mới mở đơn được.")
    if cho == "so" and re.fullmatch(r"\d{4}", t):
        if p["ma"] in DON and t == SO_MAU:
            p["xac_minh"] = p["ma"]
            return _ve_don(p, noi)
        return noi("khong", "Mã đơn và số điện thoại chưa khớp. Bạn kiểm tra lại cả hai giúp mình nhé.", "Tìm đơn")
    if cho == "sdt":
        so = re.sub(r"\D", "", t)
        if t == "không để lại số":
            return noi("cham", "Không sao. Mình chưa chuyển cho nhân viên vì chưa có số để liên hệ lại. "
                               "Bạn vẫn hỏi mình việc khác được nhé.", "Tìm đơn", "Hỏi phí")
        if so:
            if re.fullmatch(r"0\d{9}", so):
                return noi("vui", f"Mình đã chuyển cho nhân viên, kèm số {so[:4]} {so[4:7]} {so[7:]} và nội dung chat này. "
                                  "Bạn không cần kể lại từ đầu đâu.", "Sửa số", "Kết thúc chat")
            p["cho"] = "sdt"
            return noi("khong", "Số này chưa đủ 10 chữ số. Bạn kiểm tra rồi gửi lại giúp mình nhé.", "Không để lại số")
    if t == "sửa số":
        p["cho"] = "sdt"
        return noi("tra", "Bạn gửi lại số điện thoại đúng giúp mình nhé.", "Không để lại số")
    if re.search("nhân viên|thu hộ|cod|khiếu nại|phí chưa đúng", t):
        p["cho"] = "sdt"
        return noi("tra", "Việc này cần nhân viên kiểm tra. Bạn cho mình số điện thoại để nhân viên liên hệ lại nhé.",
                   "Không để lại số")
    if "chưa nhận" in t:
        p["viec"] = "chua_nhan"
        return _ve_don(p, noi) if p["xac_minh"] else noi("cham", "Mình xin lỗi bạn. Bạn gửi mình mã đơn để mình kiểm tra nhé.")
    if re.search("giao gấp|hối|trễ|chậm|giao lại", t):
        p["viec"] = "hoi_giao"
        return _ve_don(p, noi) if p["xac_minh"] else noi("tra", "Bạn gửi mình mã đơn để mình kiểm tra nhé.")
    if "báo sự cố" in t:
        return noi("cham", "Bạn đang gặp chuyện gì?", "Tôi chưa nhận được hàng", "Đơn giao chậm", "Tiền thu hộ chưa khớp")
    if re.search(r"phí|\bkg\b|bao nhiêu tiền|giá", t):
        return _ve_phi(t, noi)
    if re.search("chắc chắn|mai|khi nào|bao giờ", t) and p["xac_minh"]:
        return noi("tra", "Ngày giao trên đơn là dự kiến, chưa được đảm bảo. "
                          "Bạn hỏi lại mình khi có cập nhật mới nhé.", "Gặp nhân viên", "Hỏi đơn khác")
    if re.search("tìm đơn|đơn khác|kiểm tra|tra cứu|đơn", t):
        p["viec"] = None
        return noi("tra", "Bạn gửi mình mã đơn nhé, ví dụ DH10001.")
    if re.search("cảm ơn|cám ơn", t):
        return noi("vui", "Không có gì đâu bạn! Bạn cần thêm gì nữa không?", "Tìm đơn", "Kết thúc chat")
    if re.search("^(chào|hi|hello|xin chào|alo)", t):
        return noi("chao", "Chào bạn! Bạn cần tìm đơn, hỏi phí hay báo sự cố?", "Tìm đơn", "Hỏi phí", "Báo sự cố")
    noi("khong", "Mình chưa có thông tin chắc chắn về việc này. Để mình hỏi nhân viên giúp bạn nhé?", "Hỏi nhân viên")


def _ve_don(p, noi):
    ma, viec = p["xac_minh"], p["viec"]
    p["viec"] = None
    if viec == "chua_nhan" and ma == "DH10003":
        p["yeu_cau"] = ("YC0012", "Chưa nhận được hàng", ma)
        return noi("cham", "Mình xin lỗi bạn. Khi bạn kết thúc chat, mình sẽ gửi yêu cầu kiểm tra, "
                           "dự kiến 2–3 ngày làm việc.", "Kết thúc chat")
    if viec == "hoi_giao" and ma == "DH10004":
        return noi("cham", "Mình xin lỗi vì đơn đến trễ. Đơn này đã có yêu cầu hối giao YC0009 đang được xử lý, "
                           "nên mình không gửi trùng. Bạn để ý điện thoại để nhận hàng nhé.", "Gặp nhân viên", "Kết thúc chat")
    p["tin"].append(("don", DON[ma][0], ma))
    if ma == "DH10003":
        p["goi"] = ["Tôi chưa nhận được hàng", "Hỏi đơn khác", "Kết thúc chat"]
    else:
        p["goi"] = ["Sao giao chậm?" if ma == "DH10004" else "Khi nào giao?", "Gặp nhân viên", "Hỏi đơn khác"]


def _ve_phi(t, noi):
    kv = "Ngoại tỉnh" if "ngoại" in t else "Nội tỉnh" if "nội" in t else None
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*kg", t)
    kg = float(m[1].replace(",", ".")) if m else 0
    if not (kv and kg):
        return noi("tra", "Bạn gửi nội tỉnh hay ngoại tỉnh, hàng nặng bao nhiêu kg?", "Nội tỉnh 2 kg", "Ngoại tỉnh 2 kg")
    phi = tinh_phi(kv, kg)
    if not phi:
        return noi("cham", "Mình chưa có phí cho mức cân này. Để nhân viên báo phí cho bạn nhé?", "Hỏi nhân viên")
    noi("vui", f"Phí tạm tính gửi {kv.lower()} {m[1]} kg là {tien(phi[0])}. Đây là giá minh họa.", "Hỏi phí khác", "Kết thúc chat")
