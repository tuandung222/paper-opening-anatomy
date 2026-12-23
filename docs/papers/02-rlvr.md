# Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?

[arXiv:2504.13837](https://arxiv.org/abs/2504.13837) · NeurIPS 2025, Best Paper Runner-up · LLM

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

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2504.13837v5#S1.p1.1) | Kể công bằng về RLVR và lý do người ta tin nó | Kết ở đỉnh kỳ vọng |
| [2 ↗](https://arxiv.org/html/2504.13837v5#S1.p2.1) | *However*, rồi câu hỏi nghiên cứu hai vế | Câu hỏi treo lại, chưa trả lời |
| [3 ↗](https://arxiv.org/html/2504.13837v5#S1.p3.1) | Vì sao thước đo cũ không trả lời được, vì sao cần pass@k | Đã có công cụ, giờ dùng nó |
| [4 ↗](https://arxiv.org/html/2504.13837v5#S1.p4.1) | Quy mô thí nghiệm, báo trước có phát hiện bất ngờ | Dấu hai chấm mở danh sách |
| [5-8 ↗](https://arxiv.org/html/2504.13837v5#S1.p5.1) | Bốn phát hiện, mỗi cái một đoạn | Câu đầu mỗi đoạn là một kết luận trọn vẹn |
| [9 ↗](https://arxiv.org/html/2504.13837v5#S1.p9.1) | Kết luận và điều cần làm tiếp | Khép bài |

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
