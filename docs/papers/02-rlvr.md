# Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?

[arXiv:2504.13837](https://arxiv.org/abs/2504.13837) · NeurIPS 2025, Best Paper Runner-up · LLM

**Đọc bài này để học:** cách phản biện một niềm tin phổ biến mà không làm người đọc phòng thủ.

## Abstract, từng câu

| Câu | Từ | Nhiệm vụ | Vì sao đọc trôi |
|---|--:|---|---|
| A1 | 27 | Thừa nhận thành công | Bắt đầu bằng điều ai cũng đồng ý. |
| A2 | 33 | Nêu niềm tin | Dùng dạng *is believed to*: thuật lại niềm tin mà chưa đứng về phía nào. |
| A3 | 44 | Cách kiểm tra | Câu dài nhất, liệt kê phạm vi để tạo độ tin cậy trước khi lật. |
| A4 | 15 | Cú lật | Ngắn nhất trong abstract, mở bằng *Surprisingly*. |
| A5 | 26 | Bằng chứng chính | Hai vế soi gương: k nhỏ thì bên này thắng, k lớn thì bên kia thắng. |
| A6-A7 | 19, 32 | Hai bằng chứng phụ | Mỗi câu một phép phân tích. |
| A8 | 21 | Điểm đối chiếu | Chưng cất thì mở rộng được. Nhờ vậy kết luận không phải là "chẳng gì có tác dụng". |
| A9-A10 | 24, 20 | Ý nghĩa và hướng đi | Phê bình *cách làm hiện nay*, không phê bình cả hướng nghiên cứu. |

**Nhịp:** câu dài nhất (44 từ) đứng ngay trước câu ngắn nhất (15 từ). Độ chênh này khiến phát hiện chính bật lên.

## Introduction, từng đoạn

--8<-- "02-rlvr.html"

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| 1 | Kể công bằng về RLVR và lý do người ta tin nó | Kết ở đỉnh kỳ vọng |
| 2 | *However*, rồi câu hỏi nghiên cứu hai vế | Câu hỏi treo lại, chưa trả lời |
| 3 | Vì sao thước đo cũ không trả lời được, vì sao cần pass@k | Đã có công cụ, giờ dùng nó |
| 4 | Quy mô thí nghiệm, báo trước có phát hiện bất ngờ | Dấu hai chấm mở danh sách |
| 5-8 | Bốn phát hiện, mỗi cái một đoạn | Câu đầu mỗi đoạn là một kết luận trọn vẹn |
| 9 | Kết luận và điều cần làm tiếp | Khép bài |

## Văn phong

**Dựng lên cho vững rồi mới lật.** Đoạn 1 dành năm câu kể RLVR là gì và vì sao thành công, rồi ba câu (I1.6-I1.8) trình bày niềm tin ở dạng mạnh nhất, bắt đầu từ Atari và Go. Người đang tin sẽ gật đầu, nên khi gặp *However* họ tò mò chứ không khó chịu.

**Câu hỏi có hai lựa chọn rõ ràng.** Câu I2.2 đặt hai khả năng cạnh nhau: học được điều mới, hay chỉ dùng lại thứ sẵn có. Câu hỏi có hai cửa rõ ràng dễ khiến người đọc đoán thử, và muốn biết đáp án.

**Đoạn 3 là một chuỗi móc xích.** Muốn trả lời thì phải đo ranh giới → cách đo quen thuộc chỉ đo trung bình → như vậy dễ đánh giá thấp → để khắc phục, dùng pass@k → nghĩa là gì → vì sao chặt chẽ. Mỗi câu xử lý đúng điều câu trước để lại.

**Phát hiện viết thành câu, không viết thành nhãn.** Người đọc lướt chỉ cần đọc bốn câu đầu của đoạn 5-8 là nắm đủ kết quả.

## Chỗ còn khó đọc

- Một ý được gọi bằng nhiều tên: *capacity*, *boundary*, *coverage*, *scope*, *potential*. Người mới dễ tưởng là các khái niệm khác nhau.
- Câu I9.1 lặp lại đoạn 5-8, còn I9.2 gần trùng với A10. Đoạn kết thêm được ít điều mới.

## Thử áp dụng

Với bài phản biện, viết đủ ba bước rồi mới nêu kết quả:

> *[Phương pháp X] has driven [thành công thật]. It is widely believed that [niềm tin, viết ở dạng mạnh nhất]. Yet it remains unclear whether X does [khả năng 1] or merely [khả năng 2].*
