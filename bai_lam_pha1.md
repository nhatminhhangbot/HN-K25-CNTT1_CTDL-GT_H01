# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Nhật Minh
- **Lớp:** HN-K25-CNTT1
- **Link repository:** https://github.com/nhatminhhangbot/HN-K25-CNTT1_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows 10
- **Phiên bản Python (gõ `python --version`):** Python 3.14.4

## 4.1. Phân tích độ phức tạp

## 4.1. Phân tích độ phức tạp

| Hàm            | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                             |
| -------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| tim_khach_tiem | $O(n)$                           | Vòng lặp duyệt tối đa qua toàn bộ $n$ phần tử của danh sách khi không tìm thấy hoặc mã nằm ở cuối.          |
| loc_trung      | $O(n^2)$                         | Vòng lặp qua $n$ phần tử kết hợp kiểm tra `not in` trên list `ket_qua` có kích thước tối đa $n$ ở mỗi bước. |
| goi_het        | $O(n^2)$                         | Vòng lặp chạy $n$ lần và mỗi lần gọi `ds_cho.pop(0)` phải dịch chuyển các phần tử còn lại của list.         |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ x ] enqueue
- [ x ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ x ] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ x ] huy_tiem
- [ x ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ x ] hoan_tac đẩy thao tác vào \_lam_lai
- [ x ] lam_lai
- [ x ] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

"VV"

### b) Tên lỗi Python báo

RecursionError: maximum recursion depth exceeded

### b) Nguyên nhân

Khi kiểm tra chuỗi đối xứng có độ dài chẵn (như "VV"), sau khi cắt hai đầu sẽ thành chuỗi rỗng "" có độ dài 0 và không chạm vào điều kiện dừng `len(ma) == 1`. Hàm gọi đệ quy vô hạn trên [1:-1] cho đến khi vượt quá giới hạn độ sâu đệ quy của Python.
