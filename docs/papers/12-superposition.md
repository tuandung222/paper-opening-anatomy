# Superposition Yields Robust Neural Scaling

[arXiv:2505.10465](https://arxiv.org/abs/2505.10465) · NeurIPS 2025, Best Paper Runner-up · ML

**Đọc bài này để học:** cách dùng hai trường hợp đối xứng để giải thích một ý trừu tượng.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 17 | Quan sát | Điều cả ngành dựa vào. |
| A2 | 20 | Câu đố | *However*: nguồn gốc của nó chưa rõ. Giải nghĩa quy luật ngay trong câu. |
| A3 | 26 | Giả thuyết | Thuật ngữ khó được giải nghĩa ngay sau *meaning that*. |
| A4 | 26 | Công cụ | Một núm vặn để điều khiển mức chồng chập. |
| A5 | 18 | Trường hợp yếu | *When superposition is weak*. |
| A6 | 27 | Trường hợp mạnh | *In contrast, under strong superposition*. Kèm lý do hình học. |
| A7 | 31 | Kiểm tra ngoài đời | LLM thật thuộc trường hợp nào. |
| A8 | 31 | Ý nghĩa | Khi nào quy luật cải thiện được, khi nào nó hỏng. |

**Nhịp:** đi đúng trình tự của phương pháp khoa học: quan sát, câu hỏi, giả thuyết, thí nghiệm, kết quả, kiểm chứng. Ai quen nghiên cứu cũng đoán được câu tiếp theo sẽ nói gì.

## Introduction, từng đoạn

--8<-- "12-superposition.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Quy luật tỷ lệ và tầm quan trọng của nó | Vì sao một quy luật đơn giản lại xuất hiện? |
| 2 | Các lời giải thích đã có và điểm yếu chung | Chúng có hợp với LLM không? |
| 3 | Điều bị bỏ qua: chỗ chứa có hạn. Kết bằng câu hỏi đóng khung | Câu hỏi hiện ra riêng một khối |
| 4 | Mô hình đồ chơi, trường hợp yếu, trường hợp mạnh, LLM thật | Khung kết quả chính |
| 5 | Bố cục | Hết intro |

## Văn phong

**Hai trường hợp soi gương.** Rõ nhất ở A5 và A6: *When superposition is weak*, rồi *In contrast, under strong superposition*, cùng nói loss phụ thuộc vào gì. Intro lặp lại cặp này ở I4.4 và I4.7: yếu là chỉ giữ đặc trưng hay gặp, mạnh là giữ được nhiều hơn hẳn nhưng chồng lên nhau. Người đọc chỉ cần hiểu một trường hợp, trường hợp kia tự rõ.

**Con số làm ý trừu tượng thành cụ thể.** Đoạn 3 nói hơn năm mươi nghìn token phải nằm trong không gian vài nghìn chiều. Không cần công thức, ai cũng thấy là chật.

**Câu hỏi được đóng khung.** Sau đoạn 3 là câu hỏi nghiên cứu tách riêng khỏi văn xuôi, và sau đoạn 4 là khung kết quả chính. Đọc hai khung này là biết hỏi gì và tìm được gì.

**Câu 10 từ cho phát hiện đắt nhất.** Sau chuỗi câu dài về mô hình đồ chơi, I4.9 nói ngắn gọn rằng LLM thật cũng vậy.

## Chỗ còn khó đọc

- I3.4 và I3.5 dài 43 và 45 từ liền nhau, đúng chỗ người đọc cần hiểu khoảng trống.
- Đoạn 4 làm bốn việc: mô hình, trường hợp yếu, trường hợp mạnh, LLM. Nên tách đôi.
- Đoạn 5 giới thiệu bố cục cho một bài có cấu trúc chuẩn, có thể bỏ.

## Thử áp dụng

Giải thích một khái niệm khó bằng hai câu song song:

> *When X is weak, [điều xảy ra] only if [điều kiện]. When X is strong, [điều xảy ra] regardless of [điều kiện].*
