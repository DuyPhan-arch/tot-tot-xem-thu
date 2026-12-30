# Tót Tót, bản xem thử giao diện

Dữ liệu trong bản này đều là giả lập. Tót trả lời theo mẫu, chưa nối AI.

## Cách 1: gửi nhóm một đường link (nên dùng)

1. Đăng nhập https://github.com, tạo repository mới, ví dụ `tot-tot-xem-thu`.
2. Bấm "uploading an existing file", kéo toàn bộ tệp và thư mục trong thư mục này vào, trừ `.venv` và `__pycache__` nếu có. Nhớ kéo cả thư mục `.streamlit` và `giao_dien`. Bấm "Commit changes".
3. Đăng nhập https://share.streamlit.io bằng tài khoản GitHub đó, bấm "Create app" và chọn triển khai từ GitHub.
4. Chọn repository vừa tạo, ô "Main file path" ghi `app.py`, bấm "Deploy".
5. Chờ vài phút rồi gửi đường link cho nhóm.

Repository công khai thì ai có link cũng xem được. Đừng đưa khóa API, mật khẩu hoặc dữ liệu thật vào đây.

## Cách 2: chạy trên máy

Cần cài Python trước (https://www.python.org). Trên Windows, mở `chay-thu.bat`. Lần đầu mất vài phút để cài.

Máy khác Windows:

    pip install -r requirements.txt
    streamlit run app.py

## Thử gì

- Đơn mẫu: DH10001 đến DH10005, 4 số cuối điện thoại là 1234.
- Chat: "Đơn DH10003 báo đã giao mà tôi chưa nhận", "Phí gửi 2 kg đi ngoại tỉnh?", "Tiền thu hộ của tôi bị thiếu".
- Trang nội bộ: bấm "Mọi màn hình" ở góc trên bên phải.

## Sửa ở đâu

- `tra_loi_mau.py`: câu trả lời của Tót. Sau này thay hàm `tra_loi` bằng phần gọi AI.
- `du_lieu_mau.py`: đơn hàng, bảng giá. Mức tối đa 30 kg là số tạm.
- `giao_dien/`: hình của từng trang.
