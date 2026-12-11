# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem bài đang đọc) | Không cần nhập thêm | In `Đang đọc: <mã>` (mặc định ban đầu là `A100`) | Không có lỗi đầu vào. |
| 2 (Mở bài) | `text` (`str`: dạng `A` + 3 chữ số, không phân biệt hoa thường) | Đưa `current` vào `back` (**Bẫy 2:** quá 5 bài thì bài cũ nhất tự rơi khỏi `back`), gán `current = code`, xóa sạch `forward` (**Bẫy 1**), in `Đang đọc: <mã>` | **Bẫy 5:** sai dạng (`B12`, `A12`, rỗng) in `Lỗi: Mã bài phải có dạng A và 3 chữ số`; mở đúng bài đang đọc in `Lỗi: Bạn đang đọc bài <mã>`. |
| 3 (Quay lại) | Không cần nhập thêm | Đẩy `current` lên đỉnh `forward`, lấy bài gần nhất từ cuối `back` gán vào `current` (**Bẫy 3**), in `Đang đọc: <mã>` | **Bẫy 5 (`back` rỗng):** in `Lỗi: Không có bài để quay lại`. |
| 4 (Tiến tới) | Không cần nhập thêm | Đẩy `current` vào cuối `back`, lấy bài trên đỉnh `forward` gán vào `current` (**Bẫy 3**), in `Đang đọc: <mã>` | **Bẫy 5 (`forward` rỗng hoặc vừa mở bài mới xóa `forward`):** in `Lỗi: Không có bài để tiến tới`. |
| 5 (Xem lịch sử, 2 cách) | Menu phụ `sub_choice` (`str`: `"1"` Quay lại, `"2"` Tiến tới) | In các mã cách nhau bằng `, ` theo thứ tự bài sẽ tới trước đứng trước; **Bẫy 4:** không làm thay đổi `back` và `forward` | Danh sách lịch sử rỗng: in `(trống)`. **Bẫy 5 (menu phụ sai):** in `Lựa chọn không hợp lệ.` |
| 6 & Menu chính | `choice` (`str`: `"1"`–`"6"`) | Gọi chức năng 1–5; chọn `"6"` in `Cảm ơn bạn đã đọc VnExpress!` và thoát | **Bẫy 5 (menu chính sai):** in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và hỏi lại. |

## 2. Luồng chương trình

```text
Khởi tạo reader = Reader()  # current = "A100", back = deque(maxlen=5), forward = []
Lặp vô hạn:
    In menu chính (1..6)
    Đọc choice = input("Chọn chức năng (1-6): ").strip()
    Nếu choice == "1":
        In "Đang đọc: <reader.current>"
    Ngược lại nếu choice == "2":
        Đọc code_text; thử visit(reader, code_text) -> in "Đang đọc: <mã>" hoặc bắt ValueError in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "3":
        Thử go_back(reader) -> in "Đang đọc: <mã>" hoặc bắt ValueError in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "4":
        Thử go_forward(reader) -> in "Đang đọc: <mã>" hoặc bắt ValueError in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "5":
        In menu phụ (1: Quay lại, 2: Tiến tới); đọc sub_choice
        Nếu "1" -> lấy history(reader, "back"), in ", ".join(...) hoặc "(trống)"
        Nếu "2" -> lấy history(reader, "forward"), in ", ".join(...) hoặc "(trống)"
        Khác -> in "Lựa chọn không hợp lệ."
    Ngược lại nếu choice == "6":
        In "Cảm ơn bạn đã đọc VnExpress!" và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
```

## 3. Trạng thái sau từng thao tác

Trạng thái `current`, `back` (cũ -> mới) và `forward` (đáy -> đỉnh) theo kịch bản màn hình mẫu:

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo | `A100` | `[]` | `[]` |
| `3` (Quay lại -> báo lỗi) | `A100` | `[]` | `[]` |
| `2` (Mở bài `a201`) | `A201` | `["A100"]` | `[]` |
| `2` (Mở bài `A202`) | `A202` | `["A100", "A201"]` | `[]` |
| `2` (Mở bài `A202` -> báo lỗi đang đọc) | `A202` | `["A100", "A201"]` | `[]` |

## 4. deque(maxlen) và Big-O

- **Vì sao xóa phần tử đầu `list` (`pop(0)`) mỗi lần đầy là chậm và dễ sai:**
  - `list.pop(0)` buộc Python phải dịch toàn bộ phần tử còn lại sang trái 1 vị trí, tốn `O(k)` thời gian (với `k` là độ dài `back`).
  - Việc tự quản lý giới hạn bằng tay rất dễ cắt nhầm đầu/cuối hoặc xóa nhầm phần tử vừa đọc ở cuối thay vì phần tử cũ nhất ở đầu.
- **`deque(maxlen=5)` làm gì khi `append` lúc đã đủ:** Khi `back` đã có đủ 5 phần tử và gọi `back.append(x)`, `deque` tự động loại bỏ phần tử cũ nhất ở đầu trái (`popleft`) và thêm `x` vào đầu phải trong **`O(1)`**, bảo đảm `back` luôn giữ đúng 5 bài gần nhất.

| Thao tác | Big-O thời gian | Giải thích |
|---|---|---|
| `visit` | `O(1)` (khấu hao, hoặc `O(f)` theo số bài trong `forward`) | `check_code` và `back.append` đều `O(1)`; `forward.clear()` dọn `f` phần tử đang chờ tiến tới (tổng chi phí xóa trên toàn phiên là `O(1)` khấu hao cho mỗi lần quay lại). |
| `go_back` | `O(1)` | `forward.append` (cuối list) và `back.pop()` (cuối `deque`) đều `O(1)`. |
| `go_forward` | `O(1)` | `back.append` (cuối `deque`) và `forward.pop()` (cuối list) đều `O(1)`. |
| `history` | `O(k)` (`k = len(back) <= 5` hoặc `len(forward)`) | Tạo list mới theo thứ tự đảo ngược bằng `list(reversed(...))` để hiển thị mà không làm thay đổi `back`, `forward`. |
