# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Nhật Minh
- **Lớp:** HN-K25-CNTT1
- **Link repository:** https://github.com/nhatminhhangbot/HN-K25-CNTT1_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://gemini.google.com/app/4ae642c0d6eab565?hl=en

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [ x ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.05s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp                                                  | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ----------------------------------------------------------- | ----------------------- | ---------------- |
| TH1. Hàng rỗng                                              | Đúng                    | \_               |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       | Đúng                    | \_               |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng                    | \_               |
| TH4. Mã tiêm chủng không có trong hàng                      | Đúng                    | \_               |

### b) Độ phức tạp của roi_hang

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                              |
| ------------------------------------------------------ | ---------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                              | $O(n)$                 | Trong trường hợp xấu nhất phải duyệt tuần tự từ đầu hàng đến cuối hàng (hoặc đến khi không tìm thấy) qua tối đa $n$ phần tử. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | $O(1)$                 | Chỉ cần cập nhật lại vài con trỏ liên kết (và `head/tail/size` nếu cần) với số thao tác cố định không phụ thuộc $n$.         |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang không giảm (vẫn là $O(n)$). Vì dù việc tìm con trỏ nút trước hoặc gỡ nút khi đã có tham chiếu thuận tiện hơn, thao tác tìm node theo giá trị `value` trên danh sách chưa sắp xếp vẫn phải duyệt tuyến tính $O(n)$ trong trường hợp xấu nhất.
