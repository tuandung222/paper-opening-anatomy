# LLMs Get Lost In Multi-Turn Conversation

[arXiv:2505.06120](https://arxiv.org/abs/2505.06120) · ICLR 2026, Outstanding Paper · LLM

**Đọc bài này để học:** cách mở đầu từ trải nghiệm ai cũng từng có, và cách chốt bằng ngôn ngữ đời thường.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    Large Language Models (LLMs) are conversational interfaces. As such, LLMs have the potential to assist their users not only when they can fully specify the task at hand, but also to help them define, explore, and refine what they need through multi-turn conversational exchange. Although analysis of LLM conversation logs has confirmed that underspecification occurs frequently in user instructions, LLM evaluation has predominantly focused on the single-turn, fully-specified instruction setting. In this work, we perform large-scale simulation experiments to compare LLM performance in single- and multi-turn settings. Our experiments confirm that all the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, with an average drop of 39% across six generation tasks. Analysis of 200,000+ simulated conversations decomposes the performance degradation into two components: a minor loss in aptitude and a significant increase in unreliability. We find that LLMs often make assumptions in early turns and prematurely attempt to generate final solutions, on which they overly rely. In simpler terms, we discover that *when LLMs take a wrong turn in a conversation, they get lost and do not recover*.

<div class="cau" markdown>

**A1** Sự thật hiển nhiên <small>7 từ</small>
{ .nhan #a1 }

> Large Language Models (LLMs) ==are conversational interfaces==.

Bảy từ, một sự thật không ai cãi. Nó cũng cài sẵn tiêu chuẩn: nếu là giao diện *trò chuyện* thì phải được đánh giá qua trò chuyện.

</div>

<div class="cau" markdown>

**A2** Hệ quả <small>37 từ</small>
{ .nhan #a2 }

> ==As such==, LLMs have the potential to assist their users ==not only when== they can fully specify the task at hand, ==but also== to help them define, explore, and refine what they need through multi-turn conversational exchange.

*As such* kéo hệ quả từ A1. Cấu trúc *not only when... but also* đưa ra hai kiểu người dùng: người biết rõ mình cần gì, và người chưa biết. Cả bài nói về kiểu thứ hai.

</div>

<div class="cau" markdown>

**A3** Khoảng trống <small>26 từ</small>
{ .nhan #a3 }

> ==Although== analysis of LLM conversation logs has confirmed that underspecification ==occurs frequently== in user instructions, LLM evaluation ==has predominantly focused on== the single-turn, fully-specified instruction setting.

*Although* đặt thực tế cạnh cách đánh giá. Khoảng trống hiện ra từ chính sự lệch nhau đó, không cần nói 'chưa ai nghiên cứu'.

<span class="mau">Mẫu</span> Although [phenomenon] is common in practice, evaluation has focused on [simpler setting].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Việc đã làm <small>17 từ</small>
{ .nhan #a4 }

> In this work, we perform large-scale simulation experiments ==to compare== LLM performance in single- and multi-turn settings.

Ngắn và thẳng: làm gì, để so sánh cái gì. Sau hai câu dài, đây là chỗ nghỉ.

</div>

<div class="cau" markdown>

**A5** Kết quả chính <small>32 từ</small>
{ .nhan #a5 }

> Our experiments ==confirm that all== the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, ==with an average drop of 39%== across six generation tasks.

*All* cho thấy không có ngoại lệ, *39%* cho thấy mức độ, *across six generation tasks* cho thấy phạm vi. Ba thông tin mà một kết quả tốt cần có.

</div>

<div class="cau" markdown>

**A6** Mổ xẻ kết quả <small>23 từ</small>
{ .nhan #a6 }

> Analysis of 200,000+ simulated conversations decomposes the performance degradation ==into two components:== ==a minor loss== in aptitude and ==a significant increase== in unreliability.

Không dừng ở 'giảm 39%' mà mổ xẻ tiếp. Cặp *a minor loss* và *a significant increase* cho biết ngay phần nào đáng lo.

<span class="mau">Mẫu</span> We decompose [the drop] into two components: a minor [A] and a significant [B].
{ .dongmau }

</div>

<div class="cau" markdown>

**A7** Nguyên nhân <small>22 từ</small>
{ .nhan #a7 }

> We find that LLMs ==often make assumptions== in early turns and ==prematurely== attempt to generate final solutions, on which they ==overly rely==.

Ba động từ tả hành vi như tả người: đoán vội, chốt vội, rồi bám vào điều mình đã nói. Người đọc nhận ra ngay lỗi này từ trải nghiệm của mình.

</div>

<div class="cau" markdown>

**A8** Nói lại cho dễ hiểu <small>22 từ</small>
{ .nhan #a8 }

> ==In simpler terms==, we discover that *when LLMs take a wrong turn in a conversation, ==they get lost and do not recover==*.

*In simpler terms* xin phép nói lại cho dễ hiểu. Câu in nghiêng dùng toàn từ thông dụng, và là câu người ta sẽ nhớ và trích lại.

<span class="mau">Mẫu</span> In simpler terms, when [X] happens, [plain consequence].
{ .dongmau }

</div>

**Nhịp:** mở bằng 7 từ, chốt bằng một câu đời thường được in nghiêng. Phần kỹ thuật nằm gọn ở giữa.

## Introduction, từng đoạn

--8<-- "04-lost-in-conversation.html"

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2505.06120v1#S1.p1.1) | LLM dùng để trò chuyện, người dùng hay nói thiếu, nhưng benchmark lại giả định nói đủ | Câu cuối là khoảng trống |
| [2 ↗](https://arxiv.org/html/2505.06120v1#S1.p2.1) | Benchmark nhiều lượt đã có, nhưng các lượt tách rời nhau | Chặn câu hỏi "đã có người làm rồi mà?" |
| [3 ↗](https://arxiv.org/html/2505.06120v1#S1.p3.1) | Cách làm: chia yêu cầu thành mảnh, mỗi lượt lộ một mảnh | Đã có công cụ |
| [4 ↗](https://arxiv.org/html/2505.06120v1#S1.p4.1) | Kết quả: từ 90% xuống 65%, ở mọi mô hình | Giảm vì đâu? |
| [5 ↗](https://arxiv.org/html/2505.06120v1#S1.p5.1) | Tách thành năng lực và độ ổn định, đặt tên hiện tượng | Vì sao xảy ra? |
| [6 ↗](https://arxiv.org/html/2505.06120v1#S1.p6.1) | Bốn nguyên nhân trong một câu | Có quan trọng không? |
| [7 ↗](https://arxiv.org/html/2505.06120v1#S1.p7.1) | Ý nghĩa với người dùng thật | Chuyển sang bố cục |
| [8 ↗](https://arxiv.org/html/2505.06120v1#S1.p8.1) | Giới thiệu các mục | Hết intro |

## Văn phong

**Chuyển thật nhanh từ mô hình sang người dùng.** [I1.1](https://arxiv.org/html/2505.06120v1#S1.p1.1) nói về LLM, nhưng [I1.2](https://arxiv.org/html/2505.06120v1#S1.p1.1) và [I1.3](https://arxiv.org/html/2505.06120v1#S1.p1.1) đã đi theo người đang trò chuyện: có lúc họ biết rõ mình cần gì, có lúc không. Người đọc thấy chính mình trước khi thấy thuật ngữ.

**Mỗi đoạn trả lời câu hỏi của đoạn trước.** Có vấn đề không? Đo thế nào? Kết quả ra sao? Vì đâu? Rồi sao nữa? Đọc riêng câu đầu các đoạn vẫn ra câu chuyện.

**Tên gọi là một hình ảnh.** *Lost in conversation* gợi cảnh đi lạc, và câu giải thích dùng tiếp hình ảnh đó: rẽ nhầm, lạc, không quay lại được.

**Giải thích thuật ngữ ngay khi dùng.** [I3.2](https://arxiv.org/html/2505.06120v1#S1.p3.1) vừa đưa ra *sharded instructions* vừa định nghĩa nó, không bắt người đọc chờ đến mục 3.

## Chỗ còn khó đọc

- Câu [I2.1](https://arxiv.org/html/2505.06120v1#S1.p2.1) dài 56 từ, dài nhất intro, lại nằm ở chỗ cần rõ nhất: phân biệt với công trình trước.
- Đoạn 8 giới thiệu bố cục dài khoảng 140 từ, hơn 20% intro. Có thể rút còn hai câu.
- Mức giảm được ghi là 39% ở abstract, 25 điểm ở intro và 35% ở hình 1 (bản arXiv). Người đọc kỹ sẽ khựng lại.

## Thử áp dụng

Viết câu cuối abstract như đang nói với một người bạn ngoài ngành:

> *Put simply, once [hệ thống] makes [lỗi nhỏ], it never recovers.*
