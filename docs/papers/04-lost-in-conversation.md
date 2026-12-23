# LLMs Get Lost In Multi-Turn Conversation

[arXiv:2505.06120](https://arxiv.org/abs/2505.06120) · ICLR 2026, Outstanding Paper · LLM

**Đọc bài này để học:** cách mở đầu từ trải nghiệm ai cũng từng có, và cách chốt bằng ngôn ngữ đời thường.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 7 | Sự thật hiển nhiên | Câu ngắn nhất. Không ai phản đối được. |
| A2 | 37 | Hệ quả | *As such* nối thẳng từ A1. Người dùng đâu phải lúc nào cũng biết rõ mình cần gì. |
| A3 | 26 | Khoảng trống | *Although*: thực tế một đằng, cách đánh giá một nẻo. |
| A4 | 17 | Việc đã làm | Ngắn, thẳng. |
| A5 | 32 | Kết quả chính | Con số nằm gần cuối câu. |
| A6 | 23 | Mổ xẻ kết quả | Một thành hai: mất ít năng lực, mất nhiều độ ổn định. |
| A7 | 22 | Nguyên nhân | Tả hành vi như tả người: vội đoán, vội chốt, rồi bám vào đó. |
| A8 | 22 | Nói lại cho dễ hiểu | *In simpler terms*. Đây là câu mọi người sẽ trích lại. |

**Nhịp:** mở bằng 7 từ, chốt bằng một câu đời thường được in nghiêng. Phần kỹ thuật nằm gọn ở giữa.

## Introduction, từng đoạn

--8<-- "04-lost-in-conversation.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | LLM dùng để trò chuyện, người dùng hay nói thiếu, nhưng benchmark lại giả định nói đủ | Câu cuối là khoảng trống |
| 2 | Benchmark nhiều lượt đã có, nhưng các lượt tách rời nhau | Chặn câu hỏi "đã có người làm rồi mà?" |
| 3 | Cách làm: chia yêu cầu thành mảnh, mỗi lượt lộ một mảnh | Đã có công cụ |
| 4 | Kết quả: từ 90% xuống 65%, ở mọi mô hình | Giảm vì đâu? |
| 5 | Tách thành năng lực và độ ổn định, đặt tên hiện tượng | Vì sao xảy ra? |
| 6 | Bốn nguyên nhân trong một câu | Có quan trọng không? |
| 7 | Ý nghĩa với người dùng thật | Chuyển sang bố cục |
| 8 | Giới thiệu các mục | Hết intro |

## Văn phong

**Chuyển thật nhanh từ mô hình sang người dùng.** I1.1 nói về LLM, nhưng I1.2 và I1.3 đã đi theo người đang trò chuyện: có lúc họ biết rõ mình cần gì, có lúc không. Người đọc thấy chính mình trước khi thấy thuật ngữ.

**Mỗi đoạn trả lời câu hỏi của đoạn trước.** Có vấn đề không? Đo thế nào? Kết quả ra sao? Vì đâu? Rồi sao nữa? Đọc riêng câu đầu các đoạn vẫn ra câu chuyện.

**Tên gọi là một hình ảnh.** *Lost in conversation* gợi cảnh đi lạc, và câu giải thích dùng tiếp hình ảnh đó: rẽ nhầm, lạc, không quay lại được.

**Giải thích thuật ngữ ngay khi dùng.** I3.2 vừa đưa ra *sharded instructions* vừa định nghĩa nó, không bắt người đọc chờ đến mục 3.

## Chỗ còn khó đọc

- Câu I2.1 dài 56 từ, dài nhất intro, lại nằm ở chỗ cần rõ nhất: phân biệt với công trình trước.
- Đoạn 8 giới thiệu bố cục dài khoảng 140 từ, hơn 20% intro. Có thể rút còn hai câu.
- Mức giảm được ghi là 39% ở abstract, 25 điểm ở intro và 35% ở hình 1 (bản arXiv). Người đọc kỹ sẽ khựng lại.

## Thử áp dụng

Viết câu cuối abstract như đang nói với một người bạn ngoài ngành:

> *Put simply, once [hệ thống] makes [lỗi nhỏ], it never recovers.*
