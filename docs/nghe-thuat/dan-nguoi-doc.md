# Nghệ thuật dẫn người đọc

Mười hai kỹ thuật dưới đây rút ra từ 13 bài. Có kỹ thuật gặp ở nhiều bài, có kỹ thuật chỉ thấy rõ ở một bài; mục **Xem** ghi đúng chỗ. Các ví dụ trước/sau do trang này tự viết, cùng nói về một đề tài giả định (bộ nhớ đệm cho hệ thống tìm kiếm) để bạn dễ so sánh.

## Nối câu với câu

### 1. Cũ trước, mới sau

Mở câu bằng thứ người đọc vừa gặp, kết câu bằng thứ mới. Cái mới ở cuối câu này thành cái cũ ở đầu câu sau. Đây là lý do lớn nhất khiến một đoạn văn trôi.

**Trước**

> Caches speed up retrieval. Stale entries are a problem in caches. Wrong answers can result from stale entries.

**Sau**

> Caches speed up retrieval. But caches go stale, and stale entries produce wrong answers.

**Xem:** [Does RL Really](../papers/02-rlvr.md), đoạn 3; [Lost in Conversation](../papers/04-lost-in-conversation.md), A1-A2.

### 2. Danh từ tóm ý

Gói cả câu trước vào cụm *this + danh từ*, rồi đi tiếp. Đừng để *this* đứng một mình, vì người đọc phải đoán nó chỉ cái gì.

**Trước**

> Entries expire at a fixed time. This hurts rare queries.

**Sau**

> Entries expire at a fixed time. This rigid schedule hurts rare queries.

Danh từ bạn chọn còn mang theo thái độ: *schedule* thì trung tính, *rigid schedule* đã là phê bình.

**Xem:** [Flexibility Trap](../papers/03-flexibility-trap.md) với *this flexibility*, *this commitment*; [Evaluation Artifacts](../papers/06-evaluation-artifacts.md), A2.

### 3. Chuỗi chủ ngữ

Trong một đoạn, giữ chủ ngữ của các câu xoay quanh một đối tượng. Người đọc luôn biết ai đang làm gì.

**Trước**

> We propose FreshCache. Expiry times are predicted by a small model. Users see fewer errors.

**Sau**

> We propose FreshCache. It predicts when each entry will expire. Its predictions cut user-visible errors.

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

**Xem:** [1000 Layers](../papers/13-1000-layers.md), đoạn 2; [Does RL Really](../papers/02-rlvr.md), đoạn 1; [Roll the dice](../papers/07-roll-the-dice.md), đoạn 4.

## Giữ ý rõ

### 11. Một ý, một tên

Văn chương tránh lặp từ, paper thì ngược lại. Đổi từ là báo hiệu đổi nghĩa. Đã gọi là *staleness* thì đừng chuyển sang *obsolescence* cho phong phú.

Tên tốt thì ngắn, gợi hình, và có vế đối lập: nông/sâu, yếu/mạnh, đối mặt/né tránh.

**Xem mặt tốt:** [Safety Alignment](../papers/01-safety-alignment.md). **Xem mặt chưa tốt:** [Does RL Really](../papers/02-rlvr.md) dùng năm từ cho gần cùng một ý.

### 12. Khẳng định đúng liều

Chắc ở chỗ có số liệu, dè dặt ở chỗ suy rộng. Một câu chỉ cần một từ dè dặt.

**Quá yếu**

> Our results may possibly suggest that errors could be somewhat reduced.

**Quá mạnh**

> FreshCache eliminates cache errors.

**Đúng liều**

> FreshCache cuts errors by 40% on our three workloads. We expect similar gains wherever entries expire at uneven rates.

**Xem:** [Flexibility Trap](../papers/03-flexibility-trap.md), nhắc lại phạm vi *general reasoning tasks* ở hầu hết các khẳng định chính.
