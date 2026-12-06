# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

**Quy định dữ liệu đầu vào:**

- Số tiền phải là số nguyên.
- Phải là bội số của 10.000đ.
- Giá trị nhỏ nhất: 10.000đ.
- Giá trị lớn nhất: 3.000.000đ.
- Các mệnh giá: 500.000đ, 200.000đ, 100.000đ, 50.000đ, 20.000đ, 10.000đ.
- Một cách đổi được xác định bằng số tờ của từng mệnh giá, không phân biệt thứ tự đưa tiền.

## 2. Luồng chương trình

**Bước 1:** Khởi động chương trình, tạo danh sách lịch sử đổi tiền rỗng.

**Bước 2:** Hiển thị menu chính gồm 5 chức năng và nhận lựa chọn của người dùng.

**Bước 3:** Xử lý theo lựa chọn:

- Chọn 1: Nhập số tiền, kiểm tra dữ liệu, gọi `fewest_notes`, in phương án ít tờ nhất và lưu lịch sử.
- Chọn 2: Hiển thị menu phụ, chọn giải pháp 1 hoặc 2, nhập số tiền, kiểm tra dữ liệu, gọi hàm đếm tương ứng và in kết quả.
- Chọn 3: Hiển thị lịch sử đổi tiền trong phiên. Nếu chưa có dữ liệu thì thông báo chưa có lượt đổi nào.
- Chọn 4: Gọi `benchmark` với ba số tiền 500.000đ, 1.000.000đ và 1.500.000đ, sau đó in bảng so sánh thời gian.
- Chọn 5: In lời chào và kết thúc chương trình.

**Bước 4:** Nếu dữ liệu nhập sai, bắt lỗi và hiển thị thông báo phù hợp, không làm chương trình dừng đột ngột.

**Bước 5:** Nếu chưa chọn thoát, quay lại menu chính và tiếp tục nhận lựa chọn.

## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (đệ quy thông thường)

**Ý tưởng:**

Với mỗi mệnh giá đang xét, chương trình chia thành hai trường hợp:

1. Lấy thêm một tờ của mệnh giá hiện tại: giảm số tiền còn lại, giữ nguyên chỉ số `i` để tiếp tục sử dụng mệnh giá đó.
2. Bỏ qua mệnh giá hiện tại: giữ nguyên số tiền, tăng chỉ số `i` để xét mệnh giá tiếp theo.

Kết quả là tổng số cách của hai trường hợp.

**Điều kiện dừng:**

- `amount == 0`: Đã đổi đủ tiền, trả về 1 cách.
- `amount < 0` hoặc `i >= len(DENOMS)`: Không thể đổi hợp lệ, trả về 0.

**Cây lời gọi với 50.000đ (minh họa):**

Xét các mệnh giá 50.000đ, 20.000đ, 10.000đ:

```text
count_ways_v1(50000, 0)
|
|-- Lấy 50.000đ
|   |
|   |-- amount = 0
|   |-- Kết quả: 1 cách
|
|-- Bỏ 50.000đ
    |
    |-- Xét 20.000đ
        |
        |-- Lấy 20.000đ
        |   |
        |   |-- Còn 30.000đ
        |   |-- Tiếp tục lấy 20.000đ hoặc bỏ
        |
        |-- Bỏ 20.000đ
            |
            |-- Xét 10.000đ
            |-- Còn 50.000đ
            |-- Có 1 cách dùng 5 tờ 10.000đ
```

Với đầy đủ 6 mệnh giá, tổng kết quả là **4 cách đổi 50.000đ**:

- 1 tờ 50.000đ.
- 1 tờ 20.000đ và 3 tờ 10.000đ.
- 2 tờ 20.000đ và 1 tờ 10.000đ.
- 5 tờ 10.000đ.

**Mã giả:**

```text
count_ways_v1(amount, i):
    Nếu amount = 0:
        trả về 1

    Nếu amount < 0 hoặc hết mệnh giá:
        trả về 0

    take_one = count_ways_v1(amount - DENOMS[i], i)
    skip_denom = count_ways_v1(amount, i + 1)

    trả về take_one + skip_denom
```

**Vì sao giải pháp 1 chậm?**

Đệ quy tạo ra nhiều nhánh lựa chọn. Nhiều nhánh khác nhau có thể đi đến cùng một trạng thái `(amount, i)`.

Ví dụ, cùng một số tiền còn lại và cùng một mệnh giá đang xét có thể được tính lại nhiều lần từ những nhánh khác nhau.

Do không lưu kết quả đã tính, chương trình phải thực hiện lại các phép tính đó. Số lời gọi hàm tăng nhanh khi số tiền cần đổi tăng, làm thời gian thực hiện lớn.

### Giải pháp 2 (đệ quy có ghi nhớ kết quả - Memoization)

**Ý tưởng:**

Giải pháp 2 vẫn sử dụng hai lựa chọn giống giải pháp 1 nhưng bổ sung bộ nhớ đệm bằng `@lru_cache(maxsize=None)`.

Mỗi trạng thái `(amount, i)` sau khi tính xong sẽ được lưu lại.

Khi gặp lại trạng thái đó, chương trình lấy kết quả đã lưu thay vì tính toán lại.

**Mã giả:**

```text
count_ways_v2(amount, i):
    Nếu amount = 0:
        trả về 1

    Nếu amount < 0 hoặc hết mệnh giá:
        trả về 0

    Nếu trạng thái đã được lưu:
        trả về kết quả đã lưu

    take_one = count_ways_v2(amount - DENOMS[i], i)
    skip_denom = count_ways_v2(amount, i + 1)

    result = take_one + skip_denom
    Lưu result vào bộ nhớ đệm

    trả về result
```

**Ưu điểm:**

- Tránh tính toán lặp lại các trạng thái đã gặp.
- Giảm đáng kể số lần gọi hàm thực hiện tính toán.
- Vẫn giữ cách giải quyết bằng đệ quy.
- Xử lý được số tiền 3.000.000đ trong thời gian dưới 1 giây trên máy đáp ứng yêu cầu kiểm tra.

## 4. So sánh

| Tiêu chí              | Giải pháp 1                                                    | Giải pháp 2                                                        |
| --------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------ |
| Tốc độ                | Chậm do tính toán lặp lại nhiều lần.                           | Nhanh hơn nhờ lưu kết quả đã tính.                                 |
| Bộ nhớ phụ            | Không sử dụng bộ nhớ đệm, chủ yếu dùng ngăn xếp đệ quy.        | Tốn thêm bộ nhớ để lưu các trạng thái và kết quả.                  |
| Độ sâu đệ quy         | Có thể sâu theo số tờ tiền và số mệnh giá.                     | Độ sâu đệ quy tương tự giải pháp 1; không loại bỏ giới hạn độ sâu. |
| Độ dễ đọc             | Dễ hiểu, thể hiện trực tiếp hai lựa chọn lấy hoặc bỏ mệnh giá. | Phức tạp hơn một chút do có thêm cơ chế ghi nhớ kết quả.           |
| Phù hợp quầy đổi tiền | Không phù hợp khi cần tính số cách với số tiền lớn.            | Phù hợp hơn vì tính toán nhanh và tránh lặp lại trạng thái.        |

### Phiên bản Python, máy đo

_Số liệu được lấy bằng cách chạy chức năng 4 trong chương trình, sử dụng `timeit` để đo thời gian thực hiện. Thời gian có thể khác nhau tùy cấu hình máy và phiên bản Python._

### Lựa chọn và lý do

Em lựa chọn **giải pháp 2 (đệ quy kết hợp Memoization)** để sử dụng trong hệ thống đếm số cách đổi tiền.

Lý do:

- Cả hai giải pháp đều cho kết quả chính xác như nhau.
- Giải pháp 2 hạn chế việc tính toán lại những trạng thái đã gặp.
- Tốc độ xử lý nhanh hơn rõ rệt khi số tiền cần đổi tăng.
- Đáp ứng yêu cầu xử lý 3.000.000đ trong vòng 1 giây mà không cần tăng giới hạn đệ quy.
- Phù hợp với nghiệp vụ quầy đổi tiền vì cần trả kết quả nhanh và chính xác.

Giải pháp 1 vẫn được giữ lại để minh họa phương pháp đệ quy cơ bản và làm cơ sở so sánh hiệu năng với giải pháp 2.
