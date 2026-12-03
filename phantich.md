PHÂN TÍCH BÀI TOÁN VIETJET
1. Input / Output
Chức năng 1: Nhập cách xem, số lượng; in danh sách hành khách.
Chức năng 2: Nhập thông tin và check-in, chèn đúng thứ tự mã.
Chức năng 3: Nhập mã, tìm tuần tự hoặc tìm có dừng sớm.
Chức năng 4: Thống kê tổng kg và số người vượt 20 kg.
Chức năng 5: Thoát chương trình.
2. Luồng chương trình

Khởi tạo danh sách → Hiển thị menu → Nhập lựa chọn → Thực hiện chức năng → Quay lại menu hoặc thoát.

3. Số lần so sánh
Mã tìm	Tuần tự	Dừng sớm
DN452	4	4
CA000	6	3
AA000	6	1
ZZ999	6	6

Dừng sớm có lợi khi mã cần tìm nhỏ hơn mã đầu tiên lớn hơn nó. Không có lợi khi mã ở cuối hoặc lớn hơn tất cả mã.

Tuần tự: O(n).
Dừng sớm: O(n).
4. Độ phức tạp
Check-in: O(n) tìm vị trí và O(n) chèn, tổng O(n).
Thống kê hành lý: O(n), bộ nhớ phụ O(1) vì chỉ dùng các biến đếm và tổng, không tạo danh sách mới.
5. Xử lý lỗi
Mã sai định dạng hoặc trùng: báo lỗi.
Họ tên trống, hành lý ngoài 0–40 kg: báo lỗi, giữ nguyên danh sách.
Số hành khách không hợp lệ: báo lỗi.
Menu sai: thông báo và yêu cầu nhập lại.
Chèn mã nhỏ nhất hoặc lớn nhất vẫn đảm bảo danh sách tăng dần.