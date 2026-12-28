"""
Khung Playwright để kết nối website của bạn.
Chỉ dùng trên website bạn sở hữu hoặc được ủy quyền. Không tự động thanh toán,
nạp/rút tiền, vượt CAPTCHA hoặc bỏ qua xác nhận của người dùng.
"""
import os
from playwright.sync_api import sync_playwright

SITE_URL = os.getenv("SITE_URL", "https://example.com")
# Thay các selector dưới đây sau khi biết cấu trúc trang được ủy quyền.
ORDER_NAME = "[data-testid='order-name']"
ORDER_PRICE = "[data-testid='order-price']"
SUBMIT_BUTTON = "button[type='submit']"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(SITE_URL, wait_until="domcontentloaded")
    print("Đã mở:", page.url)
    print("Hãy đăng nhập thủ công nếu cần; không nhập mật khẩu vào script.")
    input("Sau khi trang đơn hàng đã sẵn sàng, nhấn Enter để đọc thông tin... ")

    try:
        name = page.locator(ORDER_NAME).first.inner_text(timeout=5000)
        price = page.locator(ORDER_PRICE).first.inner_text(timeout=5000)
    except Exception as exc:
        print("Chưa đọc được đơn. Cần cấu hình selector đúng:", exc)
        browser.close()
        raise SystemExit(1)

    print("Đơn hàng:", name)
    print("Giá trị:", price)
    approval = input("Nếu thông tin đúng và bạn có quyền gửi đơn, nhập GUI DON để tiếp tục: ")
    if approval.strip() == "GUI DON":
        page.locator(SUBMIT_BUTTON).click()
        print("Đã nhấn nút gửi. Hãy kiểm tra kết quả hiển thị trên website.")
    else:
        print("Đã hủy, không gửi đơn.")

    input("Nhấn Enter để đóng trình duyệt...")
    browser.close()
