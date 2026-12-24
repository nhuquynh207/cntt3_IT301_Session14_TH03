# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1. Tạo đơn | sdt (str), dòng thuốc (str, dạng MA xSL, ...) | Mã đơn mới tạo (DTxxxx) | Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Dòng thuốc sai dạng: phan sai; Thuốc lặp trong đơn: MA |
| 2.1. Tra cứu - Danh sách đơn | sdt (str) | Các đơn: DTxxxx, DTyyyy | Khách so chua co don |
| 2.2. Tra cứu - Thuốc mua nhiều nhất | sdt (str) | Mua nhiều nhất: MA (tong) | Khách so chua co don |
| 3. Hủy đơn | ma_don (str, dạng DTxxxx) | Xác nhận hủy đơn thành công | Không có đơn MA |
| 4. Thoát | Lựa chọn 4 | Thoát vòng lặp CLI | Không có |

## 2. Luồng chương trình

- Khởi tạo orders = {}, by_phone = {}, next_seq = 1 từ make_book().
- Vào vòng lặp menu 1..4:
  - Chọn 1 (Tạo đơn): đọc sdt và dòng thuốc. Bỏ khoảng trắng trong sdt, kiểm tra đủ 10 chữ số và bắt đầu bằng 0. Tách dòng thuốc theo dấu phẩy, kiểm tra từng phần dạng MA xSL (mã 2-8 ký tự chữ hoặc số, số lượng 1-10), dùng set kiểm tra trùng theo mã viết hoa. Nếu lỗi thì in thông báo lỗi, không tăng next_seq, không ghi vào orders hay by_phone. Nếu hợp lệ thì tăng next_seq, tạo mã DTxxxx, lưu vào orders và nối mã vào by_phone[sdt].
  - Chọn 2 (Tra cứu theo khách): đọc sdt và lựa chọn phụ 1 hoặc 2. Lấy danh sách mã từ by_phone. Nếu rỗng thì in Khách so chua co don. Nếu chọn 1 thì in danh sách mã theo thứ tự tạo. Nếu chọn 2 thì cộng dồn số lượng thuốc qua các đơn còn trong orders, nếu bằng nhau thì lấy mã xuất hiện trước.
  - Chọn 3 (Hủy đơn): đọc mã đơn. Nếu không có trong orders thì in Không có đơn MA. Nếu có thì xóa mã khỏi orders và xóa mã khỏi danh sách của khách trong by_phone.
  - Chọn 4 (Thoát): dừng vòng lặp.
  - Nhập sai lựa chọn: báo lỗi nhẹ, không dừng chương trình, quay lại menu.

## 3. Hai dict sau từng thao tác

| Thao tác | orders | by_phone |
| --- | --- | --- |
| Khởi tạo từ make_book() | DT0001, DT0002, DT0003 | 0912345678: [DT0001, DT0003], khách còn lại: [DT0002] |
| Tra cứu 0912345678 (mục 1 và 2) | Không đổi | Không đổi |
| Tạo đơn lỗi (PARA x1, VITC x2, para x3) | Không đổi (vẫn tới DT0003) | Không đổi |
| Tạo đơn lỗi (AMOX 2) | Không đổi (vẫn tới DT0003) | Không đổi |
| Hủy DT0001 | Xóa DT0001, còn DT0002, DT0003 | 0912345678: [DT0003] |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- Tạo mã đơn sau khi validate xong để tránh đơn lỗi làm tăng bộ đếm và gây nhảy số mã đơn.
- Tra cứu theo khách bằng by_phone có độ phức tạp O(1) trung bình để lấy danh sách mã đơn của khách, sau đó chỉ duyệt số đơn của riêng khách đó; nếu duyệt list toàn bộ đơn thì mỗi lần tra tốn O(N) với N là tổng số đơn của chuỗi nhà thuốc.