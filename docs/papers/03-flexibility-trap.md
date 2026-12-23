# The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models

[arXiv:2601.15165](https://arxiv.org/abs/2601.15165) · ICML 2026, Outstanding Paper · LLM

**Đọc bài này để học:** cách kể một nghịch lý sao cho người đọc tự đoán ra giải pháp trước khi bạn nói.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 19 | Bối cảnh | Tả bằng hình ảnh phá bỏ ràng buộc, nghe như một ưu điểm. |
| A2 | 19 | Trực giác | *Intuitively* và *theoretically* cài sẵn sự nghi ngờ: trên lý thuyết thì vậy, còn thực tế? |
| A3 | 27 | Lật | *However* và *in fact*. Phạm vi được giới hạn ngay trong câu. |
| A4 | 29 | Cơ chế | Nói luôn vì sao, không để người đọc thắc mắc. |
| A5 | 28 | Hệ quả | *This observation* tóm A4 thành một danh từ để đi tiếp. |
| A6 | 22 | Giải pháp | Động từ *forgoing*: bớt đi, không thêm vào. |
| A7 | 22 | Kết quả | Tên phương pháp, một con số, và điều không bị mất. |

**Nhịp:** đều đặn, 19-29 từ, không câu nào vượt trội. Abstract này trôi nhờ logic: mỗi câu là câu trả lời cho câu hỏi mà câu trước gợi ra.

## Introduction, từng đoạn

--8<-- "03-flexibility-trap.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Diffusion LLM hấp dẫn vì linh hoạt: hai ưu điểm | Ưu điểm thứ hai sẽ bị đem ra xét |
| 2 | Ưu điểm 1 đã rõ, ưu điểm 2 chưa ai kiểm tra kỹ | Cả cộng đồng đang dựa vào nó |
| 3 | Quan sát ngược trực giác, cách đo, kết quả | Vì sao lại thế? |
| 4 | Đúng một câu 12 từ: chuyện này liên quan đến cách xử lý sự bất định | Câu cầu nối |
| 5 | Cơ chế: token rẽ nhánh, đối mặt hay né tránh, đặt tên hiện tượng | Nếu vậy thì cách làm hiện nay có đáng không? |
| 6 | Cái giá của việc giữ sự linh hoạt | Có thể không cần sự phức tạp đó |
| 7 | JustGRPO: quay về đơn giản | Đơn giản vậy có hiệu quả không? |
| 8 | Có, kèm số liệu | Khép bài |

## Văn phong

**Đoạn một câu làm bản lề.** Đoạn 4 chỉ có 12 từ, đứng giữa phần *hiện tượng* và phần *cơ chế*. Khoảng trắng quanh nó báo cho mắt biết câu chuyện sắp đổi hướng.

**Hai hành vi, một cấu trúc câu.** Trong đoạn 5, giải mã tuần tự *buộc* mô hình đối mặt, còn thứ tự tự do *cho phép* nó né. Hai câu song song, mỗi câu trỏ tới một nửa của hình 2.

**Từ vựng kể chuyện nhất quán.** *Trap*, *tax*, *bypass*, *forks*: linh hoạt là cái bẫy, giữ nó thì phải nộp thuế, gặp ngã rẽ thì né. Các ẩn dụ cùng kể một câu chuyện.

**Danh từ tóm ý để chuyển câu.** *This flexibility*, *this observation*, *this commitment*, *this complexity*. Mỗi cụm gói cả câu trước vào hai từ rồi đẩy sang câu sau.

## Chỗ còn khó đọc

- Cụm *general reasoning tasks* phải nhắc lại nhiều lần để giữ đúng phạm vi. Trung thực, nhưng hơi nặng.
- Câu cuối đoạn 7 nhét hai ngoặc đơn vào hai vế song song, khiến ý chính bị tách rời.

## Thử áp dụng

Tìm chỗ bài bạn chuyển từ *cái gì* sang *vì sao*, và đặt ở đó một đoạn chỉ một câu:

> *This gap comes down to how the two methods treat [yếu tố then chốt].*
