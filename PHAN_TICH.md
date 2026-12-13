# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (chuỗi), cần là 1 đến 5 | In lại menu sau mỗi thao tác | Bẫy 4: gõ `x`, để trống hoặc số ngoài 1-5 → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu |
| 1. Xem màn hình | Không nhập | Mỗi đơn một dòng `JB002 \| Mì Ý sốt bò`, cuối cùng `Đang hiện 5/6 đơn` (k là số đơn đang có) | Màn hình đã đủ: `Đang hiện 6/6 đơn`. Sau khi bếp làm xong một đơn: `Đang hiện <k>/6 đơn` với k giảm đi 1 |
| 2. Thêm đơn | Tên món (chuỗi, bỏ khoảng trắng hai đầu) | `Đã thêm JB006: Cơm gà sốt cay.` | Bẫy 1: màn hình đã đủ 6 đơn → thêm dòng `JB001 rời màn hình.` (đúng đơn cũ nhất, tức đơn đầu hàng đợi). Bẫy 2: sau khi bỏ một đơn màn hình còn chỗ → chỉ in `Đã thêm ...`, không có dòng `rời màn hình`. Bẫy 4: tên trống, toàn khoảng trắng hoặc dài hơn 40 ký tự → `Lỗi: Tên món phải có từ 1 đến 40 ký tự`, không cấp mã, không thêm đơn |
| 3. Bếp làm xong đơn | Mã đơn (chuỗi; gõ thường hoặc có khoảng trắng hai đầu vẫn được) | `Đã xong JB004: Gà giòn 1 miếng.` rồi đơn đó bị bỏ khỏi màn hình | Bẫy 4: mã không có trên màn hình (đã làm xong, đã rời màn hình, hoặc gõ bừa) → `Lỗi: Đơn JB001 không có trên màn hình` (mã in dạng viết hoa) |
| 4. Đo ba cách giữ N đơn gần nhất | Không nhập | Bảng 4 cột cho N = 1000, 2000, 4000 khi thêm 20.000 phần tử: `n \| del items[0] (ms) \| cắt lát (ms) \| deque (ms)` rồi mỗi N một dòng | Không có dữ liệu nhập nên không có bẫy; số ms thay đổi theo máy |
| 5. Thoát | Không nhập | `Bếp đóng ca. Tạm biệt!` rồi kết thúc chương trình | Không có bẫy |

Bẫy 3 của đề (thêm ít hơn N phần tử thì giữ tất cả, đúng thứ tự) thuộc hàm `keep_last_deque`: `keep_last_deque(5, 2)` trả về deque có 2 phần tử `0, 1`.

## 2. Luồng chương trình

Luồng chính (`main`):

```
board = make_board()          # màn hình mẫu 5 đơn
lặp lại:
    in menu chính
    đọc lựa chọn (bỏ khoảng trắng hai đầu)
    nếu 1: in từng đơn, rồi "Đang hiện <k>/6 đơn"
    nếu 2: đọc tên món; thử add_order
           thành công: in "Đã thêm <mã>: <món>."; nếu có đơn bị đẩy ra thì in "<mã cũ> rời màn hình."
           gặp ValueError: in "Lỗi: <thông báo>"
    nếu 3: đọc mã; thử finish
           thành công: in "Đã xong <mã>: <món>."
           gặp ValueError: in "Lỗi: <thông báo>"
    nếu 4: gọi bench_window cho N = 1000, 2000, 4000 rồi in bảng
    nếu 5: in lời chào, dừng
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

`add_order(board, text)`:

```
text = bỏ khoảng trắng hai đầu của text
nếu độ dài text không nằm trong 1..40: báo ValueError (chưa cấp mã)
issued tăng 1; mã = "JB" + issued đủ 3 chữ số
nếu màn hình đã đủ maxlen đơn: đơn bị đẩy = đơn đầu deque, ngược lại None
append đơn mới vào cuối deque (deque tự bỏ đơn đầu khi đầy)
trả (đơn mới, đơn bị đẩy)
```

`finish(board, text)`:

```
mã = text bỏ khoảng trắng, viết hoa
duyệt các đơn trên màn hình: gặp đơn có mã trùng thì remove đơn đó, trả về đơn
duyệt hết mà không thấy: báo ValueError("Đơn <mã> không có trên màn hình")
```

Sau khi bỏ một đơn, `len(orders)` nhỏ hơn `maxlen` nên lần thêm sau không đẩy đơn nào ra (bẫy 2).

## 3. Ba cách giữ N phần tử gần nhất

Gọi N là số phần tử cần giữ và m là số lần thêm (sau khi đã đầy N phần tử).

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | O(N): xóa đầu list phải dồn N-1 phần tử còn lại lên một ô | O(m·N) |
| cắt lát | O(N): `items[-n:]` tạo list mới và sao chép N phần tử | O(m·N) |
| deque(maxlen) | O(1): thêm cuối, tự bỏ đầu, không dồn hay sao chép | O(m) |

Phiên bản Python, máy đo: Python 3.12.3, môi trường Linux của người soạn bài (m = 20.000, mỗi cách đo 3 lần lấy lần nhanh nhất). Số liệu từng máy khác nhau, bạn nên chạy lại chức năng 4 trên máy mình và thay bảng này bằng số của bạn.

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 2.3 | 35.7 | 0.5 |
| 2.000 | 3.2 | 68.1 | 0.5 |
| 4.000 | 4.4 | 133.2 | 0.5 |

Khi N gấp đôi:

- `del items[0]`: tăng khoảng 1,4 lần. Chậm dần theo N, nhưng chậm hơn lý thuyết (gấp 2 lần) vì dồn phần tử trong list là một phép sao chép bộ nhớ liền khối rất nhanh, nên phần chi phí cố định của vòng lặp chiếm tỉ lệ lớn ở N nhỏ.
- cắt lát: tăng khoảng 1,9 đến 2 lần, đúng với O(N) mỗi lần thêm, và luôn chậm nhất vì mỗi lần thêm đều tạo một list mới.
- `deque`: gần như không đổi (khoảng 0,5 ms), đúng với O(1) mỗi lần thêm.

Các lần chạy khác nhau cho số hơi khác nhau, nhưng thứ tự và xu hướng luôn giống nhau: cắt lát chậm nhất và tăng gần gấp đôi, `del items[0]` tăng chậm hơn, `deque` phẳng.

## 4. finish và kết luận

**finish dùng remove trên deque với màn hình 6 đơn.** `finish` duyệt các đơn để tìm mã (O(k)) rồi `deque.remove` cũng tốn O(k), với k là số đơn trên màn hình, tối đa 6. Sáu phần tử thì 6 lần so sánh là hằng số nhỏ, bếp bấm tay mỗi lần một đơn nên chi phí này không đáng kể, và code đơn giản, dễ đọc. Dùng cấu trúc phức tạp hơn cho 6 phần tử là không cần thiết.

**Nếu N là 100.000.** Khi đó `remove` ở giữa deque (và việc duyệt tìm mã) đều là O(N) cho mỗi lần làm xong đơn, tức là gặp đúng vấn đề của `del items[0]`: nhiều lần làm xong sẽ cộng dồn thành O(m·N). Phần thêm vào cuối vẫn O(1) với `maxlen`, nhưng phần bỏ đơn ở giữa thì chậm. Lúc đó nên dùng dict (mã → đơn) kết hợp cấu trúc giữ thứ tự có xóa O(1) (như `OrderedDict` hoặc danh sách liên kết đôi cộng dict), và tự bỏ đơn cũ nhất khi vượt N.

**Kết luận cho Jollibee.** Màn hình bếp chỉ 6 đơn: dùng `deque(maxlen=6)`, vì thêm O(1), đơn cũ tự rời màn hình, không cần viết code xóa, và `remove` khi bếp làm xong đơn vẫn chấp nhận được. Với báo cáo "N sự kiện gần nhất" khi N lên hàng nghìn: dùng `deque(maxlen=N)` thay cho `del items[0]` hoặc cắt lát. Số đo cho thấy cắt lát chậm nhất và tăng theo N, `del items[0]` cũng tăng theo N, còn `deque` giữ nguyên mức thấp nhất khi N tăng. Chỉ khi cần xóa ở giữa với N rất lớn thì mới cần cấu trúc khác.
