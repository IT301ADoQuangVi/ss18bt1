# Phân tích và thiết kế: Bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem bảng giá | Không có | Bản sao các mặt hàng theo giá tăng dần; cùng giá xếp theo tên | Không làm thay đổi thứ tự nhập trong danh sách gốc |
| Thêm mặt hàng | Tên, giá dạng chuỗi | Thêm cặp [tên đã bỏ khoảng trắng, giá] vào cuối; trả tên | Tên rỗng: `Tên mặt hàng không được để trống`; trùng tên không phân biệt hoa thường: `Mặt hàng đã có: <tên nhập>`; giá sai: `Giá phải là số nguyên từ 1000 đến 500000` |
| Đổi giá | Tên, giá mới dạng chuỗi | Trả tên, giá cũ, giá mới và cập nhật đúng mặt hàng | Không tìm thấy: `Không có mặt hàng <tên>`; giá sai: `Giá phải là số nguyên từ 1000 đến 500000`. Giá không hợp lệ không làm thay đổi bảng |
| Xem k món rẻ nhất | k dạng chuỗi | In k mặt hàng đầu tiên của bản đã sắp xếp | k không phải số nguyên hoặc ngoài [1, n]: `Số mặt hàng phải từ 1 đến <n>` |
| Thoát | Lựa chọn 5 | In số mặt hàng hiện có rồi kết thúc | Lựa chọn khác 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Tên được chuẩn hóa bằng cách bỏ khoảng trắng hai đầu và so sánh không phân biệt hoa thường. Giá phải chuyển được thành số nguyên và nằm trong đoạn 1.000 đến 500.000.

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng `make_items()`, giữ nguyên thứ tự hàng về.
2. Hiện menu và đọc lựa chọn.
3. Nếu chọn 1, gọi `sort_by_price` rồi in bản sao đã xếp.
4. Nếu chọn 2, đọc tên và giá, gọi `add_item`; bắt lỗi và in tiền tố `Lỗi:`.
5. Nếu chọn 3, đọc tên và giá mới, gọi `update_price`; bắt lỗi và in tiền tố `Lỗi:`.
6. Nếu chọn 4, đọc k, gọi `cheapest`; bắt lỗi và in tiền tố `Lỗi:`.
7. Nếu chọn 5, in số mặt hàng và thoát. Lựa chọn không hợp lệ thì thông báo rồi quay lại menu.

Các hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả hoặc ném `ValueError`, không gọi `input()` hay `print()`.

## 3. Selection sort trên bản chép

### Các bước

- B1: Tạo danh sách mới, sao chép từng cặp thành một cặp mới `[tên, giá]`.
- B2: Với mỗi vị trí i từ 0 đến n-2, tạm xem i là vị trí nhỏ nhất.
- B3: Duyệt các vị trí phía sau i; so sánh khóa `(giá, tên.casefold())` để tìm mặt hàng đứng trước.
- B4: Đổi chỗ phần tử nhỏ nhất tìm được với phần tử ở i.
- B5: Lặp lại cho đến khi phần chưa xếp chỉ còn một phần tử; trả bản sao.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép từng cặp tên, giá]
    B --> C[Đặt i = 0]
    C --> D{i < n - 1?}
    D -- Không --> H[Trả danh sách đã xếp]
    D -- Có --> E[Đặt min_index = i, j = i + 1]
    E --> F{j < n?}
    F -- Có --> G[So sánh khóa giá và tên; cập nhật min_index nếu nhỏ hơn]
    G --> I[j = j + 1]
    I --> F
    F -- Không --> J[Đổi chỗ i và min_index]
    J --> K[i = i + 1]
    K --> D
    H --> L([Kết thúc])
```

### Chạy tay trên 5 mặt hàng mẫu

Ban đầu: `[Cải ngọt 18000, Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cà rốt 22000]`

| Lượt | Phần tử nhỏ nhất của đoạn chưa xếp | Danh sách sau lượt |
|---|---|---|
| B1 (i=0) | Hành lá 8000 | Hành lá 8000, Cà chua 25000, Cải ngọt 18000, Khoai tây 32000, Cà rốt 22000 |
| B2 (i=1) | Cải ngọt 18000 | Hành lá 8000, Cải ngọt 18000, Cà chua 25000, Khoai tây 32000, Cà rốt 22000 |
| B3 (i=2) | Cà rốt 22000 | Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Khoai tây 32000, Cà chua 25000 |
| B4 (i=3) | Cà chua 25000 | Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000 |

Kết quả cuối: `Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000`.

## 4. Số phép so sánh

Ở mỗi lượt, Selection sort so sánh lần lượt n-1, n-2, ..., 1 phần tử. Tổng số phép so sánh khóa là:

`(n-1) + (n-2) + ... + 1 = n(n-1)/2`

Vì vậy độ phức tạp thời gian là O(n²), bộ nhớ phụ là O(n) do tạo bản sao. Với n=2.000, số phép so sánh là `2000 × 1999 / 2 = 1.999.000`.

Selection sort vẫn phải quét hết đoạn chưa xếp ở mọi lượt để xác định phần tử nhỏ nhất, kể cả khi dữ liệu đã gần hoặc hoàn toàn có thứ tự. Vì thế số phép so sánh không giảm theo mức độ có thứ tự ban đầu.

## 5. Vì sao phải chép từng cặp

Nếu chỉ tạo list ngoài mới nhưng giữ nguyên tham chiếu đến các cặp con, hai danh sách vẫn dùng chung các cặp `[tên, giá]`. Khi đổi giá ở danh sách gốc sau lúc lấy bản sắp xếp, giá trong bản sắp xếp cũng đổi theo. Sao chép từng cặp tạo ra các list con độc lập, nên việc đổi giá trong bảng gốc không làm thay đổi kết quả đã lấy và thao tác sắp xếp không phá thứ tự nhập hàng.
