# Roll the dice & look before you leap: Going beyond the creative limits of next-token prediction

[arXiv:2504.15266](https://arxiv.org/abs/2504.15266) · ICML 2025, Outstanding Paper · LLM

<small>**Tác giả:** Vaishnavh Nagarajan, Chen Henry Wu, Charles Ding, Aditi Raghunathan<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

**Đọc bài này để học:** cách viết về một khái niệm mơ hồ (sáng tạo) mà vẫn chặt chẽ, và cách đón đầu phản biện.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    We design a suite of minimal algorithmic tasks that are a loose abstraction of open-ended real-world tasks. This allows us to cleanly and controllably quantify the creative limits of the present-day language model. Much like real-world tasks that require a creative, far-sighted leap of thought, our tasks require an implicit, open-ended stochastic planning step that either (a) discovers new connections in an abstract knowledge graph (like in wordplay, drawing analogies, or research) or (b) constructs new patterns (like in designing math problems or new proteins). In these tasks, we empirically and conceptually argue how next-token learning is myopic; multi-token approaches, namely teacherless training and diffusion models, comparatively excel in producing diverse and original output. Secondly, to elicit randomness without hurting coherence, we find that injecting noise at the input layer (dubbed seed-conditioning) works surprisingly as well as (and in some conditions, better than) temperature sampling from the output layer. Thus, our work offers a principled, minimal test-bed for analyzing open-ended creative skills, and offers new arguments for going beyond next-token learning and temperature sampling.

<div class="cau" markdown>

**A1** Đóng góp <small>17 từ</small>
{ .nhan #a1 }

> We design a suite of ==minimal== algorithmic tasks that are ==a loose abstraction of== open-ended real-world tasks.

Hai từ gánh cả bài: *minimal* (nhỏ có chủ ý) và *loose* (tự nhận chỉ là bản phác). Tác giả nói trước giới hạn, nên người phản biện khó bắt lỗi.

</div>

<div class="cau" markdown>

**A2** Để làm gì <small>16 từ</small>
{ .nhan #a2 }

> ==This allows us to== cleanly and controllably quantify the creative limits of the present-day language model.

*This allows us to* trả lời ngay 'làm bài toán nhỏ để làm gì'. *Cleanly and controllably* là điều mà bài toán thật không cho phép.

<span class="mau">Mẫu</span> We design [minimal tool], a loose abstraction of [real task]. This allows us to [measure precisely].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Mô tả bài toán <small>52 từ</small>
{ .nhan #a3 }

> ==Much like== real-world tasks that require a creative, far-sighted leap of thought, our tasks require an implicit, open-ended stochastic planning step that ==either (a)== discovers new connections in an abstract knowledge graph (like in wordplay, drawing analogies, or research) ==or (b)== constructs new patterns (like in designing math problems or new proteins).

52 từ, dài nhất trong 13 abstract. Người đọc bám được nhờ *either (a)... or (b)*, mỗi nhánh có ví dụ trong ngoặc. Nhưng đừng bắt chước độ dài: tách thành hai câu sẽ dễ hơn.

</div>

<div class="cau" markdown>

**A4** Kết quả 1 <small>29 từ</small>
{ .nhan #a4 }

> In these tasks, we empirically and conceptually argue how next-token learning ==is myopic;== multi-token approaches, namely teacherless training and diffusion models, ==comparatively excel== in producing diverse and original output.

Dấu chấm phẩy đặt hai phía cạnh nhau. *Myopic* (cận thị) là một từ thay cho cả lời giải thích: chỉ nhìn một token phía trước.

</div>

<div class="cau" markdown>

**A5** Kết quả 2 <small>35 từ</small>
{ .nhan #a5 }

> Secondly, ==to elicit randomness without hurting coherence==, we find that injecting noise at the input layer (==dubbed seed-conditioning==) works ==surprisingly as well as== (and in some conditions, better than) temperature sampling from the output layer.

*Without hurting coherence* nêu sẵn điều người đọc lo. Hai ngoặc đơn, một đặt tên, một nói thêm rằng đôi khi còn tốt hơn. *Secondly* hơi lạc lõng vì không có *First* đi trước.

<span class="mau">Mẫu</span> To [goal] without hurting [constraint], we find that [method] works as well as [standard].
{ .dongmau }

</div>

<div class="cau" markdown>

**A6** Ý nghĩa <small>25 từ</small>
{ .nhan #a6 }

> ==Thus, our work offers== a principled, minimal test-bed for analyzing open-ended creative skills, and offers new arguments for ==going beyond== next-token learning and temperature sampling.

*Thus* chốt lại hai thứ để lại cho người đọc: một công cụ thử nghiệm, và một lập luận.

</div>

**Nhịp:** hai câu gọn (17 và 16 từ) mở đường cho câu 52 từ, dài nhất trong mọi abstract ở đây. Nó đọc được nhờ đánh số và ví dụ, nhưng không nên bắt chước độ dài.

## Introduction, từng đoạn

--8<-- "07-roll-the-dice.html"

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2504.15266v4#S1.p1.1)** Có loại trí tuệ không nằm ở đúng sai. Ba ví dụ prompt <small>5 câu, 146 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>mở bằng một câu phủ định, 12 từ</span></li>
<li><b>2</b><span>điều còn thiếu là sáng tạo</span></li>
<li><b>3</b><span>ba ví dụ prompt</span></li>
<li><b>4</b><span>rút ra các tiêu chí</span></li>
<li><b>5</b><span>vì sao sắp trở nên quan trọng</span></li>
</ul>

Đi từ ý, sang ví dụ, rồi mới tới tiêu chí. Nếu nêu tiêu chí trước, người đọc phải tự đoán chúng áp vào đâu.

<span class="mau">Khung đoạn</span> Not all [X] is about [common criterion]. In [setting], what also matters is [other criterion]. For instance, consider [example 1], [example 2], or [example 3]. Such tasks require [criteria].
{ .dongmau }

<small>**Nối sang đoạn sau:** Cần một cú nhảy</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2504.15266v4#S1.p2.1)** Cú nhảy sáng tạo, rồi luận điểm nói thẳng <small>4 câu, 129 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>nhiều việc sáng tạo cần một cú nhảy ý tưởng</span></li>
<li><b>2</b><span><strong>luận điểm của cả bài</strong></span></li>
<li><b>3</b><span>sẽ trình bày bằng cách nào</span></li>
<li><b>4</b><span>sẽ chứng minh và chữa ra sao</span></li>
</ul>

Câu 2 nói thẳng *The thesis of this paper is that*. Ít bài dám viết vậy, nhưng người đọc rất biết ơn.

<small>**Nối sang đoạn sau:** Cú nhảy là gì?</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2504.15266v4#S1.p3.1)** Định nghĩa <small>3 câu, 83 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span><em>Concretely</em>: định nghĩa trong phạm vi bài này</span></li>
<li><b>2</b><span>nó ẩn trong văn bản</span></li>
<li><b>3</b><span>vài ví dụ</span></li>
</ul>

*For the scope of this paper* là cụm cứu mạng khi phải định nghĩa một từ quá rộng như *sáng tạo*.

<span class="mau">Khung đoạn</span> Concretely, for the scope of this paper, [term] refers to [narrow definition]. Typically, [property]. Examples include [A], [B], and [C].
{ .dongmau }

<small>**Nối sang đoạn sau:** Lẽ ra nên đo trên việc thật</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2504.15266v4#S1.p4.1)** Vì sao không đo trên việc thật <small>4 câu, 90 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p4.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span><em>Ideally</em>: nên nghiên cứu việc thật</span></li>
<li><b>2</b><span>đã có người làm</span></li>
<li><b>3</b><span>nhưng có hai trở ngại</span></li>
<li><b>4</b><span>nên kết luận dễ gây tranh cãi</span></li>
</ul>

Nói ra điều người phản biện sẽ nói, rồi cho thấy vì sao nó khó. Đến đoạn sau, bài toán nhỏ trở thành lựa chọn có lý.

<span class="mau">Khung đoạn</span> Ideally, one would study [real task]. Indeed, recent work does so. However, [obstacle 1], and [obstacle 2]. Conclusions therefore remain open to debate.
{ .dongmau }

<small>**Nối sang đoạn sau:** Đi hướng khác</small>

</div>

<div class="cau" markdown>

**[Đoạn 5 ↗](https://arxiv.org/html/2504.15266v4#S1.p5.1)** Bài toán tối giản <small>5 câu, 112 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đi hướng khác: bài toán nhỏ, đo được</span></li>
<li><b>2</b><span>có tiền lệ</span></li>
<li><b>3</b><span>đặt tên, 8 từ</span></li>
<li><b>4</b><span>mục tiêu</span></li>
<li><b>5</b><span>dùng nó để hỏi gì</span></li>
</ul>

Câu 1 nối thẳng đoạn trước bằng *In search of more definitive conclusions*. Câu 4 so với số học trong nghiên cứu suy luận, một phép loại suy ai trong ngành cũng hiểu.

<small>**Nối sang đoạn sau:** Cụ thể là gì?</small>

</div>

<div class="cau" markdown>

**[Đoạn 6 ↗](https://arxiv.org/html/2504.15266v4#S1.p6.1)** Đóng góp 1: hai loại sáng tạo, một thước đo <small>5 câu, 119 từ</small>
{ .nhan #i6 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p6.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đóng góp một: hai loại sáng tạo</span></li>
<li><b>2</b><span>loại một, có ví dụ</span></li>
<li><b>3</b><span>loại hai, có ví dụ</span></li>
<li><b>4</b><span>đo được những gì</span></li>
<li><b>5</b><span>đặt tên cho thước đo</span></li>
</ul>

Câu 2 và 3 cùng khuôn: *The first class... The second class...*, tên, nghĩa, ví dụ, hình.

<small>**Nối sang đoạn sau:** Đo ra gì?</small>

</div>

<div class="cau" markdown>

**[Đoạn 7-8 ↗](https://arxiv.org/html/2504.15266v4#S1.p7.1)** Hai giới hạn của cách làm hiện nay <small>10 câu, 205 từ</small>
{ .nhan #i7 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p7.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>Đoạn 7</b><span>báo có hai giới hạn, nêu giới hạn một và lý do</span></li>
<li><b>Đoạn 8</b><span><em>Next</em>: giới hạn hai, cách thay thế, kết quả bất ngờ, trực giác giải thích</span></li>
</ul>

Mỗi đoạn đi theo trình tự: phát hiện trước, lập luận *vì sao* theo ngay sau.

<small>**Nối sang đoạn sau:** Có ý nghĩa gì?</small>

</div>

<div class="cau" markdown>

**[Đoạn 9-10 ↗](https://arxiv.org/html/2504.15266v4#S1.p9.1)** Hai hướng đóng góp <small>9 câu, 220 từ</small>
{ .nhan #i9 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p9.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>Đoạn 9</b><span>góp thêm vào cuộc tranh luận nào, khác công trình trước ở đâu</span></li>
<li><b>Đoạn 10</b><span>mở ra hướng nghiên cứu gì</span></li>
</ul>

Đoạn 9 quá chi tiết cho intro: phải biết công trình được so sánh mới theo nổi.

<small>**Nối sang đoạn sau:** Tóm tắt</small>

</div>

<div class="cau" markdown>

**[Đoạn 11-14 ↗](https://arxiv.org/html/2504.15266v4#S1.I1.i1.p1.1)** Danh sách đóng góp <small>6 câu, 105 từ</small>
{ .nhan #i11 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.I1.i1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>Đoạn 11</b><span>bài toán</span></li>
<li><b>Đoạn 12</b><span>dự đoán nhiều token</span></li>
<li><b>Đoạn 13</b><span>lập luận mới</span></li>
<li><b>Đoạn 14</b><span>đưa nhiễu vào đầu vào</span></li>
</ul>

Lần thứ ba nói về cùng các đóng góp. Có thể bỏ mà không mất gì.

</div>

## Văn phong

**Ba ví dụ thuộc ba lĩnh vực.** Đề toán, kháng thể, phép so sánh trong vật lý. Người đọc ngành nào cũng có một ví dụ để bám, và thấy ngay khái niệm này rộng.

**Nói thẳng luận điểm.** Câu [I2.2](https://arxiv.org/html/2504.15266v4#S1.p2.1) bắt đầu bằng cách nói *luận điểm của bài này là*. Sau một mở đầu bay bổng, câu này đưa người đọc xuống đất.

**Tự nêu phản biện trước.** Đoạn 4 thừa nhận lý tưởng là nghiên cứu việc thật, rồi giải thích hai trở ngại: đánh giá chủ quan và khó biết có nguyên gốc không. Đến đoạn 5, bài toán đồ chơi trở thành lựa chọn hợp lý chứ không phải lối tắt.

**Câu mở đảo ngược kỳ vọng.** Câu đầu nói về điều mà trí tuệ *không chỉ là*. Mười hai từ, và người đọc muốn biết phần còn lại.

## Chỗ còn khó đọc

- Đoạn 9 so sánh kỹ với một công trình trước mà người mới chưa biết, có câu 51 từ. Phần này hợp với Related Work.
- Đóng góp được nói ba lần: đoạn 6-8, đoạn 9-10 và đoạn 11-14.
- 14 đoạn là dài. Có thể bỏ hẳn danh sách cuối.

## Thử áp dụng

Khi dùng bài toán đồ chơi, viết phần biện minh theo thứ tự: lý tưởng, trở ngại, lựa chọn.

> *Ideally, we would study [việc thật]. Doing so is hard because [trở ngại 1] and [trở ngại 2]. We therefore study [bài toán nhỏ], which keeps [tính chất cốt lõi] and lets us measure [đại lượng] exactly.*
