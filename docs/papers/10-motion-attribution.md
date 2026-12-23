# Motion Attribution for Video Generation

[arXiv:2601.08828](https://arxiv.org/abs/2601.08828) · ICML 2026, Honorable Mention · CV

<small>**Tác giả:** Xindi Wu, Despoina Paschalidou, Jun Gao, Antonio Torralba, Laura Leal-Taixé, Olga Russakovsky, Sanja Fidler, Jonathan Lorraine<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

**Đọc bài này để học:** khuôn intro rõ ràng nhất trong bộ này, dễ dùng lại cho bài đề xuất phương pháp.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    Despite the rapid progress of video generation models, the role of data in influencing motion is poorly understood. We present Motive (MOTIon attribution for Video gEneration), a motion-centric, gradient-based data attribution framework that scales to modern, large, high-quality video datasets and models. We use this to study which fine-tuning clips improve or degrade temporal dynamics. Motive isolates temporal dynamics from static appearance via motion-weighted loss masks, yielding efficient and scalable motion-specific influence computation. On text-to-video models, Motive identifies clips that strongly affect motion and guides data curation that improves temporal consistency and physical plausibility. With Motive-selected high-influence data, our method improves both motion smoothness and dynamic degree on VBench, achieving a 74.1% human preference win rate compared with the pretrained base model. To our knowledge, this is the first framework to attribute motion rather than visual appearance in video generative models and to use it to curate fine-tuning data.

<div class="cau" markdown>

**A1** Khoảng trống <small>18 từ</small>
{ .nhan #a1 }

> ==Despite the rapid progress of== video generation models, the role of data in influencing motion ==is poorly understood==.

*Despite* cho phép khen và chê trong cùng một câu. *Poorly understood* đứng cuối câu, nên khoảng trống là điều người đọc nhớ.

<span class="mau">Mẫu</span> Despite rapid progress in [field], the role of [factor] is poorly understood.
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Phương pháp <small>24 từ</small>
{ .nhan #a2 }

> ==We present Motive== (MOTIon attribution for Video gEneration), a motion-centric, gradient-based data attribution framework ==that scales to== modern, large, high-quality video datasets and models.

Tên và cách ghép tên, loại phương pháp, quy mô. *Scales to* trả lời trước câu hỏi 'chạy được trên mô hình lớn không?'. Nhiều tính từ xếp hàng trước *framework* và *datasets* làm câu hơi nặng.

</div>

<div class="cau" markdown>

**A3** Dùng để làm gì <small>13 từ</small>
{ .nhan #a3 }

> ==We use this to study which== fine-tuning clips improve or degrade temporal dynamics.

Mười ba từ, ngắn nhất abstract, ngay sau câu nhiều thuật ngữ nhất. *Improve or degrade* cho thấy phương pháp chỉ ra cả dữ liệu tốt lẫn dữ liệu hại.

</div>

<div class="cau" markdown>

**A4** Cách hoạt động <small>18 từ</small>
{ .nhan #a4 }

> Motive ==isolates temporal dynamics from static appearance== via motion-weighted loss masks, yielding efficient and scalable ==motion-specific influence computation==.

*Isolates X from Y via Z* là khuôn gọn để nói cơ chế. Phần đuôi *motion-specific influence computation* dồn ba từ chuyên môn vào một cụm; viết *computes how each clip influences motion* sẽ dễ hơn.

</div>

<div class="cau" markdown>

**A5** Tác dụng <small>21 từ</small>
{ .nhan #a5 }

> On text-to-video models, Motive ==identifies clips that strongly affect motion== and ==guides data curation== that improves temporal consistency and physical plausibility.

Hai động từ nối tiếp: *identifies* (tìm ra) rồi *guides* (dùng để chọn). Từ phân tích đi tới hành động.

</div>

<div class="cau" markdown>

**A6** Con số <small>28 từ</small>
{ .nhan #a6 }

> With Motive-selected high-influence data, our method improves both motion smoothness and dynamic degree on VBench, achieving a ==74.1%== human preference win rate ==compared with the pretrained base model==.

Con số có đủ mốc: hơn *mô hình gốc*, đo bằng *người chấm*. Thiếu một trong hai thì 74,1% không có nghĩa.

</div>

<div class="cau" markdown>

**A7** Tính mới <small>27 từ</small>
{ .nhan #a7 }

> ==To our knowledge, this is the first== framework to attribute motion ==rather than== visual appearance in video generative models and to use it to curate fine-tuning data.

*To our knowledge* chừa đường lui cho chữ *first*. *Rather than visual appearance* nói rõ đầu tiên ở điểm nào, nên khẳng định hẹp mà chắc.

<span class="mau">Mẫu</span> To our knowledge, this is the first [framework] to [do X] rather than [do Y].
{ .dongmau }

</div>

**Nhịp:** câu nhiều thuật ngữ (A2) đi trước câu đơn giản (A3). Người đọc được nghỉ trước khi vào cơ chế.

## Introduction, từng đoạn

--8<-- "10-motion-attribution.html"

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2601.08828v2#S1.p1.1)** Chuyển động là linh hồn của video. Câu hỏi nghiên cứu tách riêng một dòng <small>3 câu, 41 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.08828v2#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>lời khẳng định, 7 từ</span></li>
<li><b>2</b><span>khác ảnh tĩnh ở đâu</span></li>
<li><b>3</b><span><em>Yet</em>: còn một câu hỏi, tách riêng thành một dòng</span></li>
</ul>

Ba câu: cái gì là cốt lõi, vì sao, và điều chưa biết. Câu hỏi đứng riêng một dòng nên lướt qua cũng thấy.

<span class="mau">Khung đoạn</span> [X] is the defining element of [Y]. Unlike [simpler case], [Y] must [harder thing]. Yet even with rapid progress, a fundamental question remains: [question]?
{ .dongmau }

<small>**Nối sang đoạn sau:** Vì sao phải quan tâm?</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2601.08828v2#S1.p1.3)** **Why it matters.** Dữ liệu định hình mô hình, chuyển động cũng vậy <small>8 câu, 145 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.08828v2#S1.p1.3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>nhãn <em>Why it matters</em></span></li>
<li><b>2</b><span>mô hình phụ thuộc vào dữ liệu</span></li>
<li><b>3</b><span>dữ liệu quyết định những tính chất nào</span></li>
<li><b>4</b><span>chuyển động cũng vậy, 4 từ</span></li>
<li><b>5</b><span>chuyển động là gì</span></li>
<li><b>6</b><span>nên truy ngược được thì có ích</span></li>
<li><b>7-8</b><span>nhất là khi fine-tune</span></li>
</ul>

Suy luận ba nấc: đúng với A, đúng với B, vậy C cũng thế. Câu 4 là nấc quyết định và chỉ có 4 từ.

<span class="mau">Khung đoạn</span> [X] is shaped by [Y]. Prior work shows this for [property 1] and [property 2]. [Property 3] is no exception. If so, then tracing [property 3] back to [Y] would [benefit].
{ .dongmau }

<small>**Nối sang đoạn sau:** Cách cũ không đủ sao?</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2601.08828v2#S1.p2.1)** **Why existing methods are limited.** Ba khó khăn, đánh số <small>5 câu, 100 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.08828v2#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>nhãn <em>Why existing methods are limited</em></span></li>
<li><b>2</b><span>cách cũ chỉ hợp với ảnh</span></li>
<li><b>3</b><span>đem sang video thì sai ở đâu</span></li>
<li><b>4</b><span>ba khó khăn, đánh số</span></li>
<li><b>5</b><span>vì vậy cần một phương pháp thế nào</span></li>
</ul>

Câu 3 trả lời câu "sao không dùng luôn cách cũ?". Câu 5 viết sẵn đề bài cho đoạn sau.

<span class="mau">Khung đoạn</span> Prior methods focus on [A]. Extending them naively to [B] [fails how]. Three challenges drive this gap: (i) [..], (ii) [..], and (iii) [..]. Addressing them requires [property].
{ .dongmau }

<small>**Nối sang đoạn sau:** Vậy làm thế nào?</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2601.08828v2#S1.p3.1)** **Our method.** Cơ chế, tác dụng <small>7 câu, 75 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.08828v2#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>nhãn <em>Our method</em></span></li>
<li><b>2</b><span>tên và loại</span></li>
<li><b>3</b><span>cơ chế, 6 từ</span></li>
<li><b>4</b><span>nhờ vậy được gì</span></li>
<li><b>5</b><span>chạy được ở quy mô lớn</span></li>
<li><b>6</b><span>dùng vào việc gì</span></li>
<li><b>7</b><span>dẫn vào danh sách</span></li>
</ul>

Câu 3 chỉ 6 từ cho cơ chế. Người đọc nắm được ý trước khi gặp chi tiết.

<span class="mau">Khung đoạn</span> We introduce [Name], a [type] that [goal]. [Name] [mechanism in one short clause]. As a result, [effect]. [Approximation] makes it practical for [scale]. This enables [use].
{ .dongmau }

<small>**Nối sang đoạn sau:** Đóng góp cụ thể</small>

</div>

<div class="cau" markdown>

**[Đoạn 5-8 ↗](https://arxiv.org/html/2601.08828v2#S1.I1.i1.p1.1)** Bốn đóng góp, ý nào cũng trỏ tới đúng mục, ý cuối có số liệu <small>4 câu, 102 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.08828v2#S1.I1.i1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>Đoạn 5</b><span>phương pháp, có mục trỏ tới</span></li>
<li><b>Đoạn 6</b><span>sửa một sai lệch riêng của video</span></li>
<li><b>Đoạn 7</b><span>nhấn vào chuyển động</span></li>
<li><b>Đoạn 8</b><span>kết quả, có con số</span></li>
</ul>

Khuôn đều tăm tắp, dễ quét. Nhưng ba ý đầu kể việc đã làm; thử đổi chúng thành điều tìm ra.

</div>

## Văn phong

**Câu mở như một định nghĩa.** Bảy từ, khẳng định chuyển động là thứ làm nên video. Câu hai lập tức chứng minh bằng cách so với ảnh tĩnh.

**Nhãn in đậm đầu đoạn.** Người đọc lướt chỉ cần nhìn ba nhãn là biết đoạn nào trả lời câu hỏi của mình. Nhãn cũng buộc người viết giữ mỗi đoạn một việc.

**Suy luận từng nấc.** Đoạn 2: dữ liệu ảnh hưởng tới chất lượng, tới ngữ nghĩa; chuyển động không phải ngoại lệ (4 từ); vậy truy ngược chuyển động về dữ liệu là có ích. Câu bốn từ ở giữa chính là bản lề.

**Khó khăn khớp với lời giải.** Ba khó khăn ở đoạn 3 báo trước những gì phương pháp phải xử lý. Người đọc bước vào mục 3 với danh sách kiểm tra trong đầu.

**Đóng góp song song.** Bốn ý cùng bắt đầu bằng danh động từ (*Proposing*, *Addressing*, *Introducing*, *Showing*). Cấu trúc đều giúp mắt quét nhanh. Đổi lại, ba ý đầu kể *việc đã làm* chứ chưa nói *kết luận*. So với [bài 2](02-rlvr.md), nơi mỗi ý là một kết luận.

## Chỗ còn khó đọc

- Câu A4 dồn nhiều danh từ liền nhau (*motion-specific influence computation*). Đổi thành động từ sẽ nhẹ hơn.
- Đầu đoạn 2 có mật độ trích dẫn dày, câu bị cắt vụn bởi ngoặc.
- Biểu đồ nhịp câu có nhiều cột rất thấp một phần vì các nhãn đầu đoạn được tính là câu.

## Thử áp dụng

Dùng nguyên bộ khung này cho bản nháp đầu tiên, sau đó mới bỏ nhãn nếu muốn:

> *[Một câu định nghĩa điều cốt lõi]. Yet a basic question remains: **[câu hỏi]?***
>
> ***Why it matters.*** *...*
>
> ***Why existing methods fall short.*** *Three challenges stand out: (i) ..., (ii) ..., (iii) ...*
>
> ***Our approach.*** *...*
