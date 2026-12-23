# LLMs Get Lost In Multi-Turn Conversation

[arXiv:2505.06120](https://arxiv.org/abs/2505.06120) · ICLR 2026, Outstanding Paper · LLM

<small>**Tác giả:** Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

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

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2505.06120v1#S1.p1.1)** LLM dùng để trò chuyện, người dùng hay nói thiếu, nhưng benchmark lại giả định nói đủ <small>4 câu, 96 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>LLM là giao diện trò chuyện</span></li>
<li><b>2</b><span>giúp được cả người chưa biết rõ mình cần gì</span></li>
<li><b>3</b><span>họ thường bắt đầu bằng yêu cầu còn thiếu</span></li>
<li><b>4</b><span><em>Though</em>: thực tế như vậy, nhưng đánh giá lại dùng yêu cầu đầy đủ</span></li>
</ul>

Đi từ cái ai cũng thấy (câu 1-3) tới sự lệch nhau (câu 4). Khoảng trống không được tuyên bố, nó tự hiện ra.

<span class="mau">Khung đoạn</span> [X] is used for [real use]. In practice, users often [messy behavior]. Though this is common, [X] is typically evaluated in [clean setting].
{ .dongmau }

<small>**Nối sang đoạn sau:** Câu cuối là khoảng trống</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2505.06120v1#S1.p2.1)** Benchmark nhiều lượt đã có, nhưng các lượt tách rời nhau <small>2 câu, 72 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đã có người đánh giá nhiều lượt, nhưng các lượt tách rời nhau</span></li>
<li><b>2</b><span>vì sao như thế là chưa đủ</span></li>
</ul>

Đoạn trả lời câu "đã có người làm rồi mà?". Tác giả thừa nhận công trình trước, đặt tên cho điểm chung của chúng (*episodic*), rồi nói điểm đó bỏ sót gì. Tiếc là câu 1 dài tới 56 từ.

<span class="mau">Khung đoạn</span> A growing body of work studies [X]. However, most of it treats [X] as [simplification]. This misses [what matters in practice].
{ .dongmau }

<small>**Nối sang đoạn sau:** Chặn câu hỏi "đã có người làm rồi mà?"</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2505.06120v1#S1.p3.1)** Cách làm: chia yêu cầu thành mảnh, mỗi lượt lộ một mảnh <small>3 câu, 88 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>lấp khoảng trống bằng công cụ gì</span></li>
<li><b>2</b><span>bước một: chia nhỏ yêu cầu</span></li>
<li><b>3</b><span>bước hai: mỗi lượt chỉ lộ một mảnh</span></li>
</ul>

Mỗi thuật ngữ mới có định nghĩa ngay trong câu. Đọc xong đoạn này là hình dung được thí nghiệm, chưa cần tới mục 3.

<small>**Nối sang đoạn sau:** Đã có công cụ</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2505.06120v1#S1.p4.1)** Kết quả: từ 90% xuống 65%, ở mọi mô hình <small>2 câu, 69 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p4.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>con số chính, có mốc so sánh</span></li>
<li><b>2</b><span><em>Notably</em>: đúng cả khi chỉ có hai lượt, ở mọi mô hình</span></li>
</ul>

Câu 1 cho mức độ, câu 2 cho độ phủ. Hai câu trả lời hai nghi ngờ khác nhau: có nhiều không, và có phải chỉ vài mô hình không.

<span class="mau">Khung đoạn</span> [Systems] in [setting] achieve [number], a [difference] drop from [baseline]. Notably, this holds even in [mild case], and across all [systems] we test.
{ .dongmau }

<small>**Nối sang đoạn sau:** Giảm vì đâu?</small>

</div>

<div class="cau" markdown>

**[Đoạn 5 ↗](https://arxiv.org/html/2505.06120v1#S1.p5.1)** Tách thành năng lực và độ ổn định, đặt tên hiện tượng <small>4 câu, 80 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>tách mức giảm thành hai phần</span></li>
<li><b>2</b><span>ở một lượt, hai phần đi cùng nhau</span></li>
<li><b>3</b><span>ở nhiều lượt thì không</span></li>
<li><b>4</b><span>đặt tên hiện tượng và giải nghĩa</span></li>
</ul>

Câu 2 dựng một quy luật, câu 3 phá nó. Nhờ có câu 2, người đọc mới thấy câu 3 là lạ.

<small>**Nối sang đoạn sau:** Vì sao xảy ra?</small>

</div>

<div class="cau" markdown>

**[Đoạn 6 ↗](https://arxiv.org/html/2505.06120v1#S1.p6.1)** Bốn nguyên nhân trong một câu <small>1 câu, 46 từ</small>
{ .nhan #i6 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p6.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>bốn cách giải thích, đánh số trong một câu</span></li>
</ul>

46 từ nhưng vẫn đọc được nhờ (1)-(4) và bốn cụm cùng khuôn động từ.

<small>**Nối sang đoạn sau:** Có quan trọng không?</small>

</div>

<div class="cau" markdown>

**[Đoạn 7 ↗](https://arxiv.org/html/2505.06120v1#S1.p7.1)** Ý nghĩa với người dùng thật <small>2 câu, 55 từ</small>
{ .nhan #i7 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p7.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>khoảng cách giữa cách dùng và cách đánh giá</span></li>
<li><b>2</b><span>hậu quả với người dùng mới</span></li>
</ul>

Quay lại đúng người dùng ở đoạn 1. Vòng tròn khép lại trước khi vào phần bố cục.

<small>**Nối sang đoạn sau:** Chuyển sang bố cục</small>

</div>

<div class="cau" markdown>

**[Đoạn 8 ↗](https://arxiv.org/html/2505.06120v1#S1.p8.1)** Giới thiệu các mục <small>6 câu, 141 từ</small>
{ .nhan #i8 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p8.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1-5</b><span>từng mục nói gì</span></li>
<li><b>6</b><span>lời kêu gọi</span></li>
</ul>

Phần dễ bỏ nhất. Câu 6 có ý hay nhưng bị chôn sau năm câu mục lục.

</div>

## Văn phong

**Chuyển thật nhanh từ mô hình sang người dùng.** [I1.1](https://arxiv.org/html/2505.06120v1#S1.p1.1) nói về LLM, nhưng [I1.2](https://arxiv.org/html/2505.06120v1#S1.p1.1) và [I1.3](https://arxiv.org/html/2505.06120v1#S1.p1.1) đã đi theo người đang trò chuyện: có lúc họ biết rõ mình cần gì, có lúc không. Người đọc thấy chính mình trước khi thấy thuật ngữ.

**Mỗi đoạn trả lời câu hỏi của đoạn trước.** Có vấn đề không? Đo thế nào? Kết quả ra sao? Vì đâu? Rồi sao nữa? Đọc riêng câu đầu các đoạn vẫn ra câu chuyện.

**Tên gọi là một hình ảnh.** *Lost in conversation* gợi cảnh đi lạc, và câu giải thích dùng tiếp hình ảnh đó: rẽ nhầm, lạc, không quay lại được.

**Giải thích thuật ngữ ngay khi dùng.** [I3.2](https://arxiv.org/html/2505.06120v1#S1.p3.1) vừa đưa ra *sharded instructions* vừa định nghĩa nó, không bắt người đọc chờ đến mục 3.

## Chỗ còn khó đọc

- Câu [I2.1](https://arxiv.org/html/2505.06120v1#S1.p2.1) dài 56 từ, dài nhất intro, lại nằm ở chỗ cần rõ nhất: phân biệt với công trình trước.
- Đoạn 8 giới thiệu bố cục dài khoảng 140 từ, hơn 20% intro. Có thể rút còn hai câu.
- Mức giảm được ghi là 39% ở abstract, 25 điểm ở intro và 35% ở hình 1 (bản arXiv). Có thể mỗi chỗ tính một kiểu, nhưng người đọc kỹ sẽ khựng lại.

## Thử áp dụng

Viết câu cuối abstract như đang nói với một người bạn ngoài ngành:

> *Put simply, once [hệ thống] makes [lỗi nhỏ], it never recovers.*
