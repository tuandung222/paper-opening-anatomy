# Nghệ thuật dẫn người đọc

Mười hai kỹ thuật dưới đây rút ra từ 13 bài. Có kỹ thuật gặp ở nhiều bài, có kỹ thuật chỉ thấy rõ ở một bài; mục **Xem** ghi đúng chỗ. Các ví dụ trước/sau do trang này tự viết, cùng nói về một đề tài giả định (bộ nhớ đệm cho hệ thống tìm kiếm) để bạn dễ so sánh.

## Nối câu với câu

### 1. Cũ trước, mới sau

Mở câu bằng thứ người đọc vừa gặp, kết câu bằng thứ mới. Cái mới ở cuối câu này thành cái cũ ở đầu câu sau. Đây là lý do lớn nhất khiến một đoạn văn trôi.

**Trước**

> Caches speed up retrieval. Stale entries are a problem in caches. Wrong answers can result from stale entries.

**Sau**

> Caches speed up retrieval. But caches go stale, and stale entries produce wrong answers.

**Câu gốc**

> Large Language Models (LLMs) are conversational interfaces.<br><small>[Lost in Conversation, A1](../papers/04-lost-in-conversation.md#a1)</small>

> As such, LLMs have the potential to assist their users not only when they can fully specify the task at hand, but also to help them define, explore, and refine what they need through multi-turn conversational exchange.<br><small>[Lost in Conversation, A2](../papers/04-lost-in-conversation.md#a2)</small>

**Xem:** [Does RL Really](../papers/02-rlvr.md), đoạn 3; [Lost in Conversation](../papers/04-lost-in-conversation.md), A1-A2.

### 2. Danh từ tóm ý

Gói cả câu trước vào cụm *this + danh từ*, rồi đi tiếp. Đừng để *this* đứng một mình, vì người đọc phải đoán nó chỉ cái gì.

**Trước**

> Entries expire at a fixed time. This hurts rare queries.

**Sau**

> Entries expire at a fixed time. This rigid schedule hurts rare queries.

Danh từ bạn chọn còn mang theo thái độ: *schedule* thì trung tính, *rigid schedule* đã là phê bình.

**Câu gốc**

> Generative AI supports a remarkable diversity of tasks, variation in how those tasks are formulated, and a wide range of input types.<br><small>[Evaluation Artifacts, A1](../papers/06-evaluation-artifacts.md#a1)</small>

> This same flexibility also creates many researcher degrees of freedom in the design of evaluations, where even seemingly minor design differences can substantially affect findings.<br><small>[Evaluation Artifacts, A2](../papers/06-evaluation-artifacts.md#a2)</small>

**Xem:** [Flexibility Trap](../papers/03-flexibility-trap.md) với *this flexibility*, *this commitment*; [Evaluation Artifacts](../papers/06-evaluation-artifacts.md), A2.

### 3. Chuỗi chủ ngữ

Trong một đoạn, giữ chủ ngữ của các câu xoay quanh một đối tượng. Người đọc luôn biết ai đang làm gì.

**Trước**

> We propose FreshCache. Expiry times are predicted by a small model. Users see fewer errors.

**Sau**

> We propose FreshCache. It predicts when each entry will expire. Its predictions cut user-visible errors.

**Câu gốc**

> D4RT utilizes a unified transformer architecture to jointly infer depth, spatio-temporal correspondence, and full camera parameters from a single video.<br><small>[D4RT, A3](../papers/09-d4rt.md#a3)</small>

> Its core innovation is a novel querying mechanism that sidesteps the heavy computation of dense, per-frame decoding and the complexity of managing multiple, task-specific decoders.<br><small>[D4RT, A4](../papers/09-d4rt.md#a4)</small>

> Our decoding interface allows the model to independently and flexibly probe the 3D position of any point in space and time.<br><small>[D4RT, A5](../papers/09-d4rt.md#a5)</small>

> The result is a lightweight and highly scalable method that enables remarkably efficient training and inference.<br><small>[D4RT, A6](../papers/09-d4rt.md#a6)</small>

**Xem:** [D4RT](../papers/09-d4rt.md), A3-A6; [VGGT](../papers/08-vggt.md), I3.3-I3.5 với *VGGT*, *It*, *it*.

### 4. Từ nối chỉ đúng hướng

Từ nối là biển báo. *However* báo quẹo, *Moreover* báo đi thẳng, *To this end* báo sắp có giải pháp. Đặt sai biển còn tệ hơn không đặt.

| Muốn báo | Dùng |
|---|---|
| Đổi hướng | *However, Yet, Even so* |
| Hệ quả | *As a result, Consequently, This means that* |
| Sắp có cách giải | *To address this, To this end* |
| Điểm quan trọng nhất | *Crucially*, tối đa một lần mỗi abstract |
| Điều không ngờ | *Surprisingly*, chỉ khi thật sự trái với niềm tin đã nêu |

Nếu bỏ từ nối mà người đọc vẫn hiểu quan hệ giữa hai câu, hãy bỏ nó.

## Nhịp

### 5. Câu ngắn để chốt

Câu ngắn chỉ mạnh khi đứng cạnh câu dài. Dùng nó cho tên gọi, cú lật, hoặc kết quả đắt nhất.

**Trước**

> We find that, across all of the workloads that we examined, which cover search, chat and recommendation, the majority of cached errors, which we call silent staleness, come from a small number of entries.

**Sau**

> Across search, chat and recommendation workloads, most cached errors come from a small number of entries. We call this silent staleness.

**Câu gốc**

> We find that results are remarkably fragile: a different design choice changes the conclusion from the reproduced evaluations as much as 81% of the time.<br><small>[Evaluation Artifacts, A7](../papers/06-evaluation-artifacts.md#a7)</small>

> However, this fragility is not always idiosyncratic.<br><small>[Evaluation Artifacts, A8](../papers/06-evaluation-artifacts.md#a8)</small>

> In some settings, we can train a model that predicts the result of unseen evaluation designs with a mean held-out predictive R² of 0.779, revealing that seemingly fragile evaluation results may still have a learnable structure.<br><small>[Evaluation Artifacts, A9](../papers/06-evaluation-artifacts.md#a9)</small>

**Xem:** [Safety Alignment](../papers/01-safety-alignment.md), A3-A4 (36 rồi 9 từ); [Evaluation Artifacts](../papers/06-evaluation-artifacts.md), A8 (7 từ); [VGGT](../papers/08-vggt.md), I3.4-I3.5. Đây là kỹ thuật để dùng một hai lần, không phải quy định: nhiều bài được giải không có câu nào dưới 13 từ trong abstract.

### 6. Đoạn một câu làm bản lề

Khi câu chuyện chuyển từ *cái gì* sang *vì sao*, một câu đứng riêng báo cho mắt biết sắp có khúc quanh. Mỗi intro chỉ nên có một.

**Xem** (ví dụ duy nhất trong bộ này)**:** [Flexibility Trap](../papers/03-flexibility-trap.md), đoạn 4.

### 7. Câu dài phải có tay vịn

Câu dài đọc được khi có chỗ bám: dấu hai chấm, (i)(ii)(iii), hoặc các vế cùng khuôn. Động từ chính phải đến sớm.

**Trước**

> Existing policies, because they treat all entries alike and ignore query frequency while also needing manual tuning for each workload, fail.

**Sau**

> Existing policies fail for three reasons: (i) they treat all entries alike, (ii) they ignore query frequency, and (iii) they need manual tuning for each workload.

**Câu gốc**

> Much like real-world tasks that require a creative, far-sighted leap of thought, our tasks require an implicit, open-ended stochastic planning step that either (a) discovers new connections in an abstract knowledge graph (like in wordplay, drawing analogies, or research) or (b) constructs new patterns (like in designing math problems or new proteins).<br><small>[Roll the dice, A3](../papers/07-roll-the-dice.md#a3)</small>

**Xem:** [Motion Attribution](../papers/10-motion-attribution.md), I3.4; [Lost in Conversation](../papers/04-lost-in-conversation.md), đoạn 6; [Roll the dice](../papers/07-roll-the-dice.md), A3.

## Giữ người đọc

### 8. Đặt câu hỏi, rồi trả lời

Câu hỏi tạo ra một khoảng trống mà người đọc muốn lấp. Hỏi rõ hai khả năng thì càng mạnh. Trả lời sớm, đừng treo quá một đoạn.

> *Do longer expiry times cause these errors, or do they merely expose them?*

**Xem:** [Does RL Really](../papers/02-rlvr.md), I2.2; [Motion Attribution](../papers/10-motion-attribution.md), đoạn 1; [Evaluation Artifacts](../papers/06-evaluation-artifacts.md), đoạn 3.

### 9. Ví dụ ngay sau điều trừu tượng

Người đọc hiểu qua ví dụ, còn định nghĩa để xác nhận lại. Chọn ví dụ nhỏ nhất có thể.

**Trước**

> Temporal inconsistency between cached and source states degrades correctness.

**Sau**

> A cache can return an answer that is no longer true. Ask for a store's opening hours the day after they change, and it repeats the old ones.

**Xem:** [How much memorize](../papers/05-memorize.md), cuối đoạn 3; [Safety Alignment](../papers/01-safety-alignment.md), đoạn 2; [Roll the dice](../papers/07-roll-the-dice.md), I1.3.

### 10. Nhượng bộ trước, phản bác sau

Trình bày quan điểm đối lập ở dạng mạnh nhất. Người đọc đang tin nó sẽ thấy được tôn trọng và chịu đọc tiếp.

> *At first glance, a longer expiry time should always help: it means more hits. This holds only if entries stay correct.*

**Câu gốc**

> Reinforcement Learning with Verifiable Rewards (RLVR) has recently demonstrated notable success in enhancing the reasoning performance of large language models (LLMs), particularly on mathematics and programming tasks.<br><small>[Does RL Really, A1](../papers/02-rlvr.md#a1)</small>

> Similar to how traditional RL helps agents explore and learn new strategies, RLVR is believed to enable LLMs to continuously self-improve, thus acquiring novel reasoning abilities beyond those of the corresponding base models.<br><small>[Does RL Really, A2](../papers/02-rlvr.md#a2)</small>

> Surprisingly, we find that the current training setup does not elicit fundamentally new reasoning patterns.<br><small>[Does RL Really, A4](../papers/02-rlvr.md#a4)</small>

**Xem:** [1000 Layers](../papers/13-1000-layers.md), đoạn 2; [Does RL Really](../papers/02-rlvr.md), đoạn 1; [Roll the dice](../papers/07-roll-the-dice.md), đoạn 4.

## Giữ ý rõ

### 11. Một ý, một tên

Văn chương tránh lặp từ, paper thì ngược lại. Đổi từ là báo hiệu đổi nghĩa. Đã gọi là *staleness* thì đừng chuyển sang *obsolescence* cho phong phú.

Tên tốt thì ngắn, gợi hình, và có vế đối lập: nông/sâu, yếu/mạnh, đối mặt/né tránh.

**Câu gốc**

> We refer to this issue as shallow safety alignment.<br><small>[Safety Alignment, A4](../papers/01-safety-alignment.md#a4)</small>

> Overall, we advocate that future safety alignment should be made more than just a few tokens deep.<br><small>[Safety Alignment, A10](../papers/01-safety-alignment.md#a10)</small>

**Xem mặt tốt:** [Safety Alignment](../papers/01-safety-alignment.md). **Xem mặt chưa tốt:** [Does RL Really](../papers/02-rlvr.md) dùng năm từ cho gần cùng một ý.

### 12. Khẳng định đúng liều

Chắc ở chỗ có số liệu, dè dặt ở chỗ suy rộng. Một câu chỉ cần một từ dè dặt.

**Quá yếu**

> Our results may possibly suggest that errors could be somewhat reduced.

**Quá mạnh**

> FreshCache eliminates cache errors.

**Đúng liều**

> FreshCache cuts errors by 40% on our three workloads. We expect similar gains wherever entries expire at uneven rates.

**Câu gốc**

> However, in this paper, we find that for general reasoning tasks (e.g., mathematics and coding), arbitrary order generation may in fact limit the reasoning potential of dLLMs.<br><small>[Flexibility Trap, A3](../papers/03-flexibility-trap.md#a3)</small>

> In some settings, we can train a model that predicts the result of unseen evaluation designs with a mean held-out predictive R² of 0.779, revealing that seemingly fragile evaluation results may still have a learnable structure.<br><small>[Evaluation Artifacts, A9](../papers/06-evaluation-artifacts.md#a9)</small>

**Xem:** [Flexibility Trap](../papers/03-flexibility-trap.md), nhắc lại phạm vi *general reasoning tasks* ở hầu hết các khẳng định chính.
