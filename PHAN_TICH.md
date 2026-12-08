# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem quầy | Không cần nhập | Mỗi thuốc một dòng; cuối cùng in Đang lưu size/capacity ô, đã chép copies lần | items() chỉ lấy size phần tử, bỏ qua ô None |
| 2. Nhập thuốc | Mã, tên (chuỗi); số hộp (chuỗi) | Mã mới: Đã thêm mới <mã>: còn <n> hộp.; mã cũ: Đã cộng thêm <mã>: còn <n> hộp. | Mã sai: Mã thuốc phải có dạng LC và 3 chữ số; số hộp sai: Số hộp phải là số nguyên dương; tên mới rỗng: Tên thuốc không được để trống. Mã cũ bỏ qua tên |
| 3. Tra cứu | Mã thuốc (chuỗi) | Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã). | Không tìm thấy: Không có thuốc này (so sánh <k> mã). |
| 4. Bán thuốc | Mã thuốc, số hộp cần bán (chuỗi) | Bán thành công thì trừ số hộp và in số còn lại | Mã không có: Không có thuốc <MÃ>; số hộp sai: Số hộp phải là số nguyên dương; bán quá tồn: Không đủ hàng: còn <n> hộp. Khi lỗi, quầy giữ nguyên |
| 5. Thoát | Không cần nhập | Đã đóng quầy. Chúc sức khỏe! | — |
| Menu | Lựa chọn (chuỗi) | Thực hiện chức năng 1–5 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
-Tạo quầy bằng make_shelf() với ba thuốc mẫu.
-In menu, đọc lựa chọn.
-Nếu chọn 1: duyệt items() và in từng thuốc, sau đó in size, capacity, copies.
-Nếu chọn 2: đọc mã, tên, số hộp; chuẩn hóa/kiểm tra mã và số hộp. Nếu mã tồn tại thì cộng số hộp; nếu chưa có thì kiểm tra tên rồi thêm mới. Bắt ValueError để tiếp tục menu.
-Nếu chọn 3: gọi find, in vị trí và số lần so sánh hoặc thông báo không tìm thấy.
-Nếu chọn 4: kiểm tra mã, số hộp, tồn kho; chỉ trừ khi đủ hàng. Bắt lỗi để tiếp tục menu.
-Nếu chọn 5: in lời chào và kết thúc; lựa chọn khác in thông báo menu sai rồi lặp lại.
## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
|1 |1 |1 |0 |
|2 |2 |2 |1 |
|3 |3 |4 |3 |
|4 |4 |4 |3 |
|5 |5 |8 |7 |
|6 |6 |8 |7 |
|7 |7 |8 |7 |
|8 |8 |8 |7 |
|9 |9 |16 |15 |

Tổng số lần chép khi thêm n thuốc:
Khi capacity tăng theo lũy thừa của 2, tổng số phần tử phải chép là 1 + 2 + 4 + ... + 2^k, nhỏ hơn 2n (với k là lần tăng capacity cuối cùng). Vì vậy tổng chi phí chép là O(n), trung bình mỗi lần append có chi phí O(1) (amortized). Riêng lần mảng đầy phải đổi vùng và chép có chi phí O(n); lần không đổi vùng chỉ gán một ô nên O(1)

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
|append không đổi vùng | O(1) | Gán phần tử vào _data[size], tăng size |
|append có đổi vùng | O(n) | Tạo mảng mới và chép n phần tử đang có |
|append trung bình | O(1) amortized | Tổng số lần chép qua n lần thêm là O(n) |
|find | O(n) | Tìm tuyến tính, tối đa n lần so sánh; đầu: 1, cuối/không có: n |
|items | O(n) | Duyệt và tạo danh sách gồm đúng n phần tử |
