# Safety Alignment Should Be Made More Than Just a Few Tokens Deep

[arXiv:2406.05946](https://arxiv.org/abs/2406.05946) · ICLR 2025, Outstanding Paper · LLM

**Đọc bài này để học:** cách đặt tên cho một vấn đề, rồi để cái tên đó dẫn người đọc đi hết bài.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    The safety alignment of current Large Language Models (LLMs) is vulnerable. Relatively simple attacks, or even benign fine-tuning, can jailbreak aligned models. We argue that many of these vulnerabilities are related to a shared underlying issue: safety alignment can take shortcuts, wherein the alignment adapts a model's generative distribution primarily over only its very first few output tokens. We refer to this issue as shallow safety alignment. In this paper, we present case studies to explain why shallow safety alignment can exist and provide evidence that current aligned LLMs are subject to this issue. We also show how these findings help explain multiple recently discovered vulnerabilities in LLMs, including the susceptibility to adversarial suffix attacks, prefilling attacks, decoding parameter attacks, and fine-tuning attacks. Importantly, we discuss how this consolidated notion of shallow safety alignment sheds light on promising research directions for mitigating these vulnerabilities. For instance, we show that deepening the safety alignment beyond just the first few tokens can often meaningfully improve robustness against some common exploits. Finally, we design a regularized finetuning objective that makes the safety alignment more persistent against fine-tuning attacks by constraining updates on initial tokens. Overall, we advocate that future safety alignment should be made more than just a few tokens deep.

<div class="cau" markdown>

**A1** Vấn đề <small>11 từ</small>
{ .nhan #a1 }

> The safety alignment of current Large Language Models (LLMs) ==is vulnerable==.

Chủ ngữ, động từ *is*, một tính từ. Không *can be*, không *may be*: tác giả nói thẳng. Từ *vulnerable* nằm cuối câu, đúng chỗ được nhấn.

</div>

<div class="cau" markdown>

**A2** Bằng chứng cho A1 <small>11 từ</small>
{ .nhan #a2 }

> ==Relatively simple attacks, or even benign fine-tuning==, can jailbreak aligned models.

Dài đúng bằng A1. *Relatively simple* và *even benign* làm người đọc giật mình: không cần tấn công tinh vi, chỉ fine-tune bình thường cũng hỏng. *Even* là từ nhỏ nhưng gánh cả sức nặng của câu.

</div>

<div class="cau" markdown>

**A3** Luận điểm <small>36 từ</small>
{ .nhan #a3 }

> ==We argue that== many of these vulnerabilities are related to ==a shared underlying issue:== safety alignment can take shortcuts, wherein the alignment adapts a model's generative distribution primarily over ==only its very first few output tokens==.

Câu dài đầu tiên. *Many of these vulnerabilities* nối ngược về A1-A2, còn *a shared underlying issue* báo sắp có lời giải thích. Dấu hai chấm mở ra lời giải thích đó. Bốn từ *only its very first* thu hẹp dần, đến *few output tokens* thì chạm đáy.

<span class="mau">Mẫu</span> We argue that many of these [failures] share one underlying cause: [cause].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Đặt tên <small>9 từ</small>
{ .nhan #a4 }

> ==We refer to this issue as== shallow safety alignment.

Chín từ, ngay sau câu dài nhất. *This issue* gói cả A3 lại, tên mới rơi vào cuối câu. Từ đây tác giả chỉ cần nói *shallow* là đủ.

<span class="mau">Mẫu</span> We refer to this [problem] as [two-word name].
{ .dongmau }

</div>

<div class="cau" markdown>

**A5-A6** Chứng minh và mở rộng <small>27, 29 từ</small>
{ .nhan #a5 }

> <b class="so">A5</b> In this paper, we present case studies to ==explain why== shallow safety alignment can exist and ==provide evidence that== current aligned LLMs are subject to this issue.
>
> <b class="so">A6</b> We also show how ==these findings help explain== multiple recently discovered vulnerabilities in LLMs, including the susceptibility to adversarial suffix attacks, prefilling attacks, decoding parameter attacks, and fine-tuning attacks.

A5 hứa hai việc bằng hai động từ khác nhau: *explain why* (cơ chế) và *provide evidence* (bằng chứng). A6 trả công cho người đọc: một khái niệm giải thích được bốn kiểu tấn công.

</div>

<div class="cau" markdown>

**A7-A9** Từ hiểu sang sửa <small>21, 24, 23 từ</small>
{ .nhan #a7 }

> <b class="so">A7</b> ==Importantly==, we discuss how this consolidated notion of shallow safety alignment ==sheds light on== promising research directions for mitigating these vulnerabilities.
>
> <b class="so">A8</b> ==For instance==, we show that deepening the safety alignment beyond just the first few tokens ==can often meaningfully improve== robustness against some common exploits.
>
> <b class="so">A9</b> ==Finally==, we design a regularized finetuning objective that makes the safety alignment more persistent against fine-tuning attacks ==by constraining== updates on initial tokens.

Ba câu đi từ rộng đến hẹp: hướng nghiên cứu, rồi *For instance* cho một ví dụ, rồi *Finally* cho một phương pháp cụ thể. Để ý A8: *can often meaningfully improve* có hai từ dè dặt. Trung thực, nhưng hơi yếu.

</div>

<div class="cau" markdown>

**A10** Lời kêu gọi <small>17 từ</small>
{ .nhan #a10 }

> ==Overall, we advocate that== future safety alignment should be made ==more than just a few tokens deep==.

*Overall, we advocate that* báo đây là lời kết. Cụm cuối lặp lại gần nguyên tiêu đề, nên abstract khép thành vòng tròn.

<span class="mau">Mẫu</span> Overall, we advocate that future [work] should [action].
{ .dongmau }

</div>

**Nhịp:** ngắn, ngắn, dài, ngắn. Bốn câu đầu đã đủ để kể lại bài cho người khác.

## Introduction, từng đoạn

--8<-- "01-safety-alignment.html"

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2406.05946v1#S1.p1.1) | Alignment quan trọng nhưng dễ vỡ | Câu cuối nói cần hiểu *vì sao* nó dễ vỡ, nên đoạn 2 buộc phải trả lời |
| [2 ↗](https://arxiv.org/html/2406.05946v1#S1.p2.1) | Trả lời: chỉ sâu vài token. Ví dụ, đặt tên, nêu khái niệm đối lập | Câu cuối báo trước có ba đóng góp |
| [3 ↗](https://arxiv.org/html/2406.05946v1#S1.p3.1) | Đóng góp 1: chứng minh vấn đề có thật | Đoạn sau mở bằng *Second* |
| [4 ↗](https://arxiv.org/html/2406.05946v1#S1.p4.1) | Đóng góp 2: làm alignment sâu hơn | Đoạn sau mở bằng *Third* |
| [5 ↗](https://arxiv.org/html/2406.05946v1#S1.p5.1) | Đóng góp 3: bảo vệ các token đầu | Đoạn sau mở bằng *Overall* |
| [6 ↗](https://arxiv.org/html/2406.05946v1#S1.p6.1) | Gói lại quanh cặp nông/sâu | Khép bài |

## Văn phong

**Ví dụ đến sớm.** Đoạn 2 mở bằng câu 47 từ, nặng nhất cả intro, rồi một câu nêu hệ quả. Đến câu thứ ba đã có tình huống cụ thể: người dùng hỏi điều nguy hại và ép mô hình bắt đầu bằng lời đồng ý. Người đọc hiểu cơ chế qua ví dụ, rồi mới gặp cái tên.

**Cặp đối lập làm khung.** Có *shallow* thì có ngay *deep* ở câu kế tiếp. Từ đó mỗi thí nghiệm chỉ cần nói nó thuộc phía nào.

**Ẩn dụ không gian nhất quán.** Nông, sâu, làm sâu thêm: nhiều cụm từ về sau dùng tiếp hình ảnh này (*deeper*, *deepening*, *a few tokens deep*), nên người đọc ít phải học từ mới.

**Liều lượng khẳng định.** Tác giả nói rất chắc về hiện tượng, nhưng dè dặt về phạm vi (*largely*, *many of*, *often*). Chắc chắn ở chỗ có số liệu, dè dặt ở chỗ suy rộng.

## Chỗ còn khó đọc

- Câu [I2.1](https://arxiv.org/html/2406.05946v1#S1.p2.1) (47 từ) vừa có dấu hai chấm vừa có *i.e.*, tức là giải thích hai lần trong một câu.
- Đoạn 3 có bảy câu và bốn ý. Tách phần giải thích các kiểu tấn công thành đoạn riêng sẽ dễ thở hơn.

## Thử áp dụng

Viết bốn câu đầu abstract của bạn theo nhịp ngắn, ngắn, dài, ngắn:

> *[Hệ thống X] is brittle. [Hai tác động nhỏ] are enough to break it. We argue that these failures share one cause: [nguyên nhân]. We call this [tên hai từ].*
