# Are Evaluation Outcomes Artifacts of Design Choices?

[arXiv:2612.15599](https://arxiv.org/abs/2612.15599) · NeurIPS 2026, Runner-up (Evaluations & Datasets) · LLM

**Đọc bài này để học:** cách thu hẹp từ vấn đề rất rộng xuống một ví dụ cụ thể, và biện minh cho ví dụ đó.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 22 | Bối cảnh rộng | Sự đa dạng, nghe như lời khen. |
| A2 | 25 | Mặt trái | *This same flexibility*: vẫn điều đó, giờ thành vấn đề. |
| A3 | 20 | Thu hẹp | 40 paper, một chủ đề cụ thể. |
| A4 | 19 | Nghịch lý | *Although*: cùng câu hỏi, cùng cách làm, khác kết luận. |
| A5-A6 | 35, 30 | Cách làm | Hai bước, mỗi bước một con số. |
| A7 | 25 | Kết quả | Tính từ *fragile* trước, con số sau dấu hai chấm. |
| A8 | 7 | Bản lề | Bảy từ, đổi hướng cả abstract. |
| A9 | 36 | Tia hy vọng | Kết quả có thể dự đoán được. |
| A10-A11 | 21, 16 | Bài học và đề xuất | Từ một ví dụ quay lại cả lĩnh vực. |

**Nhịp:** A8 chỉ có 7 từ, kẹp giữa câu 25 và 36 từ. Đây là ví dụ tốt nhất trong bộ này về câu ngắn làm bản lề.

## Introduction, từng đoạn

--8<-- "06-evaluation-artifacts.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Đánh giá AI tạo sinh khó hơn vì có quá nhiều lựa chọn thiết kế | Câu cuối nêu hậu quả: kết luận trái ngược |
| 2 | Chọn lọc hồ sơ làm ví dụ, bốn lý do | Vậy hỏi gì về nó? |
| 3 | Ba câu hỏi, mỗi câu kèm trả lời | Làm bằng cách nào? |
| 4 | Khung phương pháp mượn từ khoa học xã hội | Khung có một khó khăn |
| 5 | Cách vượt qua: lấy lựa chọn từ chính các paper cũ | Vậy ta có gì? |
| 6 | Lưới thí nghiệm phản thực | Tổng kết |
| 7-11 | Câu dẫn và bốn đóng góp | Khép bài |

## Văn phong

**Phễu có điểm dừng.** Đoạn 1 đi từ tầm quan trọng của việc đánh giá AI tạo sinh, qua so sánh với AI dự đoán để thấy vì sao khó hơn, tới tự do của người nghiên cứu và những kết luận trái ngược. Đoạn 2 dừng ở đúng một đề tài. Đoạn so sánh là một bước rẽ ngang có ích: nó giải thích cái khó đến từ đâu.

**Đánh số lý do.** *First*, *Second*, *Third*, *Finally* cho bốn lý do chọn ví dụ. Người phản biện khó hỏi "sao lại là đề tài này?".

**Hỏi rồi đáp ngay.** Đoạn 3 không dồn ba câu hỏi vào một chỗ. Mỗi câu hỏi có câu trả lời ngắn đi kèm, rồi câu trả lời đó sinh ra câu hỏi kế tiếp.

**Hình ảnh mượn đúng chỗ.** Vườn có nhiều lối rẽ (*garden of forking paths*) là hình ảnh quen trong thống kê, giúp hiểu ngay ý lựa chọn nhỏ dẫn tới kết quả khác.

## Chỗ còn khó đọc

- Bốn đóng góp (đoạn 8-11) gần như lặp lại abstract.
- Đoạn 4 kể một ví dụ của lĩnh vực khác (làm việc nhóm). Có ích cho người mới, nhưng làm đứt mạch.
- Chỉ số R² là 0,779 ở abstract nhưng 0,767 ở intro (I11.2). Lỗi nhỏ, nhưng người đọc kỹ sẽ thấy.
- Số liệu trên arXiv (762 thí nghiệm, 81%) khác với phần giới thiệu của NeurIPS (1.134 và 26%). Xem bản chính thức trước khi trích.

## Thử áp dụng

Khi chọn một case study, viết ngay sau đó:

> *[Đề tài] is a useful test case for three reasons. First, ... Second, ... Third, ...*
