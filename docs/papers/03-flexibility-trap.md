# The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models

[arXiv:2601.15165](https://arxiv.org/abs/2601.15165) · ICML 2026, Outstanding Paper · LLM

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

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2601.15165v4#S1.p1.1) | Diffusion LLM hấp dẫn vì linh hoạt: hai ưu điểm | Ưu điểm thứ hai sẽ bị đem ra xét |
| [2 ↗](https://arxiv.org/html/2601.15165v4#S1.p2.1) | Ưu điểm 1 đã rõ, ưu điểm 2 chưa ai kiểm tra kỹ | Cả cộng đồng đang dựa vào nó |
| [3 ↗](https://arxiv.org/html/2601.15165v4#S1.p3.1) | Quan sát ngược trực giác, cách đo, kết quả | Vì sao lại thế? |
| [4 ↗](https://arxiv.org/html/2601.15165v4#S1.p4.1) | Đúng một câu 12 từ: chuyện này liên quan đến cách xử lý sự bất định | Câu cầu nối |
| [5 ↗](https://arxiv.org/html/2601.15165v4#S1.p5.1) | Cơ chế: token rẽ nhánh, đối mặt hay né tránh, đặt tên hiện tượng | Nếu vậy thì cách làm hiện nay có đáng không? |
| [6 ↗](https://arxiv.org/html/2601.15165v4#S1.p6.1) | Cái giá của việc giữ sự linh hoạt | Có thể không cần sự phức tạp đó |
| [7 ↗](https://arxiv.org/html/2601.15165v4#S1.p7.1) | JustGRPO: quay về đơn giản | Đơn giản vậy có hiệu quả không? |
| [8 ↗](https://arxiv.org/html/2601.15165v4#S1.p8.1) | Có, kèm số liệu | Khép bài |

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
