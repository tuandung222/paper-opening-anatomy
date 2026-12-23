# How much do language models memorize?

[arXiv:2505.24832](https://arxiv.org/abs/2505.24832) · ICML 2026, Honorable Mention · LLM

<small>**Tác giả:** John X. Morris, Chawin Sitawarin, Chuan Guo, Narine Kokhlikyan, G. Edward Suh, Alexander M. Rush, Kamalika Chaudhuri, Saeed Mahloujifar<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

**Đọc bài này để học:** cách định nghĩa lại một khái niệm quen thuộc mà người đọc không bị lạc.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    We propose a new method for estimating how much a model knows about a datapoint and use it to measure the capacity of modern language models. Prior studies of language model memorization have struggled to disentangle memorization from generalization. We formally separate memorization into two components: unintended memorization, the information a model contains about a specific dataset, and generalization, the information a model contains about the true data-generation process. When we completely eliminate generalization, we can compute the total memorization, which provides an estimate of model capacity: our measurements estimate that GPT-style models have a capacity of approximately 3.6 bits per parameter. We train language models on datasets of increasing size and observe that models memorize until their capacity fills, at which point "grokking" begins, and unintended memorization decreases as models begin to generalize. We train hundreds of transformer language models ranging from 500K to 1.5B parameters and produce a series of scaling laws relating model capacity and data size to membership inference.

<div class="cau" markdown>

**A1** Đóng góp <small>26 từ</small>
{ .nhan #a1 }

> ==We propose a new method for estimating== how much a model knows about a datapoint ==and use it to measure== the capacity of modern language models.

Vào thẳng đóng góp. Hai động từ chia hai việc: *propose* một cách ước lượng, rồi *use it to measure* một đại lượng cụ thể.

<span class="mau">Mẫu</span> We propose a new method for estimating [quantity] and use it to measure [target].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Khoảng trống <small>13 từ</small>
{ .nhan #a2 }

> Prior studies of language model memorization ==have struggled to disentangle== memorization from generalization.

Mười ba từ. *Have struggled to disentangle* phê bình mà không chê: việc này khó, chứ không phải người trước kém. Hai từ *memorization* và *generalization* ở cuối câu chính là hai khái niệm A3 sẽ định nghĩa.

<span class="mau">Mẫu</span> Prior studies of [topic] have struggled to disentangle [A] from [B].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Ý chính <small>30 từ</small>
{ .nhan #a3 }

> ==We formally separate== memorization ==into two components:== unintended memorization, the information a model contains about a specific dataset, and generalization, the information a model contains about the true data-generation process.

Hai định nghĩa cùng một khuôn: *the information a model contains about...*, chỉ khác phần đuôi. Người đọc so hai cái đuôi là thấy khác biệt.

</div>

<div class="cau" markdown>

**A4** Con số <small>33 từ</small>
{ .nhan #a4 }

> ==When we completely eliminate== generalization, we can compute the total memorization, which provides an estimate of model capacity: our measurements estimate that GPT-style models have a capacity of ==approximately 3.6 bits per parameter==.

Đi theo trình tự: bỏ hết khái quát, tính phần còn lại, ra con số. Tuy nhiên *estimate* xuất hiện hai lần cộng thêm *approximately* là hơi thừa.

</div>

<div class="cau" markdown>

**A5** Hiện tượng <small>32 từ</small>
{ .nhan #a5 }

> We train language models on datasets of increasing size and observe that models memorize ==until their capacity fills, at which point== "grokking" begins, and unintended memorization decreases as models begin to generalize.

Kể như một câu chuyện có thời gian: tăng dữ liệu, học thuộc, đầy, rồi mới khái quát. *At which point* là khớp nối giữa trước và sau.

<span class="mau">Mẫu</span> [X] grows until [limit], at which point [new behavior] begins.
{ .dongmau }

</div>

<div class="cau" markdown>

**A6** Quy mô và hệ quả <small>29 từ</small>
{ .nhan #a6 }

> We train hundreds of transformer language models ==ranging from== 500K to 1.5B parameters and produce a series of scaling laws ==relating== model capacity and data size to membership inference.

*From 500K to 1.5B* cho thấy quy luật được thử trên dải rất rộng. Cụm cuối nói dùng được vào việc gì.

</div>

**Nhịp:** tiêu đề là câu hỏi, A4 trả lời bằng một con số. Người đọc có đáp án chỉ sau bốn câu.

## Introduction, từng đoạn

--8<-- "05-memorize.html"

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2505.24832v3#S1.p1.1)** Đặt hai con số cạnh nhau: mô hình 32GB, dữ liệu 7TB <small>2 câu, 50 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>dữ liệu tăng mãi, số tham số thì không</span></li>
<li><b>2</b><span>ví dụ bằng hai dung lượng</span></li>
</ul>

Hai câu là đủ gợi tò mò. Tác giả không nói "điều này đáng ngạc nhiên"; hai con số tự nói.

<span class="mau">Khung đoạn</span> For years, [A] has grown while [B] has stayed the same. For example, [system] has [small number] but is trained on [large number].
{ .dongmau }

<small>**Nối sang đoạn sau:** Vậy nó nhớ được bao nhiêu?</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2505.24832v3#S1.p2.1)** Hai cách nghiên cứu hiện có <small>2 câu, 57 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>nhiều người đã đặt câu hỏi này</span></li>
<li><b>2</b><span>hai cách tiếp cận, mỗi cách một định nghĩa ngắn</span></li>
</ul>

Câu 2 dài nhưng có *either... or* làm khung, và mỗi thuật ngữ đi kèm nghĩa.

<small>**Nối sang đoạn sau:** Đoạn sau xét kỹ cách thứ nhất</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2505.24832v3#S1.p3.1)** Vì sao sinh ra được chưa chắc là đã thuộc, kết bằng ví dụ phép cộng <small>6 câu, 133 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>quan điểm hiện nay</span></li>
<li><b>2</b><span><em>We argue</em>: như thế chưa đủ</span></li>
<li><b>3</b><span>lý do</span></li>
<li><b>4</b><span>người khác đã vá thế nào</span></li>
<li><b>5</b><span><em>However</em>: vẫn chưa phân biệt được</span></li>
<li><b>6</b><span>ví dụ phép cộng</span></li>
</ul>

Một phản biện đầy đủ: nêu quan điểm, bác, lý do, xét cả cách vá, rồi chốt bằng ví dụ nhỏ nhất. Bỏ bước 4, người đọc sẽ hỏi ngay "nhưng họ đã sửa rồi mà?".

<span class="mau">Khung đoạn</span> Prior work argues that [definition]. We argue that this is not sufficient. [Reason]. Some have tried [fix]. However, none of these can distinguish [A] from [B]. For example, [tiny example].
{ .dongmau }

<small>**Nối sang đoạn sau:** Cần định nghĩa khác</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2505.24832v3#S1.p4.1)** Định nghĩa mới bằng độ nén, tách hai thành phần <small>6 câu, 172 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p4.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đề xuất định nghĩa mới</span></li>
<li><b>2</b><span>giải nghĩa bằng độ nén</span></li>
<li><b>3</b><span>dựa trên lý thuyết nào</span></li>
<li><b>4</b><span>tách thành hai phần</span></li>
<li><b>5</b><span>giống công trình nào</span></li>
<li><b>6</b><span><em>However</em>: khác ở đâu</span></li>
</ul>

Câu 2 dùng dấu hai chấm để đổi thuật ngữ thành hình ảnh: nén được ngắn hơn nghĩa là đã nhớ. Câu 5-6 nên chuyển sang Related Work.

<small>**Nối sang đoạn sau:** Đo thử xem</small>

</div>

<div class="cau" markdown>

**[Đoạn 5 ↗](https://arxiv.org/html/2505.24832v3#S1.p5.1)** Thử trên chuỗi ngẫu nhiên, ra con số <small>5 câu, 103 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>thí nghiệm tổng thể</span></li>
<li><b>2</b><span>loại bỏ hẳn một yếu tố</span></li>
<li><b>3</b><span>nhờ vậy đo được chính xác</span></li>
<li><b>4</b><span>phép đo này cho ta điều gì</span></li>
<li><b>5</b><span>con số</span></li>
</ul>

Con số đến ở câu cuối, sau khi người đọc đã hiểu nó đo cái gì. Đưa số lên đầu đoạn thì không ai biết nó lớn hay nhỏ.

<span class="mau">Khung đoạn</span> To isolate [A], we first remove [B] by [setup]. In this setting, we can measure [quantity] exactly. We find that [number].
{ .dongmau }

<small>**Nối sang đoạn sau:** Còn văn bản thật?</small>

</div>

<div class="cau" markdown>

**[Đoạn 6 ↗](https://arxiv.org/html/2505.24832v3#S1.p6.1)** Văn bản thật: đầy rồi mới khái quát <small>3 câu, 72 từ</small>
{ .nhan #i6 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p6.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>lặp lại với văn bản thật</span></li>
<li><b>2</b><span>điều xảy ra, theo trình tự</span></li>
<li><b>3</b><span>nối với một hiện tượng đã biết</span></li>
</ul>

Câu 3 cho một phát hiện mới chỗ đứng trong bản đồ kiến thức cũ.

<small>**Nối sang đoạn sau:** Dùng được gì?</small>

</div>

<div class="cau" markdown>

**[Đoạn 7 ↗](https://arxiv.org/html/2505.24832v3#S1.p7.1)** Quy luật dự đoán <small>3 câu, 79 từ</small>
{ .nhan #i7 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p7.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>dùng kết quả để dự đoán</span></li>
<li><b>2</b><span>quy luật nói bằng lời thường</span></li>
<li><b>3</b><span>hệ quả cho mô hình ngày nay</span></li>
</ul>

Sau dấu hai chấm ở câu 2 là hai vế rất dễ hiểu: mô hình to nhớ nhiều hơn, dữ liệu to khó dò hơn.

</div>

## Văn phong

**Con số thay cho lời than.** Đoạn 1 không nói vấn đề này quan trọng. Nó đưa ra hai dung lượng chênh nhau hàng trăm lần và để người đọc tự thắc mắc.

**Ví dụ nhỏ nhất có thể.** Để chứng minh sinh ra được chưa chắc là đã thuộc, tác giả chỉ cần phép cộng: mô hình trả lời đúng mà chưa từng thấy phép tính đó. Một câu, không cần thuật ngữ.

**Một cụm mở, dùng hai lần.** [I3.4](https://arxiv.org/html/2505.24832v3#S1.p3.1) và [I4.1](https://arxiv.org/html/2505.24832v3#S1.p4.1) đều bắt đầu bằng ý "để giải quyết vấn đề này": lần đầu là người khác vá, lần sau là tác giả đề xuất. Sự lặp lại làm nổi bật khác biệt.

**Từ dễ đến khó.** *First eliminate*, *then repeat*, *finally*. Ba đoạn 5-7 dùng ba mốc rõ ràng, người đọc luôn biết mình ở đâu.

## Chỗ còn khó đọc

- Abstract gọi hiện tượng là *grokking*, còn intro nói về *double descent*. Đây là hai thuật ngữ khác nhau, cần chọn một hoặc giải thích mối liên hệ.
- Đoạn 2 giới thiệu hai hướng, nhưng đoạn 3 chỉ phê bình hướng *extraction*. Hướng *membership inference* bị bỏ lửng đến tận đoạn 7.
- Cuối đoạn 4 là phần so sánh với một công trình trước ở mức chi tiết, hợp với Related Work hơn.

## Thử áp dụng

Định nghĩa hai khái niệm đối nhau bằng cùng một khuôn câu:

> *We split X into two parts: A, the [danh từ] that comes from [nguồn 1], and B, the [danh từ] that comes from [nguồn 2].*
