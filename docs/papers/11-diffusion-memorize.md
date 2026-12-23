# Why Diffusion Models Don't Memorize

[arXiv:2505.17638](https://arxiv.org/abs/2505.17638) · NeurIPS 2025, Best Paper · ML

**Đọc bài này để học:** cách dùng phép loại trừ để dẫn người đọc tới lời giải thích của mình.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 13 | Bối cảnh | Ngắn, quen thuộc. |
| A2 | 17 | Câu đố | Vì sao mô hình không học thuộc? |
| A3 | 18 | Góc nhìn | Tìm lời giải trong *quá trình* huấn luyện. |
| A4 | 32 | Phát hiện | Dấu hai chấm, rồi hai mốc thời gian, mỗi mốc một ký hiệu và một nghĩa. |
| A5 | 17 | Điểm mấu chốt | *Crucially*: một mốc tăng theo dữ liệu, một mốc đứng yên. |
| A6 | 23 | Hệ quả | *This creates*: khoảng an toàn rộng dần. Người đọc thấy được hình ảnh. |
| A7 | 18 | Ngoại lệ | Nói rõ khi nào học thuộc biến mất hẳn, dù huấn luyện bao lâu. |
| A8 | 23 | Gọi tên cơ chế | Tên đến *sau* khi đã hiểu. |
| A9 | 32 | Căn cứ | Thí nghiệm và lý thuyết. |

**Nhịp:** A4, A5, A6 là một chuỗi hoàn hảo: có hai mốc, chúng thay đổi khác nhau, nên giữa chúng có khoảng trống. Ký hiệu toán đi kèm nghĩa bằng lời nên vẫn đọc được.

## Introduction, từng đoạn

--8<-- "11-diffusion-memorize.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Diffusion là gì, hoạt động ra sao | Hiểu được sự khái quát là vấn đề trung tâm |
| 2 | Câu đố, các lời giải thích có sẵn, vì sao chưa đủ | Cơ chế nằm ở chỗ khác |
| 3 | Bức tranh lý thuyết đầy đủ, bám hình 1 | Dựa trên những gì? |
| 4 | Các đóng góp và cách chúng ghép lại | Người khác đã làm gì? |
| 5-8 | Công trình liên quan | Cần ký hiệu |
| 9-14 | Thiết lập toán học, quay lại câu hỏi ở câu cuối | Hết intro |

## Văn phong

**Loại trừ trước, đề xuất sau.** Đoạn 2 kể các cơ chế đã biết (kiến trúc, tốc độ học hữu hạn), rồi chỉ ra hiện tượng vẫn giống nhau dù mọi cơ chế đó đều có mặt. Câu I2.7 chỉ 15 từ: vậy nguyên nhân chính ở chỗ khác. Khi tác giả nói ra kết luận, người đọc đã được chuẩn bị.

**Câu 15 từ trước câu 45 từ.** I2.7 chốt suy luận, I2.8 trình bày luận điểm. Câu ngắn dọn chỗ cho câu dài.

**Hiểu trước, đặt tên sau.** Abstract chỉ gọi tên cơ chế ở A8, sau khi đã mô tả nó ở A4-A7. Bài [Safety Alignment](01-safety-alignment.md) cũng giải thích rồi mới đặt tên, nhưng đặt rất sớm, ở A4, để dùng cái tên cho phần còn lại. Tên ngắn thì đặt sớm, tên nhiều thuật ngữ thì để muộn.

**Hình 1 làm bản đồ.** Đoạn 3 đi theo hình: ba chế độ, hai mốc, một khoảng trống. Người đọc có thể nhìn hình thay vì giữ mọi ký hiệu trong đầu.

## Chỗ còn khó đọc

- Phép loại trừ ở đoạn 2 chưa thật chặt. I2.6 nói hiện tượng xuất hiện cả khi các cơ chế cũ *có mặt*. Muốn loại trừ, phải cho thấy nó còn đó khi chúng *vắng mặt*. Hãy học nhịp văn, nhưng viết lập luận chặt hơn, như khung bên dưới.
- Đoạn 3 có 11 câu, trung bình 37 từ mỗi câu. Đây là đoạn nặng nhất trong cả 13 bài. Nên tách theo ba chế độ.
- Intro gộp cả công trình liên quan lẫn thiết lập toán, nên dài 1.649 từ. Phần đáng học là đoạn 1-4.
- Trong intro, chữ *regime* được dùng cho nhiều thứ khác nhau.

## Thử áp dụng

Viết phép loại trừ bằng ba câu:

> *[Lời giải thích 1] and [lời giải thích 2] both play a role. Yet [hiện tượng] persists even when both are removed. The main cause must lie elsewhere.*
