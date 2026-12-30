"""Dữ liệu giả lập. Sau này thay bằng cơ sở dữ liệu của Nhi."""
import math
import re

SO_MAU = "1234"  # 4 số cuối dùng chung cho mọi đơn mẫu

# mã: (nét mặt Tót, trạng thái, màu nền; màu chữ, tiêu đề, chi tiết, nút)
DON = {
    "DH10001": ("giao", "Đang trung chuyển", "#FFFFFF;#0A4D45", "đang trung chuyển",
                "Kho trung chuyển Bình Dương, cập nhật 10:30 ngày 21/12.", "Hỏi Tót"),
    "DH10002": ("giao", "Chờ giao hàng", "#FFC93C;#10241F", "sắp được giao",
                "Hàng đã tới kho gần bạn. Bạn để ý điện thoại giúp mình nhé.", "Hỏi Tót"),
    "DH10003": ("vui", "Giao thành công", "#1B7A4E;#FFFFFF", "đã giao xong",
                "Giao lúc 15:20 ngày 21/12. Nếu bạn chưa nhận được, báo mình ngay nhé.", "Mình chưa nhận được"),
    "DH10004": ("cham", "Đang trung chuyển", "#FFFFFF;#0A4D45", "đang bị trễ",
                "Đơn đã quá ngày dự kiến 20/12. Xin lỗi bạn, hệ thống chưa có ngày giao mới.", "Nhờ nhân viên kiểm tra"),
    "DH10005": ("cham", "Giao không thành công", "#B32A10;#FFFFFF", "chưa giao được",
                "Shipper gọi lúc 17:05 ngày 21/12 nhưng chưa gặp bạn. Hệ thống chưa có lịch giao lại.", "Nhờ giao lại"),
}

GIA = {"Nội tỉnh": (20000, 3000), "Ngoại tỉnh": (30000, 6000)}
KG_TOI_DA = 30  # số tạm để thử, chờ nhóm chốt


def doc_ma(chu):
    m = re.search(r"DH\s*(\d{5})", chu or "", re.I)
    return "DH" + m[1] if m else None


def tra_don(ma, so):
    ma = (ma or "").strip().upper()
    return ma if ma in DON and (so or "").strip() == SO_MAU else None


def doc_kg(chu):
    m = re.fullmatch(r"\s*(\d+(?:[.,]\d+)?)\s*(?:kg)?\s*", chu or "", re.I)
    return float(m[1].replace(",", ".")) if m else None


def tinh_phi(khu_vuc, kg):
    """Trả về (tổng, phí 1 kg đầu, số kg thêm, phí thêm); None nếu chưa có mức phí."""
    if kg > KG_TOI_DA:
        return None
    dau, them = GIA[khu_vuc]
    n = max(0, math.ceil(kg) - 1)
    return dau + n * them, dau, n, n * them


def tien(n):
    return f"{n:,}".replace(",", ".") + "đ"
