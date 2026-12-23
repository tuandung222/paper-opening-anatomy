# Roll the dice & look before you leap

[arXiv:2504.15266](https://arxiv.org/abs/2504.15266) · ICML 2025, Outstanding Paper · LLM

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

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2504.15266v4#S1.p1.1) | Có loại trí tuệ không nằm ở đúng sai. Ba ví dụ prompt | Cần một cú nhảy |
| [2 ↗](https://arxiv.org/html/2504.15266v4#S1.p2.1) | Cú nhảy sáng tạo, rồi luận điểm nói thẳng | Cú nhảy là gì? |
| [3 ↗](https://arxiv.org/html/2504.15266v4#S1.p3.1) | Định nghĩa | Lẽ ra nên đo trên việc thật |
| [4 ↗](https://arxiv.org/html/2504.15266v4#S1.p4.1) | Vì sao không đo trên việc thật | Đi hướng khác |
| [5 ↗](https://arxiv.org/html/2504.15266v4#S1.p5.1) | Bài toán tối giản | Cụ thể là gì? |
| [6 ↗](https://arxiv.org/html/2504.15266v4#S1.p6.1) | Đóng góp 1: hai loại sáng tạo, một thước đo | Đo ra gì? |
| [7-8 ↗](https://arxiv.org/html/2504.15266v4#S1.p7.1) | Hai giới hạn của cách làm hiện nay | Có ý nghĩa gì? |
| [9-10 ↗](https://arxiv.org/html/2504.15266v4#S1.p9.1) | Hai hướng đóng góp | Tóm tắt |
| [11-14 ↗](https://arxiv.org/html/2504.15266v4#S1.I1.i1.p1.1) | Danh sách đóng góp | Khép bài |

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
