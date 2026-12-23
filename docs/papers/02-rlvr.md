# Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?

[arXiv:2504.13837](https://arxiv.org/abs/2504.13837) · NeurIPS 2025, Best Paper Runner-up · LLM

<small>**Tác giả:** Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Yang Yue, Shiji Song, Gao Huang<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

**Đọc bài này để học:** cách phản biện một niềm tin phổ biến mà không làm người đọc phòng thủ.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    Reinforcement Learning with Verifiable Rewards (RLVR) has recently demonstrated notable success in enhancing the reasoning performance of large language models (LLMs), particularly on mathematics and programming tasks. Similar to how traditional RL helps agents explore and learn new strategies, RLVR is believed to enable LLMs to continuously self-improve, thus acquiring novel reasoning abilities beyond those of the corresponding base models. In this study we critically examine the current state of RLVR by systematically probing the reasoning capability boundaries of RLVR-trained LLMs across various model families, RL algorithms, and math, coding, and visual reasoning benchmarks, using pass@k at large k values as the evaluation metric. Surprisingly, we find that the current training setup does not elicit fundamentally new reasoning patterns. While RLVR-trained models outperform their base models at small k (e.g., k = 1), the base models achieve a higher pass@k score when k is large. Coverage and perplexity analyses show that the observed reasoning abilities originate from and are bounded by the base model. Treating the base model as an upper bound, our quantitative analysis shows that six popular RLVR algorithms perform similarly and remain far from optimal in leveraging the potential of the base model. By contrast, we find that distillation can introduce new reasoning patterns from the teacher and genuinely expand the model's reasoning capabilities. Overall, our findings suggest that current RLVR methods have not yet realized the potential of RL to elicit truly novel reasoning abilities in LLMs. This highlights the need for improved RL paradigms, such as continual scaling and multi-turn agent-environment interaction, to unlock this potential.

<div class="cau" markdown>

**A1** Thừa nhận thành công <small>27 từ</small>
{ .nhan #a1 }

> Reinforcement Learning with Verifiable Rewards (RLVR) ==has recently demonstrated notable success in== enhancing the reasoning performance of large language models (LLMs), particularly on mathematics and programming tasks.

*Demonstrated notable success* là lời khen thật, không mỉa mai. Bài phản biện mở bằng lời khen thì người ủng hộ phương pháp này mới chịu đọc tiếp.

</div>

<div class="cau" markdown>

**A2** Nêu niềm tin <small>33 từ</small>
{ .nhan #a2 }

> ==Similar to how== traditional RL helps agents explore and learn new strategies, RLVR ==is believed to== enable LLMs to continuously self-improve, thus acquiring novel reasoning abilities beyond those of the corresponding base models.

Từ khóa là *is believed to*. Tác giả thuật lại niềm tin mà không nhận nó là của mình. *Similar to how traditional RL...* còn cho thấy niềm tin đó có lý.

<span class="mau">Mẫu</span> [X] is believed to [do Y], thus [benefit].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Cách kiểm tra <small>44 từ</small>
{ .nhan #a3 }

> In this study ==we critically examine== the current state of RLVR by ==systematically probing== the reasoning capability boundaries of RLVR-trained LLMs ==across various== model families, RL algorithms, and math, coding, and visual reasoning benchmarks, using pass@k at large k values as the evaluation metric.

Câu dài nhất, vì phải kể hết phạm vi: họ mô hình, thuật toán, loại bài toán, thước đo. Người đọc chưa biết kết quả nhưng đã biết thí nghiệm đủ rộng. *Critically examine* báo trước đây là bài phản biện.

</div>

<div class="cau" markdown>

**A4** Cú lật <small>15 từ</small>
{ .nhan #a4 }

> ==Surprisingly, we find that== the current training setup ==does not elicit fundamentally new== reasoning patterns.

Mười lăm từ, ngắn nhất abstract. *Current training setup* giới hạn đối tượng bị phê bình, còn *fundamentally* giới hạn mức độ. Câu mạnh mà vẫn khó bắt bẻ.

<span class="mau">Mẫu</span> Surprisingly, we find that [X] does not [expected effect].
{ .dongmau }

</div>

<div class="cau" markdown>

**A5** Bằng chứng chính <small>26 từ</small>
{ .nhan #a5 }

> ==While== RLVR-trained models outperform their base models ==at small k== (e.g., k = 1), the base models achieve a higher pass@k score ==when k is large==.

Hai vế soi gương: cùng chủ thể, cùng thước đo, chỉ đổi điều kiện từ k nhỏ sang k lớn. *While* đứng đầu câu báo ngay rằng sẽ có hai vế.

<span class="mau">Mẫu</span> While [A] outperforms [B] at [condition 1], [B] wins when [condition 2].
{ .dongmau }

</div>

<div class="cau" markdown>

**A6-A7** Hai bằng chứng phụ <small>19, 32 từ</small>
{ .nhan #a6 }

> <b class="so">A6</b> Coverage and perplexity analyses show that the observed reasoning abilities ==originate from and are bounded by== the base model.
>
> <b class="so">A7</b> ==Treating the base model as an upper bound==, our quantitative analysis shows that six popular RLVR algorithms perform similarly and remain far from optimal in leveraging the potential of the base model.

Mỗi câu một phép phân tích. A6 ghép hai động từ *originate from* và *are bounded by*: một nói nguồn gốc, một nói giới hạn. A7 mở bằng cách đọc số liệu (*Treating... as an upper bound*) rồi mới cho kết quả.

</div>

<div class="cau" markdown>

**A8** Điểm đối chiếu <small>21 từ</small>
{ .nhan #a8 }

> ==By contrast==, we find that distillation can introduce new reasoning patterns from the teacher and ==genuinely expand== the model's reasoning capabilities.

*By contrast* mở ra điểm sáng. Nhờ câu này, kết luận không phải là 'chẳng cách nào có tác dụng', mà là 'cách này không, cách kia thì có'.

</div>

<div class="cau" markdown>

**A9-A10** Ý nghĩa và hướng đi <small>24, 20 từ</small>
{ .nhan #a9 }

> <b class="so">A9</b> ==Overall, our findings suggest that current== RLVR methods ==have not yet== realized the potential of RL to elicit truly novel reasoning abilities in LLMs.
>
> <b class="so">A10</b> ==This highlights the need for== improved RL paradigms, such as continual scaling and multi-turn agent-environment interaction, to unlock this potential.

*Have not yet realized* khác hẳn *cannot*: cửa vẫn mở. A10 dùng *This highlights the need for* để biến lời phê bình thành việc cần làm.

<span class="mau">Mẫu</span> This highlights the need for [direction], such as [example].
{ .dongmau }

</div>

**Nhịp:** câu dài nhất (44 từ) đứng ngay trước câu ngắn nhất (15 từ). Độ chênh này khiến phát hiện chính bật lên.

## Introduction, từng đoạn

--8<-- "02-rlvr.html"

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2504.13837v5#S1.p1.1)** Kể công bằng về RLVR và lý do người ta tin nó <small>8 câu, 202 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>mô hình suy luận đang tiến nhanh</span></li>
<li><b>2</b><span>động lực chính là RLVR</span></li>
<li><b>3-4</b><span>RLVR hoạt động ra sao</span></li>
<li><b>5</b><span>vì sao được ưa chuộng</span></li>
<li><b>6</b><span>RL truyền thống từng tự tìm ra chiến lược mới</span></li>
<li><b>7</b><span>nên nhiều người tin RLVR cũng vậy</span></li>
<li><b>8</b><span>kỳ vọng rất lớn</span></li>
</ul>

Câu 7 mở bằng *Inspired by this success*: niềm tin được trình bày như một suy luận có lý, không phải sự ngây thơ. Người đang tin sẽ thấy mình được hiểu đúng.

<span class="mau">Khung đoạn</span> [Recent success] has advanced [field]. The key driver is [X]. [X] works by [one-line mechanism]. In [related area], a similar idea led to [impressive result]. Inspired by this, it is widely believed that [X] also [belief].
{ .dongmau }

<small>**Nối sang đoạn sau:** Kết ở đỉnh kỳ vọng</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2504.13837v5#S1.p2.1)** *However*, rồi câu hỏi nghiên cứu hai vế <small>2 câu, 49 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span><em>However</em>: hiệu quả thật chưa được kiểm tra kỹ</span></li>
<li><b>2</b><span>câu hỏi nghiên cứu, có hai cửa</span></li>
</ul>

Chỉ hai câu. Đoạn ngắn sau đoạn tám câu khiến câu hỏi nổi hẳn lên. Từ *genuinely* đặt cạnh *simply* cho biết hai cửa khác nhau ở đâu.

<span class="mau">Khung đoạn</span> However, despite its success, [aspect] of [X] remains underexamined. This raises a question: does [X] genuinely [A], or does it merely [B]?
{ .dongmau }

<small>**Nối sang đoạn sau:** Câu hỏi treo lại, chưa trả lời</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2504.13837v5#S1.p3.1)** Vì sao thước đo cũ không trả lời được, vì sao cần pass@k <small>7 câu, 160 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>muốn trả lời thì phải đo gì</span></li>
<li><b>2</b><span>thước đo quen thuộc</span></li>
<li><b>3</b><span><em>However</em>: nó đánh giá thấp mô hình</span></li>
<li><b>4</b><span><em>To overcome</em>: chuyển sang pass@k</span></li>
<li><b>5</b><span>pass@k cho biết gì</span></li>
<li><b>6</b><span>lấy trung bình thì nghĩa là gì</span></li>
<li><b>7</b><span>vì sao phép thử này chặt</span></li>
</ul>

Đoạn này biện minh cho thước đo *trước khi* có kết quả. Nếu để sau, người đọc sẽ nghi tác giả chọn thước đo cho hợp ý mình.

<span class="mau">Khung đoạn</span> To answer this question, we must first measure [X]. Standard metrics [do Y]. However, they miss [Z]. To overcome this, we use [metric], which [plain meaning]. This tells us whether [question].
{ .dongmau }

<small>**Nối sang đoạn sau:** Đã có công cụ, giờ dùng nó</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2504.13837v5#S1.p4.1)** Quy mô thí nghiệm, báo trước có phát hiện bất ngờ <small>2 câu, 64 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p4.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>thí nghiệm rộng đến đâu</span></li>
<li><b>2</b><span>báo trước các phát hiện</span></li>
</ul>

Đoạn chuyển. Câu 2 hứa có bất ngờ, và bốn đoạn sau trả lời hứa đó.

<small>**Nối sang đoạn sau:** Dấu hai chấm mở danh sách</small>

</div>

<div class="cau" markdown>

**[Đoạn 5-8 ↗](https://arxiv.org/html/2504.13837v5#S1.p5.1)** Bốn phát hiện, mỗi cái một đoạn <small>18 câu, 384 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>Đoạn 5</b><span>kết luận, số liệu hai phía, diễn giải, rồi kiểm tra bằng tay</span></li>
<li><b>Đoạn 6</b><span>kết luận, phân tích phân bố, diễn giải</span></li>
<li><b>Đoạn 7</b><span>kết luận, định nghĩa thước đo, số liệu</span></li>
<li><b>Đoạn 8</b><span>kết luận, so với chưng cất, hệ quả</span></li>
</ul>

Bốn đoạn, một khuôn: câu đầu là **kết luận trọn vẹn**, sau đó mới đến bằng chứng và diễn giải. Người vội chỉ đọc bốn câu đầu là đủ.

<span class="mau">Khung đoạn</span> [Finding as a full sentence]. [Evidence, with its condition]. This suggests that [interpretation]. [Extra check] supports this.
{ .dongmau }

<small>**Nối sang đoạn sau:** Đoạn 9 mở bằng *In conclusion*</small>

</div>

<div class="cau" markdown>

**[Đoạn 9 ↗](https://arxiv.org/html/2504.13837v5#S1.p9.1)** Kết luận và điều cần làm tiếp <small>2 câu, 56 từ</small>
{ .nhan #i9 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p9.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>nhắc lại kết luận</span></li>
<li><b>2</b><span>còn cách mục tiêu bao xa, nên đi hướng nào</span></li>
</ul>

Câu 2 liệt kê bốn hướng đi. Bài phản biện nhờ vậy kết bằng việc cần làm, không kết bằng lời chê.

</div>

## Văn phong

**Dựng lên cho vững rồi mới lật.** Đoạn 1 dành năm câu kể RLVR là gì và vì sao thành công, rồi ba câu ([I1.6](https://arxiv.org/html/2504.13837v5#S1.p1.1)-[I1.8](https://arxiv.org/html/2504.13837v5#S1.p1.1)) trình bày niềm tin ở dạng mạnh nhất, bắt đầu từ Atari và Go. Người đang tin sẽ gật đầu, nên khi gặp *However* họ tò mò chứ không khó chịu.

**Câu hỏi có hai lựa chọn rõ ràng.** Câu [I2.2](https://arxiv.org/html/2504.13837v5#S1.p2.1) đặt hai khả năng cạnh nhau: học được điều mới, hay chỉ dùng lại thứ sẵn có. Câu hỏi có hai cửa rõ ràng dễ khiến người đọc đoán thử, và muốn biết đáp án.

**Đoạn 3 là một chuỗi móc xích.** Muốn trả lời thì phải đo ranh giới → cách đo quen thuộc chỉ đo trung bình → như vậy dễ đánh giá thấp → để khắc phục, dùng pass@k → nghĩa là gì → vì sao chặt chẽ. Mỗi câu xử lý đúng điều câu trước để lại.

**Phát hiện viết thành câu, không viết thành nhãn.** Người đọc lướt chỉ cần đọc bốn câu đầu của đoạn 5-8 là nắm đủ kết quả.

## Chỗ còn khó đọc

- Một ý được gọi bằng nhiều tên: *capacity*, *boundary*, *coverage*, *scope*, *potential*. Người mới dễ tưởng là các khái niệm khác nhau.
- Câu [I9.1](https://arxiv.org/html/2504.13837v5#S1.p9.1) lặp lại đoạn 5-8, còn [I9.2](https://arxiv.org/html/2504.13837v5#S1.p9.1) gần trùng với A10. Đoạn kết thêm được ít điều mới.

## Thử áp dụng

Với bài phản biện, viết đủ ba bước rồi mới nêu kết quả:

> *[Phương pháp X] has driven [thành công thật]. It is widely believed that [niềm tin, viết ở dạng mạnh nhất]. Yet it remains unclear whether X does [khả năng 1] or merely [khả năng 2].*
