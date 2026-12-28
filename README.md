# Quản lý săn đơn — bản demo

## Chạy giao diện
Mở `index.html` bằng Chrome/Edge. Không cần cài đặt. Dữ liệu demo lưu trong localStorage.

## Tự động hóa website được ủy quyền
1. Cài Python 3.10+.
2. Chạy `pip install playwright` rồi `playwright install chromium`.
3. Đặt biến môi trường `SITE_URL` thành địa chỉ website bạn được phép tự động thao tác.
4. Sửa các selector trong `automation.py` theo HTML thực tế của website.
5. Chạy `python automation.py`.

Script mở trình duyệt hiển thị, để bạn đăng nhập thủ công và yêu cầu xác nhận trước khi nhấn gửi.
Không dùng để tự động thanh toán, vượt CAPTCHA, né giới hạn, hoặc gửi đơn trái phép.
