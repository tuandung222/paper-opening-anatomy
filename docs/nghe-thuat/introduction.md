# Khuôn introduction

Một intro tốt là một chuỗi hỏi đáp. Người đọc không thấy câu hỏi, nhưng luôn nhận được câu trả lời đúng lúc họ bắt đầu thắc mắc.

## Năm kiểu dẫn chuyện

### Khoảng trống

*Thực tế cần X → mọi người đang làm Y → X và Y không khớp → bài này lấp chỗ đó.*

Dễ viết nhất, hợp với đa số bài. Khoảng trống phải là *hỏng ở đâu và vì sao*, không phải "chưa ai nghiên cứu".

**Xem:** [Lost in Conversation](../papers/04-lost-in-conversation.md), [How much memorize](../papers/05-memorize.md), [Motion Attribution](../papers/10-motion-attribution.md)

### Lật niềm tin

*Ai cũng tin X, có lý do chính đáng → kiểm tra kỹ → X không đúng, hoặc chỉ đúng một phần → vì sao → nên làm gì.*

Mạnh nhất, cũng rủi ro nhất. Phải trình bày X thật công bằng.

**Xem:** [Does RL Really](../papers/02-rlvr.md), [Flexibility Trap](../papers/03-flexibility-trap.md), [1000 Layers](../papers/13-1000-layers.md)

### Chẩn đoán

*Có nhiều triệu chứng → các lời giải thích cũ chưa đủ → một nguyên nhân chung → nguyên nhân đó giải thích được những gì.*

**Xem:** [Safety Alignment](../papers/01-safety-alignment.md), [Why Diffusion](../papers/11-diffusion-memorize.md), [Superposition](../papers/12-superposition.md)

### Bước tiến tất yếu

*Lĩnh vực đang đi theo hướng này → còn vướng một chỗ → bài này gỡ chỗ đó.*

Hợp với bài phương pháp có kết quả mạnh.

**Xem:** [VGGT](../papers/08-vggt.md), [D4RT](../papers/09-d4rt.md)

### Đo lại cho đúng

*Ta muốn biết X → cách đo hiện nay không đáng tin → đây là cách đo khác → nó cho thấy gì.*

**Xem:** [Evaluation Artifacts](../papers/06-evaluation-artifacts.md), [Roll the dice](../papers/07-roll-the-dice.md)

## 13 bài này thật sự làm gì

Phần này đếm trên chính 13 introduction. Các bài được gọi bằng số thứ tự 1-13, bấm vào số để tới đúng đoạn. Cách xếp nhóm là theo cách đọc của trang này.

### Bao lâu thì nói "bài này làm gì"?

| Nói lần đầu ở | Số bài | Bài |
|---|---|---|
| Đoạn 1 | 0 | |
| Đoạn 2 | 4 | [1](../papers/01-safety-alignment.md#i2), [6](../papers/06-evaluation-artifacts.md#i2), [7](../papers/07-roll-the-dice.md#i2), [11](../papers/11-diffusion-memorize.md#i2) |
| Đoạn 3 | 6 | [2](../papers/02-rlvr.md#i3), [3](../papers/03-flexibility-trap.md#i3), [4](../papers/04-lost-in-conversation.md#i3), [8](../papers/08-vggt.md#i3), [9](../papers/09-d4rt.md#i3), [13](../papers/13-1000-layers.md#i3) |
| Đoạn 4 | 3 | [5](../papers/05-memorize.md#i4), [10](../papers/10-motion-attribution.md#i4), [12](../papers/12-superposition.md#i4) |

Không bài nào nói ngay ở đoạn 1, cũng không bài nào để sau đoạn 4. Tính theo số từ thì khác nhau nhiều: bài 7 nói khi mới đi được 16% intro, bài 12 đợi tới 63%.

### Câu cuối của đoạn 1

- **Hé ra vấn đề hoặc câu hỏi, 8 bài:** [1](../papers/01-safety-alignment.md#i1), [4](../papers/04-lost-in-conversation.md#i1), [6](../papers/06-evaluation-artifacts.md#i1), [8](../papers/08-vggt.md#i1), [9](../papers/09-d4rt.md#i1), [10](../papers/10-motion-attribution.md#i1), [12](../papers/12-superposition.md#i1), [13](../papers/13-1000-layers.md#i1).
- **Đẩy kỳ vọng lên cao, 2 bài:** [2](../papers/02-rlvr.md#i1), [3](../papers/03-flexibility-trap.md#i1). Cả hai đều lật lại kỳ vọng đó trong một hai đoạn sau.
- **Đặt hai con số cạnh nhau rồi dừng, 1 bài:** [5](../papers/05-memorize.md#i1). Người đọc tự thấy lạ.
- **Nói vì sao đề tài sắp quan trọng, 1 bài:** [7](../papers/07-roll-the-dice.md#i1).
- **Chưa hé ra gì, 1 bài:** [11](../papers/11-diffusion-memorize.md#i1). Vấn đề chờ tới đoạn 2.

### Nói về công trình trước

Bốn cách đáng chú ý, đều hơn hẳn việc chỉ liệt kê:

- **Khen rồi chỉ ra chỗ dừng.** [Bài 8, đoạn 2](../papers/08-vggt.md#i2) coi DUSt3R và MASt3R là bước đầu cùng hướng, rồi nêu hai giới hạn.
- **Rút ra điểm chung.** [Bài 4, đoạn 2](../papers/04-lost-in-conversation.md#i2) gói cả nhóm vào một từ, *episodic*. [Bài 9, đoạn 2](../papers/09-d4rt.md#i2) nói điều mà hai cách đầu cùng thiếu.
- **Nêu điều kiện.** [Bài 12, đoạn 2](../papers/12-superposition.md#i2) không bác bỏ, chỉ nói các lời giải thích đúng khi nào.
- **Xét luôn cách vá.** [Bài 5, đoạn 3](../papers/05-memorize.md#i3) phản biện, rồi xét cách người khác đã sửa, rồi mới kết luận là chưa đủ.

### Nối đoạn này với đoạn kia

| Cách nối | Ví dụ |
|---|---|
| Nhắc lại điều vừa nói bằng một danh từ | [Bài 3, đoạn 4](../papers/03-flexibility-trap.md#i4) mở bằng *This counter-intuitive observation* |
| Hỏi ở đoạn trước, đáp ở đoạn sau | [Bài 2, đoạn 3](../papers/02-rlvr.md#i3) mở bằng *To rigorously answer this question* |
| Mang mục đích của đoạn trước sang | [Bài 7, đoạn 5](../papers/07-roll-the-dice.md#i5) mở bằng *In search of more definitive conclusions* |
| Lùi lại một bước cho công bằng | [Bài 13, đoạn 2](../papers/13-1000-layers.md#i2) mở bằng *At first glance* |
| Đánh số | [Bài 1, đoạn 3-5](../papers/01-safety-alignment.md#i3): *First, Second, Third* |
| Nhãn đầu đoạn | [Bài 10, đoạn 2-4](../papers/10-motion-attribution.md#i2): *Why it matters*, *Our method* |

Bốn cách đầu nối bằng **ý**, hai cách cuối nối bằng **hình thức**. Nhãn và số giúp người đọc lướt nhanh, còn nối bằng ý giúp người đọc từ đầu đến cuối không bị đứt mạch.

### Trình bày đóng góp

- **Danh sách riêng, 5 bài:** [6](../papers/06-evaluation-artifacts.md#i7), [7](../papers/07-roll-the-dice.md#i11), [9](../papers/09-d4rt.md#i4), [10](../papers/10-motion-attribution.md#i5), [13](../papers/13-1000-layers.md#i4).
- **Mỗi đóng góp một đoạn văn, 2 bài:** [1](../papers/01-safety-alignment.md#i3), [2](../papers/02-rlvr.md#i5).
- **Đóng khung, 1 bài:** [12](../papers/12-superposition.md#i4). **Viết liền trong một đoạn có đánh số, 1 bài:** [8](../papers/08-vggt.md#i6).
- **Không có danh sách nào, 4 bài:** 3, 4, 5, 11. Kết quả nằm luôn trong mạch kể.

Danh sách đóng góp vì vậy là thói quen, không phải bắt buộc.

## Mỗi đoạn làm một việc

| Đoạn | Người đọc hỏi | Câu cuối đoạn nên |
|---|---|---|
| 1 | Chuyện gì, sao tôi phải quan tâm? | hé ra vấn đề |
| 2 | Vấn đề cụ thể là gì? | thành câu hỏi nghiên cứu |
| 3 | Sao người khác chưa giải được? | chỉ ra điều còn thiếu |
| 4 | Ý tưởng của bạn là gì? | gợi ra kết quả |
| 5 | Có hiệu quả không, vì sao? | nối sang ý nghĩa |
| 6 | Tóm lại đóng góp gì? | trỏ tới các mục |

**Phép thử:** chép riêng câu đầu của mỗi đoạn ra một trang. Nếu đọc liền vẫn thành câu chuyện, intro đã có xương sống.

## Danh sách đóng góp

- **Viết thành kết luận, không viết thành công việc.** "Chúng tôi phân tích X" nói bạn bận gì. "X gây ra Y" nói người đọc nhận được gì. Xem [bài 2](../papers/02-rlvr.md), đoạn 5-8.
- **Các ý cùng một khuôn câu**, mỗi ý trỏ tới đúng mục. [Bài 10](../papers/10-motion-attribution.md) làm rất đều, dù ba ý đầu còn viết theo kiểu công việc. Tốt nhất là ghép hai bài: khuôn đều của bài 10, nội dung kết luận của bài 2.
- **Đừng chép lại abstract.** Đây là lỗi hay gặp nhất, kể cả trong các bài được giải ([6](../papers/06-evaluation-artifacts.md), [7](../papers/07-roll-the-dice.md)).

## Đoạn giới thiệu bố cục

Đoạn kiểu "Mục 2 trình bày..., mục 3 trình bày..." chỉ có trong [bài 4](../papers/04-lost-in-conversation.md) và [bài 12](../papers/12-superposition.md). Các bài khác bỏ hẳn, hoặc gắn số mục vào danh sách đóng góp. Bạn cũng có thể làm vậy.

## Số đo

--8<-- "table.md"

- *Từ mỗi câu* là trung bình trong intro.
- Mỗi công thức được tính là một từ. Trích dẫn, hình, khung câu hỏi tách riêng và chú thích không được tính.
- Bài 11 gộp cả công trình liên quan và thiết lập toán vào intro, nên dài hơn hẳn. Bài 10 có nhiều câu ngắn một phần vì nhãn đầu đoạn được tính là câu.
- Số đo để tham khảo. Đừng cố viết cho khớp.
