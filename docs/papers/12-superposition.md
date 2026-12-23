# Superposition Yields Robust Neural Scaling

[arXiv:2505.10465](https://arxiv.org/abs/2505.10465) · NeurIPS 2025, Best Paper Runner-up · ML

<small>**Tác giả:** Yizhou Liu, Ziming Liu, Jeff Gore<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

**Đọc bài này để học:** cách dùng hai trường hợp đối xứng để giải thích một ý trừu tượng.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    The success of today's large language models (LLMs) depends on the observation that larger models perform better. However, the origin of this neural scaling law, that loss decreases as a power law with model size, remains unclear. We propose that representation superposition, meaning that LLMs represent more features than they have dimensions, can be a key contributor to loss and cause neural scaling. Based on Anthropic's toy model, we use weight decay to control the degree of superposition, allowing us to systematically study how loss scales with model size. When superposition is weak, the loss follows a power law only if data feature frequencies are power-law distributed. In contrast, under strong superposition, the loss generically scales inversely with model dimension across a broad class of frequency distributions, due to geometric overlaps between representation vectors. We confirmed that open-sourced LLMs operate in the strong superposition regime and have loss scaling inversely with model dimension, and that the Chinchilla scaling laws are also consistent with this behavior. Our results identify representation superposition as a central driver of neural scaling laws, providing insights into questions like when neural scaling laws can be improved and when they will break down.

<div class="cau" markdown>

**A1** Quan sát <small>17 từ</small>
{ .nhan #a1 }

> The success of today's large language models (LLMs) ==depends on the observation that== larger models perform better.

*Depends on the observation* là cách nói khéo: cả ngành dựa vào một điều *quan sát được*, chưa phải điều đã hiểu.

</div>

<div class="cau" markdown>

**A2** Câu đố <small>20 từ</small>
{ .nhan #a2 }

> ==However, the origin of== this neural scaling law, that loss decreases as a power law with model size, ==remains unclear==.

*However* mở câu đố. Phần giải nghĩa nằm giữa hai dấu phẩy, nên người chưa biết *neural scaling law* vẫn theo được. *Remains unclear* rơi vào cuối câu.

<span class="mau">Mẫu</span> [Common practice] depends on [observation]. However, the origin of [observation] remains unclear.
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Giả thuyết <small>26 từ</small>
{ .nhan #a3 }

> ==We propose that== representation superposition, ==meaning that== LLMs represent more features than they have dimensions, ==can be a key contributor to== loss and cause neural scaling.

*Meaning that* giải nghĩa thuật ngữ khó ngay lập tức bằng lời thường. *Can be a key contributor* đúng liều cho một giả thuyết.

<span class="mau">Mẫu</span> We propose that [X], meaning that [plain definition], is a key contributor to [Y].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Công cụ <small>26 từ</small>
{ .nhan #a4 }

> Based on Anthropic's toy model, we use weight decay to control the degree of superposition, ==allowing us to systematically study== how loss scales with model size.

*Control* và *systematically* báo đây là thí nghiệm có kiểm soát, không phải nhìn số liệu rồi đoán.

</div>

<div class="cau" markdown>

**A5** Trường hợp yếu <small>18 từ</small>
{ .nhan #a5 }

> ==When superposition is weak==, the loss follows a power law ==only if== data feature frequencies are power-law distributed.

Khuôn *When X is weak, Y only if Z*. Hai chữ *only if* rất chặt: thiếu điều kiện là không có quy luật.

</div>

<div class="cau" markdown>

**A6** Trường hợp mạnh <small>27 từ</small>
{ .nhan #a6 }

> ==In contrast, under strong superposition==, the loss generically scales inversely with model dimension across a broad class of frequency distributions, ==due to== geometric overlaps between representation vectors.

*In contrast* và *under strong superposition* soi gương với A5. Người đọc đã có khuôn, chỉ cần điền phần khác. *Due to* cho luôn lý do.

<span class="mau">Mẫu</span> When [X] is weak, [Y] holds only if [condition]. In contrast, under strong [X], [Y] holds broadly.
{ .dongmau }

</div>

<div class="cau" markdown>

**A7** Kiểm tra ngoài đời <small>31 từ</small>
{ .nhan #a7 }

> ==We confirmed that== open-sourced LLMs operate in the strong superposition regime and have loss scaling inversely with model dimension, and that the Chinchilla scaling laws ==are also consistent with== this behavior.

Từ mô hình đồ chơi bước ra LLM thật. Câu này dùng *confirmed* ở quá khứ trong khi cả abstract ở hiện tại; viết *We confirm* sẽ nhất quán hơn.

</div>

<div class="cau" markdown>

**A8** Ý nghĩa <small>31 từ</small>
{ .nhan #a8 }

> Our results identify representation superposition ==as a central driver of== neural scaling laws, providing insights into questions like when neural scaling laws can be improved and ==when they will break down==.

*Central driver* mạnh hơn *key contributor* ở A3, vì giờ đã có bằng chứng. Mức khẳng định tăng theo mạch bài.

</div>

**Nhịp:** đi đúng trình tự của phương pháp khoa học: quan sát, câu hỏi, giả thuyết, thí nghiệm, kết quả, kiểm chứng. Ai quen nghiên cứu cũng đoán được câu tiếp theo sẽ nói gì.

## Introduction, từng đoạn

--8<-- "12-superposition.html"

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2505.10465v4#S1.p1.1)** Quy luật tỷ lệ và tầm quan trọng của nó <small>4 câu, 115 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.10465v4#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>mô hình lớn hơn thì tốt hơn</span></li>
<li><b>2</b><span>đúng ở nhiều việc</span></li>
<li><b>3</b><span>gọi đó là quy luật tỷ lệ</span></li>
<li><b>4</b><span>nó dẫn đường, và đặt ra câu hỏi vì sao</span></li>
</ul>

Hiện tượng trước, tên sau. Câu 4 dùng *not only... but also* để chuyển từ ích lợi sang câu hỏi.

<span class="mau">Khung đoạn</span> [Success] has been driven by the observation that [pattern]. This holds across [A], [B], and [C]. Known as [name], this pattern has not only shaped [practice] but also raised the question of why it emerges.
{ .dongmau }

<small>**Nối sang đoạn sau:** Vì sao một quy luật đơn giản lại xuất hiện?</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2505.10465v4#S1.p2.1)** Các lời giải thích đã có và điểm yếu chung <small>5 câu, 121 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.10465v4#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>quan trọng mà chưa rõ nguồn gốc</span></li>
<li><b>2</b><span>các lời giải thích đã có</span></li>
<li><b>3</b><span>chúng cần giả định gì</span></li>
<li><b>4</b><span>nên kết quả phụ thuộc vào dữ liệu</span></li>
<li><b>5</b><span><em>Moreover</em>: chưa rõ có đúng với LLM thật không</span></li>
</ul>

Không bác bỏ lời giải thích nào. Chỉ nêu *điều kiện* để chúng đúng, rồi nói mối liên hệ với LLM thật còn phải kiểm tra thêm.

<span class="mau">Khung đoạn</span> Various explanations have been proposed, including [A] and [B]. Many of them predict [X], provided that [assumption]. It remains unclear whether this holds for [real system].
{ .dongmau }

<small>**Nối sang đoạn sau:** Chúng có hợp với LLM không?</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2505.10465v4#S1.p3.1)** Điều bị bỏ qua: chỗ chứa có hạn. Kết bằng câu hỏi đóng khung <small>6 câu, 191 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.10465v4#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>điều bị bỏ qua: cách biểu diễn</span></li>
<li><b>2</b><span>LLM phải làm gì với token</span></li>
<li><b>3</b><span>phần nào của mạng lo việc biểu diễn</span></li>
<li><b>4</b><span>chỗ chứa có hạn, kèm con số</span></li>
<li><b>5</b><span>các bài trước ngầm giả định chồng chập yếu</span></li>
<li><b>6</b><span>dẫn vào câu hỏi đóng khung</span></li>
</ul>

Câu 4 làm ý trừu tượng thành cụ thể bằng hai con số. Nhưng câu 4 và 5 dài 43 và 45 từ, đúng chỗ cần dễ đọc nhất.

<small>**Nối sang đoạn sau:** Câu hỏi hiện ra riêng một khối</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2505.10465v4#S1.p5.1)** Mô hình đồ chơi, trường hợp yếu, trường hợp mạnh, LLM thật <small>10 câu, 194 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.10465v4#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1-3</b><span>mô hình đồ chơi</span></li>
<li><b>4-5</b><span>yếu nghĩa là gì, hình 1a</span></li>
<li><b>6</b><span>kết quả khi yếu</span></li>
<li><b>7</b><span>mạnh nghĩa là gì, hình 1c</span></li>
<li><b>8</b><span>kết quả khi mạnh</span></li>
<li><b>9</b><span>LLM thật cũng vậy, 10 từ</span></li>
<li><b>10</b><span>dẫn vào khung đóng góp</span></li>
</ul>

Hai trường hợp đi cùng một thứ tự: định nghĩa, hình, kết quả. Hiểu cách đọc trường hợp đầu là tự đọc được trường hợp sau.

<span class="mau">Khung đoạn</span> [Weak case] means that [definition] (Figure 1a). In this case, [result]. By contrast, [strong case] [definition] (Figure 1c). In this regime, [result]. Remarkably, [real systems] behave like the second case.
{ .dongmau }

<small>**Nối sang đoạn sau:** Khung kết quả chính</small>

</div>

<div class="cau" markdown>

**[Đoạn 5 ↗](https://arxiv.org/html/2505.10465v4#S1.p7.1)** Bố cục <small>5 câu, 60 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.10465v4#S1.p7.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1-5</b><span>từng mục nói gì</span></li>
</ul>

Bố cục chuẩn thì không cần đoạn này.

</div>

## Văn phong

**Hai trường hợp soi gương.** Rõ nhất ở A5 và A6: *When superposition is weak*, rồi *In contrast, under strong superposition*, cùng nói loss phụ thuộc vào gì. Intro lặp lại cặp này ở [I4.4](https://arxiv.org/html/2505.10465v4#S1.p5.1) và [I4.7](https://arxiv.org/html/2505.10465v4#S1.p5.1): yếu là chỉ giữ đặc trưng hay gặp, mạnh là giữ được nhiều hơn hẳn nhưng chồng lên nhau. Người đọc chỉ cần hiểu một trường hợp, trường hợp kia tự rõ.

**Con số làm ý trừu tượng thành cụ thể.** Đoạn 3 nói hơn năm mươi nghìn token phải nằm trong không gian vài nghìn chiều. Không cần công thức, ai cũng thấy là chật.

**Câu hỏi được đóng khung.** Sau đoạn 3 là câu hỏi nghiên cứu tách riêng khỏi văn xuôi, và sau đoạn 4 là khung kết quả chính. Đọc hai khung này là biết hỏi gì và tìm được gì.

**Câu 10 từ cho phát hiện đắt nhất.** Sau chuỗi câu dài về mô hình đồ chơi, [I4.9](https://arxiv.org/html/2505.10465v4#S1.p5.1) nói ngắn gọn rằng LLM thật cũng vậy.

## Chỗ còn khó đọc

- [I3.4](https://arxiv.org/html/2505.10465v4#S1.p3.1) và [I3.5](https://arxiv.org/html/2505.10465v4#S1.p3.1) dài 43 và 45 từ liền nhau, đúng chỗ người đọc cần hiểu khoảng trống.
- Đoạn 4 làm bốn việc: mô hình, trường hợp yếu, trường hợp mạnh, LLM. Nên tách đôi.
- Đoạn 5 giới thiệu bố cục cho một bài có cấu trúc chuẩn, có thể bỏ.

## Thử áp dụng

Giải thích một khái niệm khó bằng hai câu song song:

> *When X is weak, [điều xảy ra] only if [điều kiện]. When X is strong, [điều xảy ra] regardless of [điều kiện].*
