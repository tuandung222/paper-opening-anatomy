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

## Khung điền

Chọn khung theo loại bài, thay chữ trong ngoặc vuông, rồi sửa lại cho ra giọng của bạn. Số nhỏ đầu câu giúp dò câu nào của ví dụ ứng với câu nào của khung. Chỗ ==tô vàng== là phần giữ nguyên từ khung.

Đề tài và số liệu trong ví dụ là giả định. Ví dụ ngắn hơn abstract thật, vì bài thật cần thêm chi tiết về cách làm và kết quả.

=== "Bài phát hiện"

    **Hợp với** kết quả trái với điều nhiều người tin. Gần nhất với [bài 2](../papers/02-rlvr.md) và [bài 3](../papers/03-flexibility-trap.md).

    **Khung**

    > <b class="so">1</b>[Sự thật ngắn về lĩnh vực]. <b class="so">2</b>It is widely assumed that [niềm tin]. <b class="so">3</b>We test this belief by [cách làm]. <b class="so">4</b>Surprisingly, [kết quả trái ngược]: [con số và mốc so sánh]. <b class="so">5</b>The reason is that [cơ chế]. <b class="so">6</b>We call this effect [tên]. <b class="so">7</b>Our results suggest that [thông điệp].

    **Điền thử**

    > <b class="so">1</b>Search engines cache results to answer faster. <b class="so">2</b>==It is widely assumed that== popular results need refreshing most often. <b class="so">3</b>==We test this belief by== tracking how often 10,000 cached results change over one month. <b class="so">4</b>==Surprisingly==, popularity says almost nothing about change: 6% of the most popular results changed, against 7% of all others. <b class="so">5</b>==The reason is that== popular queries often ask about settled facts, such as capital cities or unit conversions. <b class="so">6</b>==We call this effect== the popularity illusion. <b class="so">7</b>==Our results suggest that== caches should refresh by rate of change, not by popularity.

    Câu 2 dựng niềm tin để câu 4 có cái mà lật. Bỏ câu 2 thì chữ *Surprisingly* không còn nghĩa. Câu 5 trả lời ngay câu hỏi *vì sao*, trước khi người đọc kịp nghi ngờ.

=== "Bài phương pháp"

    **Hợp với** một cách làm mới. Gần nhất với [bài 8](../papers/08-vggt.md), [bài 9](../papers/09-d4rt.md) và [bài 10](../papers/10-motion-attribution.md).

    **Khung**

    > <b class="so">1</b>Despite [tiến bộ], [điều vẫn chưa làm được]. <b class="so">2</b>We present [tên], a [loại] that [làm gì]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [thứ vừa có], [tên] can [khả năng mới]. <b class="so">5</b>On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. <b class="so">6</b>[Ý nghĩa rộng hơn].

    **Điền thử**

    > <b class="so">1</b>==Despite== decades of work on caching, most caches still expire every result on one fixed schedule. <b class="so">2</b>==We present== FreshCache, ==a== caching policy ==that== predicts how soon each result will change. <b class="so">3</b>==The key idea is to== learn the lifetime of each result from its own past changes. <b class="so">4</b>==With== these lifetimes, FreshCache ==can== expire fast-changing results early and leave stable ones alone. <b class="so">5</b>==On== three query logs, FreshCache cuts stale answers by 40% ==compared with== a fixed schedule at the same hit rate. <b class="so">6</b>Freshness is a property of each result, and caches should treat it that way.

    Câu 3 nói ý tưởng bằng đúng một động từ, *learn*. Câu 4 mở bằng *these lifetimes*, tức thứ câu 3 vừa tạo ra, nên hai câu dính vào nhau. Câu 5 có đủ phạm vi, con số và mốc so sánh.

=== "Bài giải thích"

    **Hợp với** một hiện tượng đã biết mà chưa ai rõ vì sao. Gần nhất với [bài 11](../papers/11-diffusion-memorize.md) và [bài 12](../papers/12-superposition.md).

    **Khung**

    > <b class="so">1</b>[Quy luật quan sát được]. <b class="so">2</b>Why this [quy luật] holds is unclear. <b class="so">3</b>We propose that [giả thuyết], meaning that [giải nghĩa]. <b class="so">4</b>When [điều kiện yếu], [kết quả 1]; when [điều kiện mạnh], [kết quả 2]. <b class="so">5</b>Real [hệ thống] fall in the second case. <b class="so">6</b>This account explains [hiện tượng] and predicts [điều kiểm chứng được].

    **Điền thử**

    > <b class="so">1</b>Each time a cache doubles in size, its misses fall by roughly the same fraction. <b class="so">2</b>==Why this== pattern ==holds is unclear==. <b class="so">3</b>==We propose that== it comes from repetition, ==meaning that== a few queries are asked again and again while most are asked once. <b class="so">4</b>==When== queries rarely repeat, extra space barely helps; ==when== they often repeat, every doubling captures a new group of repeated queries. <b class="so">5</b>==Real== search logs ==fall in the second case==. <b class="so">6</b>==This account explains== why the pattern appears in so many systems ==and predicts== that it will weaken when results are personalized.

    Câu 2 chỉ sáu từ, đứng giữa hai câu dài hơn, nên câu đố nổi lên. Hai vế của câu 4 cùng khuôn: hiểu vế đầu là tự đọc được vế sau. Câu 6 đưa ra một dự đoán, để người khác có thể kiểm tra bạn sai hay đúng.

**Luyện ngay:** [viết lại abstract của 13 paper bằng ba khung này](../luyen-viet/thu-thach.md).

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
- Con số trong abstract phải khớp với intro, hình và bảng. Ở [bài 4](../papers/04-lost-in-conversation.md) và [bài 6](../papers/06-evaluation-artifacts.md), số ở abstract và intro không trùng nhau. Có thể do cách tính hoặc phiên bản khác nhau, nhưng người đọc kỹ sẽ khựng lại.
