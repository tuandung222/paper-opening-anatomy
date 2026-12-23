# Pattern và mẫu câu

Trang này gom lại những gì lặp lại trong 13 abstract: sáu **mạch kể** cho cả abstract, rồi mười hai **mẫu câu** theo việc mà câu phải làm. Mỗi mẫu có câu gốc, khung để điền, và một câu điền thử.

Câu điền thử đều nói về một đề tài giả định: *FreshCache*, bộ nhớ đệm biết đoán khi nào dữ liệu cũ đi. Số liệu trong đó là bịa để minh họa.

## Sáu mạch kể

| Mạch | Các bước | Bài dùng | Hợp với |
|---|---|---|---|
| **Lật niềm tin** | Ai cũng tin X → kiểm tra → không hẳn → vì sao → nên làm gì | [2](../papers/02-rlvr.md), [3](../papers/03-flexibility-trap.md) | Kết quả trái mong đợi |
| **Thực tế lệch cách đo** | Đời thật thế này → cách đo thế kia → đo lại → mổ xẻ | [4](../papers/04-lost-in-conversation.md), [6](../papers/06-evaluation-artifacts.md) | Bài đánh giá, benchmark |
| **Chẩn đoán** | Triệu chứng → nguyên nhân chung → đặt tên → cách chữa | [1](../papers/01-safety-alignment.md) | Bài phân tích lỗi |
| **Giải câu đố** | Quan sát → chưa ai hiểu vì sao → giả thuyết → kiểm chứng | [11](../papers/11-diffusion-memorize.md), [12](../papers/12-superposition.md) | Bài lý thuyết, giải thích |
| **Đóng góp trước** | Đây là X → vì sao đáng kể → kết quả → dùng tiếp | [5](../papers/05-memorize.md), [7](../papers/07-roll-the-dice.md), [8](../papers/08-vggt.md) | Công cụ, mô hình, thước đo mới |
| **Lấp khoảng trống** | Còn thiếu Y → phương pháp → cơ chế → con số | [9](../papers/09-d4rt.md), [10](../papers/10-motion-attribution.md), [13](../papers/13-1000-layers.md) | Đa số bài phương pháp |

Chọn mạch trước, viết câu sau. Không biết chọn mạch nào thì dùng **Lấp khoảng trống**.

## 1. Mở bối cảnh

**Việc của câu:** đặt người đọc vào đúng chỗ, bằng một điều không ai cãi.

> Large Language Models (LLMs) are conversational interfaces.<br><small>[Lost in Conversation, A1](../papers/04-lost-in-conversation.md#a1)</small>

> Reinforcement Learning with Verifiable Rewards (RLVR) has recently demonstrated notable success in enhancing the reasoning performance of large language models (LLMs), particularly on mathematics and programming tasks.<br><small>[Does RL Really, A1](../papers/02-rlvr.md#a1)</small>


**Khung**

- *[X] is [một sự thật ngắn].*
- *[X] has recently shown notable success in [Y], particularly on [Z].*

**Điền thử:** *Search engines cache results to answer faster.*

**Tránh:** *In recent years, X has attracted much attention.* Câu này đúng với mọi đề tài.

## 2. Nêu khoảng trống

**Việc của câu:** chỉ ra chỗ hổng *cụ thể*, thường bằng một câu có hai vế trái nhau.

> Despite the rapid progress of video generation models, the role of data in influencing motion is poorly understood.<br><small>[Motion Attribution, A1](../papers/10-motion-attribution.md#a1)</small>

> Although analysis of LLM conversation logs has confirmed that underspecification occurs frequently in user instructions, LLM evaluation has predominantly focused on the single-turn, fully-specified instruction setting.<br><small>[Lost in Conversation, A3](../papers/04-lost-in-conversation.md#a3)</small>

> However, the origin of this neural scaling law, that loss decreases as a power law with model size, remains unclear.<br><small>[Superposition, A2](../papers/12-superposition.md#a2)</small>

> Scaling up self-supervised learning has driven breakthroughs in language and vision, yet comparable progress has remained elusive in reinforcement learning (RL).<br><small>[1000 Layers, A1](../papers/13-1000-layers.md#a1)</small>


**Khung**

- *Despite [tiến bộ], [điều cụ thể] is poorly understood.*
- *Although [thực tế], [cách làm hiện nay] has focused on [thứ khác].*
- *[X] works well for [A], yet comparable progress has remained elusive in [B].*

**Điền thử:** *Although results change at very different rates, most caches expire them on one fixed schedule.*

**Tránh:** *However, there are still some problems.* Người đọc cần biết vấn đề *nào*.

## 3. Thuật lại một niềm tin

**Việc của câu:** nói điều nhiều người tin, mà chưa nhận là mình tin.

> Similar to how traditional RL helps agents explore and learn new strategies, RLVR is believed to enable LLMs to continuously self-improve, thus acquiring novel reasoning abilities beyond those of the corresponding base models.<br><small>[Does RL Really, A2](../papers/02-rlvr.md#a2)</small>

> Intuitively, this flexibility implies a solution space that strictly supersets the fixed autoregressive trajectory, theoretically unlocking superior reasoning potential.<br><small>[Flexibility Trap, A2](../papers/03-flexibility-trap.md#a2)</small>


**Khung**

- *[X] is believed to [Y].*
- *Intuitively, [X] should [Y].*
- *It is widely assumed that [Y].*

**Điền thử:** *Intuitively, a longer expiry time should make a cache more useful.*

**Tránh:** *Everyone knows that...* Nghe mỉa mai, và không có căn cứ.

## 4. Lật lại

**Việc của câu:** nói điều ngược với kỳ vọng vừa dựng lên. Phải có câu kiểu 3 đi trước thì mới lật được.

> However, in this paper, we find that for general reasoning tasks (e.g., mathematics and coding), arbitrary order generation may in fact limit the reasoning potential of dLLMs.<br><small>[Flexibility Trap, A3](../papers/03-flexibility-trap.md#a3)</small>

> Surprisingly, we find that the current training setup does not elicit fundamentally new reasoning patterns.<br><small>[Does RL Really, A4](../papers/02-rlvr.md#a4)</small>


**Khung**

- *However, we find that for [phạm vi], [X] may in fact [ngược lại].*
- *Surprisingly, [X] does not [điều ai cũng chờ].*

**Điền thử:** *However, we find that for fast-changing queries, longer expiry times reduce the number of useful hits.*

**Tránh:** dùng *Surprisingly* khi chưa nói cho người đọc biết họ nên chờ điều gì.

## 5. Giới thiệu đóng góp

**Việc của câu:** tên, loại, làm được gì. Đúng thứ tự đó.

> We present VGGT, a feed-forward neural network that directly infers all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views.<br><small>[VGGT, A1](../papers/08-vggt.md#a1)</small>

> We propose a new method for estimating how much a model knows about a datapoint and use it to measure the capacity of modern language models.<br><small>[How much memorize, A1](../papers/05-memorize.md#a1)</small>


**Khung**

- *We present [Tên], a [loại] that [động từ cụ thể] [cái gì] from [đầu vào].*
- *We propose a method for [việc] and use it to [mục đích].*

**Điền thử:** *We present FreshCache, a caching policy that predicts how soon each result will change.*

**Tránh:** *We propose a novel and effective framework.* Hai tính từ mà chưa nói làm gì.

## 6. Nêu ý chính

**Việc của câu:** một động từ gánh cả phương pháp.

> Its core innovation is a novel querying mechanism that sidesteps the heavy computation of dense, per-frame decoding and the complexity of managing multiple, task-specific decoders.<br><small>[D4RT, A4](../papers/09-d4rt.md#a4)</small>

> We show that effective reasoning can be elicited by simply forgoing arbitrary order and applying standard Group Relative Policy Optimization (GRPO) instead.<br><small>[Flexibility Trap, A6](../papers/03-flexibility-trap.md#a6)</small>


**Khung**

- *The key idea is to [động từ] [đối tượng] instead of [cách cũ].*
- *Its core innovation is [cơ chế] that sidesteps [chi phí].*
- *[Kết quả] can be achieved by simply [việc đơn giản].*

**Điền thử:** *The key idea is to give each result its own expiry time instead of one shared schedule.*

## 7. Định nghĩa và đặt tên

**Việc của câu:** cho người đọc một cái tay cầm để nhắc lại ý đó về sau.

> We refer to this issue as shallow safety alignment.<br><small>[Safety Alignment, A4](../papers/01-safety-alignment.md#a4)</small>

> We propose that representation superposition, meaning that LLMs represent more features than they have dimensions, can be a key contributor to loss and cause neural scaling.<br><small>[Superposition, A3](../papers/12-superposition.md#a3)</small>


**Khung**

- *We refer to this [danh từ] as [tên ngắn].*
- *[Thuật ngữ], meaning that [lời thường], ...*
- *We call [A] [tên 1] and [B] [tên 2].*

**Điền thử:** *We refer to these unnoticed errors as silent staleness.*

**Tránh:** đặt tên rồi không dùng lại. Mỗi cái tên là một món nợ trí nhớ của người đọc.

## 8. Báo kết quả

**Việc của câu:** nói kết luận bằng lời trước, con số theo sau để chứng minh.

> We find that results are remarkably fragile: a different design choice changes the conclusion from the reproduced evaluations as much as 81% of the time.<br><small>[Evaluation Artifacts, A7](../papers/06-evaluation-artifacts.md#a7)</small>

> Our experiments confirm that all the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, with an average drop of 39% across six generation tasks.<br><small>[Lost in Conversation, A5](../papers/04-lost-in-conversation.md#a5)</small>


**Khung**

- *Results are [tính từ]: [con số và mốc so sánh].*
- *[X] improves [thước đo] by [số] over [mốc], across [phạm vi].*

**Điền thử:** *FreshCache cuts stale answers by 40% at the same hit rate, across three query logs.*

**Tránh:** *Our method achieves 87.3%.* Hơn ai, trên cái gì?

## 9. So sánh hai điều kiện

**Việc của câu:** hai vế cùng khuôn, chỉ đổi đúng một thứ.

> While RLVR-trained models outperform their base models at small k (e.g., k = 1), the base models achieve a higher pass@k score when k is large.<br><small>[Does RL Really, A5](../papers/02-rlvr.md#a5)</small>

> When superposition is weak, the loss follows a power law only if data feature frequencies are power-law distributed.<br><small>[Superposition, A5](../papers/12-superposition.md#a5)</small>

> In contrast, under strong superposition, the loss generically scales inversely with model dimension across a broad class of frequency distributions, due to geometric overlaps between representation vectors.<br><small>[Superposition, A6](../papers/12-superposition.md#a6)</small>


**Khung**

- *While [A] wins at [điều kiện 1], [B] wins when [điều kiện 2].*
- *When [X] is weak, [Y]. In contrast, when [X] is strong, [Z].*

**Điền thử:** *When results change slowly, both policies perform alike. In contrast, when results change quickly, only FreshCache stays accurate.*

## 10. Nguyên nhân và hệ quả

**Việc của câu:** trả lời *vì sao* ngay khi người đọc bắt đầu hỏi.

> We observe that dLLMs tend to exploit this order flexibility to bypass high-uncertainty tokens that are crucial for exploration, which can lead to a premature collapse of solution coverage.<br><small>[Flexibility Trap, A4](../papers/03-flexibility-trap.md#a4)</small>

> This creates a growing window of training times with <i>n</i> where models generalize effectively, despite showing strong memorization if training continues beyond it.<br><small>[Why Diffusion, A6](../papers/11-diffusion-memorize.md#a6)</small>


**Khung**

- *[X] tends to [hành vi], which leads to [hậu quả].*
- *This creates [hệ quả] in which [điều xảy ra].*
- *The effect stems from [nguyên nhân].*

**Điền thử:** *A fixed schedule refreshes popular but stable results, which leaves fast-changing ones out of date.*

## 11. Khẳng định đúng mức

**Việc của câu:** nói rõ kết quả đúng tới đâu.

> In some settings, we can train a model that predicts the result of unseen evaluation designs with a mean held-out predictive R² of 0.779, revealing that seemingly fragile evaluation results may still have a learnable structure.<br><small>[Evaluation Artifacts, A9](../papers/06-evaluation-artifacts.md#a9)</small>

> To our knowledge, this is the first framework to attribute motion rather than visual appearance in video generative models and to use it to curate fine-tuning data.<br><small>[Motion Attribution, A7](../papers/10-motion-attribution.md#a7)</small>


**Khung**

- *In some settings, [X] can [Y].*
- *To our knowledge, this is the first [danh từ] to [việc hẹp và cụ thể].*
- *We study [phạm vi]; whether this holds for [ngoài phạm vi] remains open.*

**Điền thử:** *We study web search; whether the same pattern holds for chat remains open.*

## 12. Kết

**Việc của câu:** để lại một điều đáng nhớ, không tóm tắt lại.

> Overall, we advocate that future safety alignment should be made more than just a few tokens deep.<br><small>[Safety Alignment, A10](../papers/01-safety-alignment.md#a10)</small>

> Overall, these findings suggest that even rigorous evaluations with reasonable design choices may provide surprisingly limited insight when considered in isolation.<br><small>[Evaluation Artifacts, A10](../papers/06-evaluation-artifacts.md#a10)</small>

> In simpler terms, we discover that *when LLMs take a wrong turn in a conversation, they get lost and do not recover*.<br><small>[Lost in Conversation, A8](../papers/04-lost-in-conversation.md#a8)</small>


**Khung**

- *Overall, our findings suggest that [bài học cho cả lĩnh vực].*
- *This highlights the need for [hướng đi], such as [ví dụ].*
- *In simpler terms, [kết luận bằng từ thông dụng].*

**Điền thử:** *In simpler terms, a cache should ask not how long to keep a result, but how soon it will be wrong.*
