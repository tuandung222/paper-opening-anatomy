# VGGT: Visual Geometry Grounded Transformer

[arXiv:2503.11651](https://arxiv.org/abs/2503.11651) · CVPR 2025, Best Paper · CV

**Đọc bài này để học:** cách viết cho một ý tưởng đơn giản: để sự đơn giản tự nói, không phải bào chữa.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 37 | Đóng góp | Dài nhưng theo khuôn dễ đọc: là gì, làm ra gì, từ cái gì. Kết ở *một, vài, hoặc hàng trăm* ảnh, tăng dần. |
| A2 | 22 | Vì sao đáng kể | Đối lập với các mô hình chỉ làm một việc. |
| A3 | 24 | Ưu điểm phụ | *It is also*: đơn giản, nhanh, mà vẫn hơn. |
| A4 | 24 | Kết quả | Liệt kê bốn bài toán. |
| A5 | 25 | Dùng tiếp được | Giá trị vượt ra ngoài bài này. |

**Nhịp:** chỉ 5 câu, 132 từ, ngắn nhất trong 13 bài. Không câu nào chỉ dành để nêu bối cảnh. Cách này hợp khi người đọc đã biết rõ bài toán.

## Introduction, từng đoạn

--8<-- "08-vggt.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Bài toán trong một câu, rồi lịch sử: hình học trước, học máy lấn dần | Câu cuối: hình học vẫn còn đó và tốn kém |
| 2 | Câu hỏi: bỏ hẳn hình học được chưa? Những bước đầu và giới hạn của chúng | Đi tiếp bước nữa |
| 3 | VGGT làm được gì, nhanh ra sao, khác gì | Chắc phải thiết kế đặc biệt? |
| 4 | Không: transformer gần như tiêu chuẩn, cộng nhiều dữ liệu | Có ai làm giống vậy chưa? |
| 5 | So với mô hình 3D lớn khác: họ làm một việc, đây làm tất cả | Tổng kết |
| 6 | Ba đóng góp, viết liền trong một đoạn | Công bố mã nguồn |
| 7 | Mã nguồn, kỳ vọng | Khép bài |

## Văn phong

**Lịch sử có hướng đi.** Đoạn 1 dùng các mốc nối nhau: *Traditionally*, *often*, *increasingly tight*, *Even so*. Đó không phải danh sách trích dẫn, mà là một xu thế đang chạy về phía bài này. Vì vậy câu hỏi ở đoạn 2 nghe như bước kế tiếp tự nhiên.

**Câu ngắn đặt ở chỗ đáng khoe.** Sau hai câu 31 và 19 từ là hai câu liên tiếp 10 từ (I3.4 và I3.5): chạy một lượt, vài giây; và thường hơn cả cách tối ưu. Điểm mạnh nhất được nói bằng câu ngắn nhất.

**So sánh đúng một chiều mỗi lần.** Với nhóm cũ: họ cần tối ưu phía sau. Với mô hình 3D lớn: họ chỉ làm một việc. Không có câu nào liệt kê năm khác biệt cùng lúc.

**Biến cái thường thành luận điểm.** Đoạn 4 nói *không cần* thiết kế mạng đặc biệt. Điều dễ bị chê là thiếu mới được trình bày như một phát hiện, rồi đặt cạnh GPT, CLIP, DINO.

## Chỗ còn khó đọc

- Danh sách đầu ra (camera, depth, point map, track) và cụm *một, vài, hàng trăm* ảnh xuất hiện lặp lại nhiều lần trong abstract và intro.
- Đoạn 6 gộp ba đóng góp vào ba câu liền nhau (50, 26 và 35 từ). Xuống dòng từng ý sẽ dễ quét hơn.

## Thử áp dụng

Viết đoạn lịch sử bằng bốn mốc, mỗi mốc một câu:

> *Traditionally, [cách A]. [Cách B] has helped with [phần việc]. The two have grown closer: [ví dụ]. Even so, [cách A] still [chi phí]. We ask whether it is needed at all.*
