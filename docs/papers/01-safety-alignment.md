# Safety Alignment Should Be Made More Than Just a Few Tokens Deep

[arXiv:2406.05946](https://arxiv.org/abs/2406.05946) · ICLR 2025, Outstanding Paper · LLM

**Đọc bài này để học:** cách đặt tên cho một vấn đề, rồi để cái tên đó dẫn người đọc đi hết bài.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 11 | Vấn đề | Câu đơn, không mệnh đề phụ. Người ngoài ngành cũng hiểu. |
| A2 | 11 | Bằng chứng cho A1 | Cùng độ dài với A1, tạo nhịp hai cú gõ. |
| A3 | 36 | Luận điểm | Câu dài đầu tiên. Dấu hai chấm chia nó thành hai phần: báo trước có một nguyên nhân chung, rồi nói ra nguyên nhân. |
| A4 | 9 | Đặt tên | Câu rất ngắn ngay sau câu dài nhất. Tên khái niệm rơi vào cuối câu, chỗ dễ nhớ nhất. |
| A5-A6 | 27, 29 | Chứng minh và mở rộng | A5 nói vì sao tin được, A6 nói giải thích được những gì. |
| A7-A9 | 21, 24, 23 | Từ hiểu sang sửa | A7 mở hướng, A8 cho ví dụ, A9 thêm phương pháp. |
| A10 | 17 | Lời kêu gọi | Lặp lại gần nguyên tiêu đề. Abstract khép thành vòng tròn. |

**Nhịp:** ngắn, ngắn, dài, ngắn. Bốn câu đầu đã đủ để kể lại bài cho người khác.

## Introduction, từng đoạn

--8<-- "01-safety-alignment.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Alignment quan trọng nhưng dễ vỡ | Câu cuối nói cần hiểu *vì sao* nó dễ vỡ, nên đoạn 2 buộc phải trả lời |
| 2 | Trả lời: chỉ sâu vài token. Ví dụ, đặt tên, nêu khái niệm đối lập | Câu cuối báo trước có ba đóng góp |
| 3 | Đóng góp 1: chứng minh vấn đề có thật | Đoạn sau mở bằng *Second* |
| 4 | Đóng góp 2: làm alignment sâu hơn | Đoạn sau mở bằng *Third* |
| 5 | Đóng góp 3: bảo vệ các token đầu | Đoạn sau mở bằng *Overall* |
| 6 | Gói lại quanh cặp nông/sâu | Khép bài |

## Văn phong

**Ví dụ đến sớm.** Đoạn 2 mở bằng câu 47 từ, nặng nhất cả intro, rồi một câu nêu hệ quả. Đến câu thứ ba đã có tình huống cụ thể: người dùng hỏi điều nguy hại và ép mô hình bắt đầu bằng lời đồng ý. Người đọc hiểu cơ chế qua ví dụ, rồi mới gặp cái tên.

**Cặp đối lập làm khung.** Có *shallow* thì có ngay *deep* ở câu kế tiếp. Từ đó mỗi thí nghiệm chỉ cần nói nó thuộc phía nào.

**Ẩn dụ không gian nhất quán.** Nông, sâu, làm sâu thêm: nhiều cụm từ về sau dùng tiếp hình ảnh này (*deeper*, *deepening*, *a few tokens deep*), nên người đọc ít phải học từ mới.

**Liều lượng khẳng định.** Tác giả nói rất chắc về hiện tượng, nhưng dè dặt về phạm vi (*largely*, *many of*, *often*). Chắc chắn ở chỗ có số liệu, dè dặt ở chỗ suy rộng.

## Chỗ còn khó đọc

- Câu I2.1 (47 từ) vừa có dấu hai chấm vừa có *i.e.*, tức là giải thích hai lần trong một câu.
- Đoạn 3 có bảy câu và bốn ý. Tách phần giải thích các kiểu tấn công thành đoạn riêng sẽ dễ thở hơn.

## Thử áp dụng

Viết bốn câu đầu abstract của bạn theo nhịp ngắn, ngắn, dài, ngắn:

> *[Hệ thống X] is brittle. [Hai tác động nhỏ] are enough to break it. We argue that these failures share one cause: [nguyên nhân]. We call this [tên hai từ].*
