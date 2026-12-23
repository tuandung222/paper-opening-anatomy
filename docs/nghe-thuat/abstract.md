# Khuôn abstract

13 abstract trong bộ này dài **132-261 từ**, gồm **5-11 câu**. Phần lớn đi qua cùng một chuỗi câu hỏi:

| Bước | Người đọc đang hỏi | Số câu thường gặp |
|---|---|---|
| 1 | Chuyện gì đang diễn ra? | 1-2 |
| 2 | Có gì không ổn, hoặc chưa ai biết? | 1 |
| 3 | Các bạn làm gì? | 1-2 |
| 4 | Tìm ra gì? | 1-3 |
| 5 | Vì sao lại thế? | 0-2 |
| 6 | Vậy thì sao? | 1 |

## Ba cách mở đầu

| Cách mở | Dùng khi | Ví dụ |
|---|---|---|
| **Bối cảnh, rồi khoảng trống hoặc niềm tin** | Bài phát hiện, bài phân tích | [2](../papers/02-rlvr.md), [3](../papers/03-flexibility-trap.md), [4](../papers/04-lost-in-conversation.md), [6](../papers/06-evaluation-artifacts.md), [11](../papers/11-diffusion-memorize.md), [12](../papers/12-superposition.md), [13](../papers/13-1000-layers.md) |
| **Vào thẳng vấn đề** | Vấn đề tự nó đã đáng lo hoặc rất rõ | [1](../papers/01-safety-alignment.md), [9](../papers/09-d4rt.md), [10](../papers/10-motion-attribution.md) |
| **Vào thẳng đóng góp** | Bài toán đã quen, hoặc chính công cụ mới là điểm hấp dẫn | [5](../papers/05-memorize.md), [7](../papers/07-roll-the-dice.md), [8](../papers/08-vggt.md) |

**Bối cảnh trước**

> The success of today's large language models (LLMs) depends on the observation that larger models perform better.<br><small>[Superposition, A1](../papers/12-superposition.md#a1)</small>

> However, the origin of this neural scaling law, that loss decreases as a power law with model size, remains unclear.<br><small>[Superposition, A2](../papers/12-superposition.md#a2)</small>

**Vào thẳng vấn đề**

> The safety alignment of current Large Language Models (LLMs) is vulnerable.<br><small>[Safety Alignment, A1](../papers/01-safety-alignment.md#a1)</small>

**Vào thẳng đóng góp**

> We present VGGT, a feed-forward neural network that directly infers all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views.<br><small>[VGGT, A1](../papers/08-vggt.md#a1)</small>

Người mới viết nên chọn cách đầu. Cách thứ ba nhanh nhất nhưng dễ mất người đọc ngoài ngành.

## Câu mở đầu

- **Ngắn là lợi thế, không phải điều kiện.** Câu đầu của 13 bài dài 7-37 từ, ở giữa là 19. Bài 4 (7 từ) và bài 1 (11 từ) mở gọn nhất.
- **Nên cụ thể.** Kiểu câu "X đã đạt nhiều thành tựu" hợp với mọi paper, nên không nói gì về paper của bạn. [Bài 11](../papers/11-diffusion-memorize.md) cũng mở như vậy, nhưng chỉ tốn 13 từ rồi nêu câu đố ngay ở câu hai. Nếu buộc phải mở chung chung, hãy làm nhanh như thế.

## Câu cuối

Câu cuối là câu được nhớ. Có bốn kiểu tốt:

| Kiểu | Ví dụ |
|---|---|
| Thông điệp cho cả lĩnh vực | [1](../papers/01-safety-alignment.md), [2](../papers/02-rlvr.md), [6](../papers/06-evaluation-artifacts.md) |
| Nói lại phát hiện bằng lời thường | [4](../papers/04-lost-in-conversation.md) |
| Điều bất ngờ còn lại | [13](../papers/13-1000-layers.md) |
| Phạm vi áp dụng rộng hơn | [8](../papers/08-vggt.md), [12](../papers/12-superposition.md) |

**Thông điệp**

> Overall, we advocate that future safety alignment should be made more than just a few tokens deep.<br><small>[Safety Alignment, A10](../papers/01-safety-alignment.md#a10)</small>

**Lời thường**

> In simpler terms, we discover that *when LLMs take a wrong turn in a conversation, they get lost and do not recover*.<br><small>[Lost in Conversation, A8](../papers/04-lost-in-conversation.md#a8)</small>

**Điều bất ngờ còn lại**

> Increasing the model depth not only increases success rates but also qualitatively changes the behaviors learned.<br><small>[1000 Layers, A6](../papers/13-1000-layers.md#a6)</small>

## Con số

- Một hoặc hai con số là đủ. Mỗi con số cần mốc so sánh: tăng từ đâu, hơn ai.
- Đặt con số ở cuối hoặc gần cuối câu.
- Con số trong abstract phải khớp với intro, hình và bảng. Hai bài được giải vẫn để lệch: [bài 4](../papers/04-lost-in-conversation.md) và [bài 6](../papers/06-evaluation-artifacts.md).

## Khung điền

=== "Bài phát hiện"

    > [Sự thật ngắn về lĩnh vực]. It is widely assumed that [niềm tin]. We test this by [cách làm]. Surprisingly, [kết quả trái ngược]: [con số và mốc so sánh]. This happens because [cơ chế]. We call this effect [tên]. Our results suggest that [thông điệp].

=== "Bài phương pháp"

    > Despite [tiến bộ], [điều vẫn chưa làm được]. We present [tên], a [loại] that [làm gì]. The key idea is [một động từ]. This lets [tên] [khả năng mới]. On [bài toán], [tên] [con số] over [mốc so sánh]. [Ý nghĩa rộng hơn].

=== "Bài giải thích"

    > [Quy luật quan sát được]. Why it holds is unclear. We propose that [giả thuyết], meaning that [giải nghĩa]. When [điều kiện yếu], [kết quả 1]; when [điều kiện mạnh], [kết quả 2]. Real [hệ thống] fall in the second case. This explains [hiện tượng] and predicts [điều kiểm chứng được].
