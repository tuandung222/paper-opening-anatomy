# How much do language models memorize?

[arXiv:2505.24832](https://arxiv.org/abs/2505.24832) · ICML 2026, Honorable Mention · LLM

**Đọc bài này để học:** cách định nghĩa lại một khái niệm quen thuộc mà người đọc không bị lạc.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 26 | Đóng góp | Vào thẳng: có phương pháp mới, dùng để đo cái gì. |
| A2 | 13 | Khoảng trống | Câu ngắn nhất. Nêu đúng một điều người trước chưa làm được. |
| A3 | 30 | Ý chính | Hai khái niệm, hai định nghĩa cùng khuôn câu, chỉ khác phần cuối. |
| A4 | 33 | Con số | Dấu hai chấm dẫn tới con số bit trên mỗi tham số. |
| A5 | 32 | Hiện tượng | Kể theo trình tự: học thuộc, đầy, rồi bắt đầu khái quát. |
| A6 | 29 | Quy mô và hệ quả | Khoảng kích thước mô hình đủ để tin, rồi nói dùng được vào việc gì. |

**Nhịp:** tiêu đề là câu hỏi, A4 trả lời bằng một con số. Người đọc có đáp án chỉ sau bốn câu.

## Introduction, từng đoạn

--8<-- "05-memorize.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Đặt hai con số cạnh nhau: mô hình 32GB, dữ liệu 7TB | Vậy nó nhớ được bao nhiêu? |
| 2 | Hai cách nghiên cứu hiện có | Đoạn sau xét kỹ cách thứ nhất |
| 3 | Vì sao sinh ra được chưa chắc là đã thuộc, kết bằng ví dụ phép cộng | Cần định nghĩa khác |
| 4 | Định nghĩa mới bằng độ nén, tách hai thành phần | Đo thử xem |
| 5 | Thử trên chuỗi ngẫu nhiên, ra con số | Còn văn bản thật? |
| 6 | Văn bản thật: đầy rồi mới khái quát | Dùng được gì? |
| 7 | Quy luật dự đoán | Khép bài |

## Văn phong

**Con số thay cho lời than.** Đoạn 1 không nói vấn đề này quan trọng. Nó đưa ra hai dung lượng chênh nhau hàng trăm lần và để người đọc tự thắc mắc.

**Ví dụ nhỏ nhất có thể.** Để chứng minh sinh ra được chưa chắc là đã thuộc, tác giả chỉ cần phép cộng: mô hình trả lời đúng mà chưa từng thấy phép tính đó. Một câu, không cần thuật ngữ.

**Một cụm mở, dùng hai lần.** I3.4 và I4.1 đều bắt đầu bằng ý "để giải quyết vấn đề này": lần đầu là người khác vá, lần sau là tác giả đề xuất. Sự lặp lại làm nổi bật khác biệt.

**Từ dễ đến khó.** *First eliminate*, *then repeat*, *finally*. Ba đoạn 5-7 dùng ba mốc rõ ràng, người đọc luôn biết mình ở đâu.

## Chỗ còn khó đọc

- Abstract gọi hiện tượng là *grokking*, còn intro nói về *double descent*. Đây là hai thuật ngữ khác nhau, cần chọn một hoặc giải thích mối liên hệ.
- Đoạn 2 giới thiệu hai hướng, nhưng đoạn 3 chỉ phê bình hướng *extraction*. Hướng *membership inference* bị bỏ lửng đến tận đoạn 7.
- Cuối đoạn 4 là phần so sánh với một công trình trước ở mức chi tiết, hợp với Related Work hơn.

## Thử áp dụng

Định nghĩa hai khái niệm đối nhau bằng cùng một khuôn câu:

> *We split X into two parts: A, the [danh từ] that comes from [nguồn 1], and B, the [danh từ] that comes from [nguồn 2].*
