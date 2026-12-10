# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Tiền gửi (str), lãi suất (str) | in thông tin đã vừa nhập | Tiền hoặc lãi suất sai: Lỗi: <thông báo> |
| 2 | Số tháng (int) | in Sau n tháng: <số dư> | Chưa nhập thông tin: Chưa nhập tiền gửi và lãi suất; nhập sai: Lỗi: <thông báo> |
| 3 | Số tiền mục tiêu (int) | in Cần <k> tháng để đạt <tiền>. | Đã đạt mục tiêu: 0 tháng; lãi tháng bằng 0: `Số dư không tăng, không bao giờ đạt mục tiêu`; quá 600 tháng: `Cần hơn 600 tháng để đạt mục tiêu` |
| 4 | Số năm (int) | In số dư cuối mỗi năm | Chưa nhập thông tin hoặc nhập sai: `Lỗi: <thông báo>` theo quy định |
| 5 | Lựa chọn menu (st`) | In lời chào tạm biệt và kết thúc chương trình | Lựa chọn menu sai: `Lỗi: <thông báo>` |


## 2. Luồng chương trình
Hiển thị menu và nhận lựa chọn từ người dùng.
Xử lý theo lựa chọn:
   - **Chức năng 1:** Nhập tiền gửi và lãi suất, hợp lệ thì lưu lại, sai thì thông báo lỗi
   - **Chức năng 2:** Nhập số tháng, kiểm tra từ 1 đến 600, sau đó gọi balance_after để tính số dư
   - **Chức năng 3:** Nhập số tiền mục tiêu, gọi months_to_reach để tìm số tháng cần thiết
   - **Chức năng 4:** Nhập số năm, gọi yearly_table để in số dư cuối mỗi năm
   - **Chức năng 5:** In lời chào tạm biệt
   - **Lựa chọn khác:** In thông báo lỗi và quay lại menu
Sau mỗi chức năng, quay lại menu cho đến khi người dùng chọn thoát

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after` | Khi số tháng còn lại bằng 0, trả về số dư hiện tại | Tính lãi tháng hiện tại, cộng vào số dư rồi gọi lại hàm với số tháng giảm 1 | Số tháng giảm 1 sau mỗi lần gọi, cuối cùng bằng 0 |
| `months_to_reach` | Nếu số dư hiện tại đã đạt mục tiêu thì trả về 0 tháng. Nếu lãi tháng bằng 0 thì kết luận không thể đạt mục tiêu. Nếu đã dùng hết 600 tháng mà chưa đạt thì kết luận cần hơn 600 tháng | Tính lãi tháng, cộng vào số dư rồi gọi lại hàm với số tháng còn lại giảm 1 | Mỗi lần gọi đều giảm số tháng còn lại, nếu không có lãi thì dừng ngay, không gọi tiếp vô hạn |
| `yearly_table` | Khi số năm còn lại bằng 0 thì kết thúc | Tính số dư sau 12 tháng, in số dư cuối năm đó rồi gọi lại hàm với số năm giảm 1 | Số năm còn lại giảm 1 sau mỗi lần gọi, cuối cùng bằng 0.|


## 4. Độ sâu đệ quy và giới hạn 600 tháng
months_to_reach: Giới hạn 600 tháng, cần tối đa 601 tầng gọi. Nếu chưa đạt mục tiêu sau 600 tháng thì dừng, không gọi thêm, em Py có giới hạn độ sâu đệ quy mặc định thường vào khoảng 1.000 tầng gọi nên giới hạn 600 tháng giúp months_to_reach tránh lỗi RecursionError