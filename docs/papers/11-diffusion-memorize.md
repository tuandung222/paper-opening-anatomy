# Why Diffusion Models Don't Memorize

[arXiv:2505.17638](https://arxiv.org/abs/2505.17638) · NeurIPS 2025, Best Paper · ML

**Đọc bài này để học:** cách dùng phép loại trừ để dẫn người đọc tới lời giải thích của mình.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    Diffusion models have achieved remarkable success across a wide range of generative tasks. A key challenge is understanding the mechanisms that prevent their memorization of training data and allow generalization. In this work, we investigate the role of the training dynamics in the transition from generalization to memorization. Through extensive experiments and theoretical analysis, we identify two distinct timescales: an early time τ<sub>gen</sub> at which models begin to generate high-quality samples, and a later time τ<sub>mem</sub> beyond which memorization emerges. Crucially, we find that τ<sub>mem</sub> increases linearly with the training set size <i>n</i>, while τ<sub>gen</sub> remains constant. This creates a growing window of training times with <i>n</i> where models generalize effectively, despite showing strong memorization if training continues beyond it. It is only when <i>n</i> becomes larger than a model-dependent threshold that overfitting disappears at infinite training times. These findings reveal a form of implicit dynamical regularization in the training dynamics, which allow to avoid memorization even in highly overparameterized settings. Our results are supported by numerical experiments with standard U-Net architectures on realistic and synthetic datasets, and by a theoretical analysis using a tractable random features model studied in the high-dimensional limit.

<div class="cau" markdown>

**A1** Bối cảnh <small>13 từ</small>
{ .nhan #a1 }

> Diffusion models ==have achieved remarkable success across== a wide range of generative tasks.

Kiểu mở chung chung, thay *diffusion* bằng từ khác vẫn đúng. Bù lại chỉ tốn 13 từ.

</div>

<div class="cau" markdown>

**A2** Câu đố <small>17 từ</small>
{ .nhan #a2 }

> ==A key challenge is understanding== the mechanisms that prevent their memorization of training data and allow generalization.

*A key challenge* vào vấn đề ngay ở câu hai. Hai từ *memorization* và *generalization* từ đây sẽ theo suốt bài.

</div>

<div class="cau" markdown>

**A3** Góc nhìn <small>18 từ</small>
{ .nhan #a3 }

> In this work, ==we investigate the role of== the training dynamics in the transition from generalization to memorization.

*Role of the training dynamics* cho biết tác giả tìm lời giải trong *quá trình* huấn luyện, không phải trong kiến trúc.

</div>

<div class="cau" markdown>

**A4** Phát hiện <small>32 từ</small>
{ .nhan #a4 }

> Through extensive experiments and theoretical analysis, we identify ==two distinct timescales:== ==an early time== τ<sub>gen</sub> at which models begin to generate high-quality samples, and ==a later time== τ<sub>mem</sub> beyond which memorization emerges.

*Two distinct timescales* rồi dấu hai chấm. Mỗi mốc có tên, ký hiệu và nghĩa bằng lời: *at which* cho mốc đầu, *beyond which* cho mốc sau. Bỏ ký hiệu đi vẫn hiểu.

</div>

<div class="cau" markdown>

**A5** Điểm mấu chốt <small>17 từ</small>
{ .nhan #a5 }

> ==Crucially==, we find that τ<sub>mem</sub> ==increases linearly with== the training set size <i>n</i>, while τ<sub>gen</sub> ==remains constant==.

*Crucially* được dùng đúng: đây thật sự là điều quyết định. *Increases* và *remains constant* đối nhau, mỗi vế một mốc.

<span class="mau">Mẫu</span> We identify two distinct [quantities]: [A] and [B]. Crucially, [B] grows with [n], while [A] remains constant.
{ .dongmau }

</div>

<div class="cau" markdown>

**A6** Hệ quả <small>23 từ</small>
{ .nhan #a6 }

> ==This creates a growing window== of training times with <i>n</i> where models generalize effectively, despite showing strong memorization if training continues beyond it.

*This* chỉ A5: một mốc chạy xa, một mốc đứng yên, nên khoảng giữa rộng ra. *Growing window* biến phép tính thành hình ảnh.

<span class="mau">Mẫu</span> This creates a [window] in which [good thing happens].
{ .dongmau }

</div>

<div class="cau" markdown>

**A7** Ngoại lệ <small>18 từ</small>
{ .nhan #a7 }

> ==It is only when== <i>n</i> becomes larger than a model-dependent threshold that overfitting disappears at infinite training times.

*It is only when* nhấn vào điều kiện. Câu này nói khi nào học thuộc biến mất hẳn, dù huấn luyện bao lâu.

</div>

<div class="cau" markdown>

**A8** Gọi tên cơ chế <small>23 từ</small>
{ .nhan #a8 }

> ==These findings reveal a form of implicit dynamical regularization== in the training dynamics, which allow to avoid memorization even in highly overparameterized settings.

Tên cơ chế đến sau khi người đọc đã hiểu nó. Có một lỗi ngữ pháp nhỏ: *allow to avoid* thiếu tân ngữ, đúng ra là *allow models to avoid* hoặc *help avoid*. Bài được giải cao nhất vẫn có lỗi này.

</div>

<div class="cau" markdown>

**A9** Căn cứ <small>32 từ</small>
{ .nhan #a9 }

> Our results ==are supported by numerical experiments== with standard U-Net architectures on realistic and synthetic datasets, ==and by a theoretical analysis== using a tractable random features model studied in the high-dimensional limit.

Hai loại căn cứ, hai vế song song: *by numerical experiments* và *by a theoretical analysis*. Vế sau hơi dài vì phải kể đủ giả định.

</div>

**Nhịp:** A4, A5, A6 là một chuỗi hoàn hảo: có hai mốc, chúng thay đổi khác nhau, nên giữa chúng có khoảng trống. Ký hiệu toán đi kèm nghĩa bằng lời nên vẫn đọc được.

## Introduction, từng đoạn

--8<-- "11-diffusion-memorize.html"

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2505.17638v2#S1.p1.1) | Diffusion là gì, hoạt động ra sao | Hiểu được sự khái quát là vấn đề trung tâm |
| [2 ↗](https://arxiv.org/html/2505.17638v2#S1.p2.1) | Câu đố, các lời giải thích có sẵn, vì sao chưa đủ | Cơ chế nằm ở chỗ khác |
| [3 ↗](https://arxiv.org/html/2505.17638v2#S1.SS0.SSS0.Px1.p1.1) | Bức tranh lý thuyết đầy đủ, bám hình 1 | Dựa trên những gì? |
| [4 ↗](https://arxiv.org/html/2505.17638v2#S1.SS0.SSS0.Px1.p2.1) | Các đóng góp và cách chúng ghép lại | Người khác đã làm gì? |
| [5-8 ↗](https://arxiv.org/html/2505.17638v2#S1.I1.i1.p1.1) | Công trình liên quan | Cần ký hiệu |
| [9-14 ↗](https://arxiv.org/html/2505.17638v2#S1.SS0.SSS0.Px3.p1.1) | Thiết lập toán học, quay lại câu hỏi ở câu cuối | Hết intro |

## Văn phong

**Loại trừ trước, đề xuất sau.** Đoạn 2 kể các cơ chế đã biết (kiến trúc, tốc độ học hữu hạn), rồi chỉ ra hiện tượng vẫn giống nhau dù mọi cơ chế đó đều có mặt. Câu [I2.7](https://arxiv.org/html/2505.17638v2#S1.p2.1) chỉ 15 từ: vậy nguyên nhân chính ở chỗ khác. Khi tác giả nói ra kết luận, người đọc đã được chuẩn bị.

**Câu 15 từ trước câu 45 từ.** [I2.7](https://arxiv.org/html/2505.17638v2#S1.p2.1) chốt suy luận, [I2.8](https://arxiv.org/html/2505.17638v2#S1.p2.1) trình bày luận điểm. Câu ngắn dọn chỗ cho câu dài.

**Hiểu trước, đặt tên sau.** Abstract chỉ gọi tên cơ chế ở A8, sau khi đã mô tả nó ở A4-A7. Bài [Safety Alignment](01-safety-alignment.md) cũng giải thích rồi mới đặt tên, nhưng đặt rất sớm, ở A4, để dùng cái tên cho phần còn lại. Tên ngắn thì đặt sớm, tên nhiều thuật ngữ thì để muộn.

**Hình 1 làm bản đồ.** Đoạn 3 đi theo hình: ba chế độ, hai mốc, một khoảng trống. Người đọc có thể nhìn hình thay vì giữ mọi ký hiệu trong đầu.

## Chỗ còn khó đọc

- Phép loại trừ ở đoạn 2 chưa thật chặt. [I2.6](https://arxiv.org/html/2505.17638v2#S1.p2.1) nói hiện tượng xuất hiện cả khi các cơ chế cũ *có mặt*. Muốn loại trừ, phải cho thấy nó còn đó khi chúng *vắng mặt*. Hãy học nhịp văn, nhưng viết lập luận chặt hơn, như khung bên dưới.
- Đoạn 3 có 11 câu, trung bình 37 từ mỗi câu. Đây là đoạn nặng nhất trong cả 13 bài. Nên tách theo ba chế độ.
- Intro gộp cả công trình liên quan lẫn thiết lập toán, nên dài 1.649 từ. Phần đáng học là đoạn 1-4.
- Trong intro, chữ *regime* được dùng cho nhiều thứ khác nhau.

## Thử áp dụng

Viết phép loại trừ bằng ba câu:

> *[Lời giải thích 1] and [lời giải thích 2] both play a role. Yet [hiện tượng] persists even when both are removed. The main cause must lie elsewhere.*
