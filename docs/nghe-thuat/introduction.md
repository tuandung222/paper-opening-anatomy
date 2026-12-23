# Khuôn introduction

Một intro tốt là một chuỗi hỏi đáp. Người đọc không thấy câu hỏi, nhưng luôn nhận được câu trả lời đúng lúc họ bắt đầu thắc mắc.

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

## Khung điền

Chọn khung theo loại bài, thay chữ trong ngoặc vuông, rồi sửa lại cho ra giọng của bạn. Mỗi khung có năm đoạn, vì hai trong ba đoạn đầu của bảng trên được gộp làm một. Số nhỏ là số đoạn, chỗ ==tô vàng== là phần giữ nguyên từ khung.

Đề tài và số liệu trong ví dụ là giả định, dùng chung với [khung abstract](abstract.md#khung-ien) để bạn so hai phần với nhau. Đây mới là bộ xương, khoảng 200 từ. Intro trong bộ này dài 312-1622 từ, nên khi viết thật hãy thêm chi tiết vào đoạn công trình trước, đoạn cách làm và đoạn kết quả.

Cả ba khung đều nói *bài này làm gì* ở đoạn 3, giống 6 trong 13 bài.

=== "Bài phát hiện"

    **Hợp với** kết quả trái với điều nhiều người tin. Gần nhất với [bài 2](../papers/02-rlvr.md), [bài 3](../papers/03-flexibility-trap.md) và [bài 13](../papers/13-1000-layers.md).

    **Khung**

    > <b class="so">1</b> **Niềm tin.** [Sự thật về lĩnh vực]. It is widely believed that [niềm tin], because [lý do nghe hợp lý].
    >
    > <b class="so">2</b> **Câu hỏi.** Yet [điều chưa ai kiểm tra]. [Vì sao cách đo quen thuộc chưa trả lời được]. We therefore ask: [câu hỏi]?
    >
    > <b class="so">3</b> **Cách kiểm tra.** To answer this question, we [cách làm]. This design lets us [phân biệt được điều gì].
    >
    > <b class="so">4</b> **Kết quả và lý do.** We find that [kết quả ngược]: [con số hoặc mốc so sánh]. The reason is that [cơ chế]. We call this effect [tên].
    >
    > <b class="so">5</b> **Đóng góp và thông điệp.** In short, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. These results suggest that [thông điệp].

    **Điền thử** (198 từ)

    > <b class="so">1</b> Search engines keep popular results in a cache, so that they can answer in milliseconds. ==It is widely believed that== popular results need refreshing most often, ==because== the topics behind them seem to move fast.
    >
    > <b class="so">2</b> ==Yet== this belief is rarely checked against data. Cache reports track the hit rate, which tells us how often a result is reused, not whether it is still correct. ==We therefore ask==: do popular results really change more often than others?
    >
    > <b class="so">3</b> ==To answer this question, we== follow 10,000 cached results for one month and record every change. ==This design lets us== separate how often a result is read from how often it changes.
    >
    > <b class="so">4</b> ==We find that== popularity says almost nothing about change: 6% of the most popular results changed, against 7% of all others. ==The reason is that== popular queries often ask about settled facts, such as capital cities or unit conversions. ==We call this effect== the popularity illusion.
    >
    > <b class="so">5</b> ==In short, we show that== popular results are not the fast-changing ones, that caches spend many refreshes where little changes, ==and== that a result's own history is a better guide. ==These results suggest that== caches should refresh by rate of change, not by popularity.

    Đoạn 1 nêu niềm tin kèm lý do, để người đọc cũng gật đầu. Đoạn 2 kết bằng câu hỏi, đoạn 3 mở bằng *To answer this question*, nên hai đoạn dính vào nhau. Con số 6% và 7% giống hệt [abstract mẫu](abstract.md#khung-ien): số ở hai nơi phải khớp.

=== "Bài phương pháp"

    **Hợp với** một cách làm mới. Gần nhất với [bài 8](../papers/08-vggt.md), [bài 9](../papers/09-d4rt.md) và [bài 10](../papers/10-motion-attribution.md).

    **Khung**

    > <b class="so">1</b> **Bài toán.** [Bài toán, và vì sao nó đáng làm]. [Cách làm quen thuộc]. That approach suits [trường hợp dễ], but [trường hợp khó].
    >
    > <b class="so">2</b> **Vì sao chưa giải được.** Prior work either [nhóm 1] or [nhóm 2]. Both [điểm chung], and neither can [điều còn thiếu].
    >
    > <b class="so">3</b> **Ý tưởng.** We introduce [tên], a [loại] that [làm gì]. The key idea is to [một động từ]. [Tên] first [bước 1], then [bước 2].
    >
    > <b class="so">4</b> **Kết quả.** On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. The gain comes from [nguồn của kết quả].
    >
    > <b class="so">5</b> **Đóng góp và ý nghĩa.** In summary, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. [Ý nghĩa rộng hơn].

    **Điền thử** (213 từ)

    > <b class="so">1</b> A stale answer is costly, because it looks exactly like a correct one. Most caches fight staleness by expiring every result on one fixed schedule. ==That approach suits== results that change at a similar pace, ==but== some change every minute and others stay the same for years.
    >
    > <b class="so">2</b> ==Prior work either== shortens the schedule for every result ==or== lets editors tag the urgent ones by hand. ==Both== treat freshness as a setting chosen in advance, ==and neither can== follow a result whose pace changes.
    >
    > <b class="so">3</b> ==We introduce== FreshCache, ==a== caching policy ==that== predicts how soon each result will change. ==The key idea is to== learn the lifetime of a result from its own past changes. FreshCache ==first== records when each result changed, ==then== sets it to expire just before the next change is likely.
    >
    > <b class="so">4</b> ==On== three query logs, FreshCache cuts stale answers by 40% ==compared with== a fixed schedule at the same hit rate. ==The gain comes from== better timing, not from extra refreshes, since both systems refresh equally often.
    >
    > <b class="so">5</b> ==In summary, we show that== results change at very different paces, that past changes predict the next one, ==and== that using these predictions removes many stale answers at no extra cost. Freshness is a property of each result, and caches should treat it that way.

    Đoạn 1 nói rõ cách cũ hợp lúc nào, hỏng lúc nào. Đoạn 2 không kể từng công trình mà tìm điểm chung, *a setting chosen in advance*, và ý tưởng ở đoạn 3 đi ngược đúng điểm đó. Đoạn 4 trả lời luôn nghi ngờ dễ gặp nhất: hay chỉ là làm mới nhiều hơn?

=== "Bài giải thích"

    **Hợp với** một hiện tượng đã biết mà chưa ai rõ vì sao. Gần nhất với [bài 1](../papers/01-safety-alignment.md), [bài 11](../papers/11-diffusion-memorize.md) và [bài 12](../papers/12-superposition.md).

    **Khung**

    > <b class="so">1</b> **Quy luật.** [Quy luật quan sát được]. [Quy luật đó đang được dùng vào việc gì]. Why it holds, however, remains unclear.
    >
    > <b class="so">2</b> **Lời giải thích cũ.** Existing explanations point to [nguyên nhân thường được nêu]. They work when [điều kiện], but [thực tế khác thế nào].
    >
    > <b class="so">3</b> **Giả thuyết.** We propose that [giả thuyết]. Consider [ví dụ nhỏ nhất]. [Điều xảy ra trong ví dụ].
    >
    > <b class="so">4</b> **Kiểm tra.** We test this account by [cách làm, có một thứ chỉnh được]. When [điều kiện yếu], [kết quả 1]; when [điều kiện mạnh], [kết quả 2]. Real [hệ thống] fall in the second case.
    >
    > <b class="so">5</b> **Được gì.** This account explains [hiện tượng] and predicts [điều kiểm chứng được]. It also tells us [điều có ích cho người làm].

    **Điền thử** (189 từ)

    > <b class="so">1</b> Each time a cache doubles in size, its misses fall by roughly the same fraction. Engineers rely on this pattern to decide how much memory to buy. ==Why it holds, however, remains unclear==.
    >
    > <b class="so">2</b> ==Existing explanations point to== the eviction rule, that is, how a cache chooses what to drop. ==They work when== one rule is studied at a time, ==but== the same pattern appears under very different rules.
    >
    > <b class="so">3</b> ==We propose that== the pattern comes from repetition in the queries, not from the cache. ==Consider== a log in which ten queries return every minute, a hundred every hour, and a thousand every day. Each time the cache grows, it catches the next group.
    >
    > <b class="so">4</b> ==We test this account by== generating query logs in which we control how often queries repeat. ==When== queries rarely repeat, extra space barely helps; ==when== they often repeat, every doubling captures a new group of repeated queries. ==Real== search logs ==fall in the second case==.
    >
    > <b class="so">5</b> ==This account explains== why the pattern appears in so many systems ==and predicts== that it will weaken when results are personalized. ==It also tells us== when buying more memory stops paying off.

    Ví dụ ở đoạn 3 chỉ có ba nhóm câu hỏi, đủ nhỏ để tính nhẩm. Đoạn 4 kiểm tra bằng cách chỉnh đúng một thứ. Đoạn 5 đưa ra một dự đoán, để người khác có thể kiểm tra bạn sai hay đúng.

**Luyện ngay:** [viết lại introduction của 13 paper bằng ba khung này](../luyen-viet/thu-thach-intro.md).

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

Không bài nào nói ngay ở đoạn 1, cũng không bài nào để sau đoạn 4. Tính theo số từ thì khác nhau nhiều: bài 7 nói khi mới đi được 16% intro, bài 12 đợi tới 62%.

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
