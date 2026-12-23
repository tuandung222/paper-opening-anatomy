# The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models

[arXiv:2601.15165](https://arxiv.org/abs/2601.15165) · ICML 2026, Outstanding Paper · LLM

<small>**Tác giả:** Zanlin Ni, Shenzhi Wang, Yang Yue, Tianyu Yu, Weilin Zhao, Yeguo Hua, Tianyi Chen, Jun Song, Cheng Yu, Bo Zheng, Gao Huang<br>**Giấy phép bài gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

**Đọc bài này để học:** cách kể một nghịch lý sao cho người đọc tự đoán ra giải pháp trước khi bạn nói.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    Diffusion Large Language Models (dLLMs) break the rigid left-to-right constraint of traditional LLMs, enabling token generation in arbitrary orders. Intuitively, this flexibility implies a solution space that strictly supersets the fixed autoregressive trajectory, theoretically unlocking superior reasoning potential. However, in this paper, we find that for general reasoning tasks (e.g., mathematics and coding), arbitrary order generation may in fact limit the reasoning potential of dLLMs. We observe that dLLMs tend to exploit this order flexibility to bypass high-uncertainty tokens that are crucial for exploration, which can lead to a premature collapse of solution coverage. This observation motivates a rethink of RL approaches for dLLMs, where considerable complexities, such as handling combinatorial trajectories and intractable likelihoods, are often devoted to preserving this flexibility. We show that effective reasoning can be elicited by simply forgoing arbitrary order and applying standard Group Relative Policy Optimization (GRPO) instead. Our approach, JustGRPO, is minimalist yet surprisingly effective (e.g., 89.1% accuracy on GSM8K) while fully retaining the parallel decoding ability of dLLMs.

<div class="cau" markdown>

**A1** Bối cảnh <small>19 từ</small>
{ .nhan #a1 }

> Diffusion Large Language Models (dLLMs) ==break the rigid left-to-right constraint== of traditional LLMs, ==enabling== token generation in arbitrary orders.

*Break the rigid constraint* là hình ảnh giải phóng. Người đọc nghiêng về phía ủng hộ, đúng như tác giả muốn, để hai câu nữa sẽ lật.

</div>

<div class="cau" markdown>

**A2** Trực giác <small>19 từ</small>
{ .nhan #a2 }

> ==Intuitively, this flexibility== implies a solution space that strictly supersets the fixed autoregressive trajectory, ==theoretically== unlocking superior reasoning potential.

*This flexibility* gói A1 thành hai từ. *Intuitively* và *theoretically* là hai cái bẫy lịch sự: ai đọc quen sẽ biết sắp có chữ *However*.

</div>

<div class="cau" markdown>

**A3** Lật <small>27 từ</small>
{ .nhan #a3 }

> ==However==, in this paper, we find that ==for general reasoning tasks== (e.g., mathematics and coding), arbitrary order generation ==may in fact limit== the reasoning potential of dLLMs.

*Limit* đối lập thẳng với *unlocking* ở A2. *For general reasoning tasks* giữ đúng phạm vi. *May in fact* vừa dè dặt vừa nhấn mạnh, đọc kỹ thì hơi mâu thuẫn, nhưng là cách nói quen thuộc.

<span class="mau">Mẫu</span> Intuitively, [X] should [benefit]. However, we find that for [scope], [X] may in fact [opposite].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Cơ chế <small>29 từ</small>
{ .nhan #a4 }

> ==We observe that== dLLMs ==tend to exploit== this order flexibility to bypass high-uncertainty tokens that are crucial for exploration, ==which can lead to== a premature collapse of solution coverage.

Trả lời ngay câu hỏi 'vì sao'. Động từ *exploit* và *bypass* tả mô hình như một học sinh né câu khó, nên cơ chế trừu tượng thành dễ hình dung.

</div>

<div class="cau" markdown>

**A5** Hệ quả <small>28 từ</small>
{ .nhan #a5 }

> ==This observation motivates a rethink of== RL approaches for dLLMs, where considerable complexities, such as handling combinatorial trajectories and intractable likelihoods, are often devoted to preserving this flexibility.

*This observation* gói A4. Rồi câu văn chỉ ra cái giá: rất nhiều phức tạp chỉ để giữ sự linh hoạt, thứ vừa bị chứng minh là có hại.

<span class="mau">Mẫu</span> This observation motivates a rethink of [common practice].
{ .dongmau }

</div>

<div class="cau" markdown>

**A6** Giải pháp <small>22 từ</small>
{ .nhan #a6 }

> We show that effective reasoning can be elicited ==by simply forgoing== arbitrary order and applying standard Group Relative Policy Optimization (GRPO) instead.

*Simply forgoing*: giải pháp là bớt đi, không thêm vào. Sau A5 đầy những thứ phức tạp, hai từ này nghe rất nhẹ.

</div>

<div class="cau" markdown>

**A7** Kết quả <small>22 từ</small>
{ .nhan #a7 }

> Our approach, JustGRPO, is ==minimalist yet surprisingly effective== (e.g., 89.1% accuracy on GSM8K) ==while fully retaining== the parallel decoding ability of dLLMs.

Một câu làm ba việc: tên, con số, và *while fully retaining* để trấn an người đọc rằng ưu điểm lớn nhất của dLLM không mất.

<span class="mau">Mẫu</span> Our approach, [Name], is [adjective] yet effective ([number]) while fully retaining [what readers fear losing].
{ .dongmau }

</div>

**Nhịp:** đều đặn, 19-29 từ, không câu nào vượt trội. Abstract này trôi nhờ logic: mỗi câu là câu trả lời cho câu hỏi mà câu trước gợi ra.

## Introduction, từng đoạn

--8<-- "03-flexibility-trap.html"

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2601.15165v4#S1.p1.1)** Diffusion LLM hấp dẫn vì linh hoạt: hai ưu điểm <small>2 câu, 61 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>mô hình khuếch tán khác mô hình tự hồi quy ở đâu</span></li>
<li><b>2</b><span>hai ưu điểm, đặt sau dấu hai chấm</span></li>
</ul>

Câu 2 hứa đúng hai thứ: giải mã song song, và sinh theo thứ tự bất kỳ. Đoạn 2 lấy lại hai thứ đó theo đúng thứ tự ấy.

<small>**Nối sang đoạn sau:** Ưu điểm thứ hai sẽ bị đem ra xét</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2601.15165v4#S1.p2.1)** Ưu điểm 1 đã rõ, ưu điểm 2 chưa ai kiểm tra kỹ <small>4 câu, 91 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span><em>While</em>: ưu điểm một đã rõ, ưu điểm hai thì chưa</span></li>
<li><b>2</b><span>lý thuyết nói nó có lợi</span></li>
<li><b>3</b><span>vài bài toán thực tế cũng vậy</span></li>
<li><b>4</b><span>nên cả cộng đồng dốc sức theo</span></li>
</ul>

Niềm tin được dựng trên hai trụ: lý thuyết (câu 2) và thực nghiệm (câu 3). Câu 4 gom cả hai lại rồi mới nói mọi người đang làm gì. Dựng càng vững thì cú lật ở đoạn 3 càng mạnh.

<span class="mau">Khung đoạn</span> While [benefit 1] is well established, [benefit 2] is less explored. In theory, [benefit 2] should [gain]. Some studies have shown this on [narrow tasks]. Driven by this promise, the community has [invested effort].
{ .dongmau }

<small>**Nối sang đoạn sau:** Cả cộng đồng đang dựa vào nó</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2601.15165v4#S1.p3.1)** Quan sát ngược trực giác, cách đo, kết quả <small>5 câu, 128 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>quan sát ngược trực giác</span></li>
<li><b>2</b><span>thước đo</span></li>
<li><b>3</b><span>vì sao thước đo này hợp lý</span></li>
<li><b>4</b><span>so sánh cái gì với cái gì</span></li>
<li><b>5</b><span>kết quả, trỏ tới hình 1</span></li>
</ul>

Kết luận ở câu 1, bằng chứng ở câu 5. Người đọc biết mình đang đi tới đâu, nên chịu được ba câu kỹ thuật ở giữa.

<span class="mau">Khung đoạn</span> We present a counter-intuitive observation: [claim]. To assess this, we use [metric], which measures [plain meaning]. Under this metric, we compare [A] with [B]. As Figure 1 shows, [result].
{ .dongmau }

<small>**Nối sang đoạn sau:** Vì sao lại thế?</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2601.15165v4#S1.p4.1)** Đúng một câu 12 từ: chuyện này liên quan đến cách xử lý sự bất định <small>1 câu, 12 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p4.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>chuyện này là do cách xử lý sự bất định</span></li>
</ul>

Cả đoạn là một câu. Nó đóng phần *cái gì* và mở phần *vì sao*.

<span class="mau">Khung đoạn</span> This observation comes down to how [A] and [B] handle [factor].
{ .dongmau }

<small>**Nối sang đoạn sau:** Câu cầu nối</small>

</div>

<div class="cau" markdown>

**[Đoạn 5 ↗](https://arxiv.org/html/2601.15165v4#S1.p5.1)** Cơ chế: token rẽ nhánh, đối mặt hay né tránh, đặt tên hiện tượng <small>9 câu, 174 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>suy luận phụ thuộc vào vài token rẽ nhánh</span></li>
<li><b>2</b><span>ở đó độ bất định tăng vọt</span></li>
<li><b>3</b><span>cách tuần tự buộc mô hình đối mặt</span></li>
<li><b>4</b><span>nhờ vậy giữ được sự đa dạng</span></li>
<li><b>5</b><span><em>however</em>: thứ tự tự do cho phép né</span></li>
<li><b>6</b><span>né bằng cách nào</span></li>
<li><b>7</b><span>khi quay lại thì đã muộn</span></li>
<li><b>8</b><span>đặt tên hiện tượng</span></li>
<li><b>9</b><span>nói lại bằng hình ảnh</span></li>
</ul>

Chín câu kể như một câu chuyện có trước có sau: gặp ngã rẽ, đối mặt hoặc né, quay lại thì muộn. Câu 3 và 5 cùng khuôn, một bên *compels*, một bên *allows*.

<span class="mau">Khung đoạn</span> [Task] hinges on [critical points]. At these points, [what happens]. [Method A] forces the model to [behavior]. [Method B], however, allows it to [avoid]. By the time [later moment], [damage done]. We term this [name].
{ .dongmau }

<small>**Nối sang đoạn sau:** Nếu vậy thì cách làm hiện nay có đáng không?</small>

</div>

<div class="cau" markdown>

**[Đoạn 6 ↗](https://arxiv.org/html/2601.15165v4#S1.p6.1)** Cái giá của việc giữ sự linh hoạt <small>4 câu, 74 từ</small>
{ .nhan #i6 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p6.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>cần nghĩ lại cách làm</span></li>
<li><b>2</b><span>giả định mọi người đang theo</span></li>
<li><b>3</b><span>cái giá của giả định đó</span></li>
<li><b>4</b><span>nếu giả định sai thì cái giá ấy vô ích</span></li>
</ul>

Không nêu tên phương pháp nào để chê. Đoạn này chỉ ra *giả định chung* rồi hỏi nó có đáng không. Phê bình giả định thì ít gây phòng thủ hơn phê bình người.

<span class="mau">Khung đoạn</span> Current methods assume that [assumption]. This commitment is costly: [cost 1] and [cost 2]. However, if [assumption] is unnecessary, so is this complexity.
{ .dongmau }

<small>**Nối sang đoạn sau:** Có thể không cần sự phức tạp đó</small>

</div>

<div class="cau" markdown>

**[Đoạn 7 ↗](https://arxiv.org/html/2601.15165v4#S1.p7.1)** JustGRPO: quay về đơn giản <small>7 câu, 126 từ</small>
{ .nhan #i7 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p7.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đề xuất, chỉ 11 từ</span></li>
<li><b>2</b><span>không cần những gì</span></li>
<li><b>3</b><span><em>Instead</em>: chỉ cần gì</span></li>
<li><b>4</b><span>nhờ đó được gì</span></li>
<li><b>5</b><span><em>Crucially</em>: chỉ dùng lúc huấn luyện</span></li>
<li><b>6</b><span>những gì được giữ nguyên</span></li>
<li><b>7</b><span>tách được hai việc</span></li>
</ul>

Câu 2 và 3 là cặp *không cần thế này, chỉ cần thế kia*. Câu 5 và 6 đón đầu phản đối lớn nhất: vậy có mất ưu điểm của mô hình khuếch tán không?

<span class="mau">Khung đoạn</span> To this end, we propose [Name]. [Goal] does not require [complex thing]. Instead, it can be achieved by simply [simple thing]. Crucially, [Name] only changes [part]; [valuable part] remains untouched.
{ .dongmau }

<small>**Nối sang đoạn sau:** Đơn giản vậy có hiệu quả không?</small>

</div>

<div class="cau" markdown>

**[Đoạn 8 ↗](https://arxiv.org/html/2601.15165v4#S1.p8.1)** Có, kèm số liệu <small>3 câu, 65 từ</small>
{ .nhan #i8 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p8.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đơn giản mà hiệu quả, 7 từ</span></li>
<li><b>2</b><span>số liệu</span></li>
<li><b>3</b><span>điều quan trọng hơn số liệu</span></li>
</ul>

Câu 3 mở bằng *More importantly* và trở lại ưu điểm một ở đoạn 1. Intro khép đúng chỗ nó mở ra.

</div>

## Văn phong

**Đoạn một câu làm bản lề.** Đoạn 4 chỉ có 12 từ, đứng giữa phần *hiện tượng* và phần *cơ chế*. Khoảng trắng quanh nó báo cho mắt biết câu chuyện sắp đổi hướng.

**Hai hành vi, một cấu trúc câu.** Trong đoạn 5, giải mã tuần tự *buộc* mô hình đối mặt, còn thứ tự tự do *cho phép* nó né. Hai câu song song, mỗi câu trỏ tới một nửa của hình 2.

**Từ vựng kể chuyện nhất quán.** *Trap*, *tax*, *bypass*, *forks*: linh hoạt là cái bẫy, giữ nó thì phải nộp thuế, gặp ngã rẽ thì né. Các ẩn dụ cùng kể một câu chuyện.

**Danh từ tóm ý để chuyển câu.** *This flexibility*, *this observation*, *this commitment*, *this complexity*. Mỗi cụm gói cả câu trước vào hai từ rồi đẩy sang câu sau.

## Chỗ còn khó đọc

- Cụm *general reasoning tasks* phải nhắc lại nhiều lần để giữ đúng phạm vi. Trung thực, nhưng hơi nặng.
- Câu cuối đoạn 7 nhét hai ngoặc đơn vào hai vế song song, khiến ý chính bị tách rời.

## Thử áp dụng

Tìm chỗ bài bạn chuyển từ *cái gì* sang *vì sao*, và đặt ở đó một đoạn chỉ một câu:

> *This gap comes down to how the two methods treat [yếu tố then chốt].*
