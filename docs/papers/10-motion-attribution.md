# Motion Attribution for Video Generation

[arXiv:2601.08828](https://arxiv.org/abs/2601.08828) · ICML 2026, Honorable Mention · CV

**Đọc bài này để học:** khuôn intro rõ ràng nhất trong bộ này, dễ dùng lại cho bài đề xuất phương pháp.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 18 | Khoảng trống | *Despite*: tiến bộ và lỗ hổng trong cùng một câu. |
| A2 | 24 | Phương pháp | Tên, giải nghĩa tên, loại phương pháp, quy mô. |
| A3 | 13 | Dùng để làm gì | Câu ngắn nhất, ngay sau câu nhiều thuật ngữ. |
| A4 | 18 | Cách hoạt động | Tách chuyển động khỏi hình thức. |
| A5 | 21 | Tác dụng | Từ xếp hạng dữ liệu tới chọn dữ liệu. |
| A6 | 28 | Con số | Tỷ lệ người chấm thích hơn, kèm mốc so sánh. |
| A7 | 27 | Tính mới | *To our knowledge*: khẳng định là đầu tiên, có chừa đường lui. |

**Nhịp:** câu nhiều thuật ngữ (A2) đi trước câu đơn giản (A3). Người đọc được nghỉ trước khi vào cơ chế.

## Introduction, từng đoạn

--8<-- "10-motion-attribution.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Chuyển động là linh hồn của video. Câu hỏi nghiên cứu tách riêng một dòng | Vì sao phải quan tâm? |
| 2 | **Why it matters.** Dữ liệu định hình mô hình, chuyển động cũng vậy | Cách cũ không đủ sao? |
| 3 | **Why existing methods are limited.** Ba khó khăn, đánh số | Vậy làm thế nào? |
| 4 | **Our method.** Cơ chế, tác dụng | Đóng góp cụ thể |
| 5-8 | Bốn đóng góp, ý nào cũng trỏ tới đúng mục, ý cuối có số liệu | Khép bài |

## Văn phong

**Câu mở như một định nghĩa.** Bảy từ, khẳng định chuyển động là thứ làm nên video. Câu hai lập tức chứng minh bằng cách so với ảnh tĩnh.

**Nhãn in đậm đầu đoạn.** Người đọc lướt chỉ cần nhìn ba nhãn là biết đoạn nào trả lời câu hỏi của mình. Nhãn cũng buộc người viết giữ mỗi đoạn một việc.

**Suy luận từng nấc.** Đoạn 2: dữ liệu ảnh hưởng tới chất lượng, tới ngữ nghĩa; chuyển động không phải ngoại lệ (4 từ); vậy truy ngược chuyển động về dữ liệu là có ích. Câu bốn từ ở giữa chính là bản lề.

**Khó khăn khớp với lời giải.** Ba khó khăn ở đoạn 3 báo trước những gì phương pháp phải xử lý. Người đọc bước vào mục 3 với danh sách kiểm tra trong đầu.

**Đóng góp song song.** Bốn ý cùng bắt đầu bằng danh động từ (*Proposing*, *Addressing*, *Introducing*, *Showing*). Cấu trúc đều giúp mắt quét nhanh. Đổi lại, ba ý đầu kể *việc đã làm* chứ chưa nói *kết luận*. So với [bài 2](02-rlvr.md), nơi mỗi ý là một kết luận.

## Chỗ còn khó đọc

- Câu A4 dồn nhiều danh từ liền nhau (*motion-specific influence computation*). Đổi thành động từ sẽ nhẹ hơn.
- Đầu đoạn 2 có mật độ trích dẫn dày, câu bị cắt vụn bởi ngoặc.
- Biểu đồ nhịp câu có nhiều cột rất thấp một phần vì các nhãn đầu đoạn được tính là câu.

## Thử áp dụng

Dùng nguyên bộ khung này cho bản nháp đầu tiên, sau đó mới bỏ nhãn nếu muốn:

> *[Một câu định nghĩa điều cốt lõi]. Yet a basic question remains: **[câu hỏi]?***
>
> ***Why it matters.*** *...*
>
> ***Why existing methods fall short.*** *Three challenges stand out: (i) ..., (ii) ..., (iii) ...*
>
> ***Our approach.*** *...*
