# Are Evaluation Outcomes Artifacts of Design Choices?

[arXiv:2612.15599](https://arxiv.org/abs/2612.15599) · NeurIPS 2026, Runner-up (Evaluations & Datasets) · LLM

**Đọc bài này để học:** cách thu hẹp từ vấn đề rất rộng xuống một ví dụ cụ thể, và biện minh cho ví dụ đó.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    Generative AI supports a remarkable diversity of tasks, variation in how those tasks are formulated, and a wide range of input types. This same flexibility also creates many researcher degrees of freedom in the design of evaluations, where even seemingly minor design differences can substantially affect findings. We demonstrate this phenomenon through an analysis of 40 papers on gender and racial bias in generative AI resume screening. Although these studies address the same broad research question and rely on similar methods, they reach strikingly different conclusions. To understand this divergence, we adapt recent work on integrative experiment design from the social sciences, and decompose the evaluation designs in these papers into 46 distinct dimensions along which the studies exhibit considerable variation. We then run 762 counterfactual evaluations by combinatorially varying the evaluation design choices from these original papers to see how conclusions shift under the reasonable alternatives adopted in other papers. We find that results are remarkably fragile: a different design choice changes the conclusion from the reproduced evaluations as much as 81% of the time. However, this fragility is not always idiosyncratic. In some settings, we can train a model that predicts the result of unseen evaluation designs with a mean held-out predictive R² of 0.779, revealing that seemingly fragile evaluation results may still have a learnable structure. Overall, these findings suggest that even rigorous evaluations with reasonable design choices may provide surprisingly limited insight when considered in isolation. We therefore propose large-scale retrospective sensitivity analyses and predictive evaluations as new goals for the field.

<div class="cau" markdown>

**A1** Bối cảnh rộng <small>22 từ</small>
{ .nhan #a1 }

> Generative AI supports ==a remarkable diversity of== tasks, variation in how those tasks are formulated, and a wide range of input types.

*Remarkable diversity* nghe như lời khen. Đây là nước đi có tính toán, vì A2 sẽ lật chính điều này.

</div>

<div class="cau" markdown>

**A2** Mặt trái <small>25 từ</small>
{ .nhan #a2 }

> ==This same flexibility also creates== many researcher degrees of freedom in the design of evaluations, where ==even seemingly minor== design differences can substantially affect findings.

*This same flexibility* là danh từ tóm ý mẫu mực: gói A1 vào ba từ, thêm *same* để nói rằng ưu điểm và nhược điểm là một. *Even seemingly minor* báo trước kết quả gây sốc ở A7.

<span class="mau">Mẫu</span> This same [strength] also creates [problem].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Thu hẹp <small>20 từ</small>
{ .nhan #a3 }

> ==We demonstrate this phenomenon through== an analysis of 40 papers on gender and racial bias in generative AI resume screening.

*This phenomenon* gói A2. Rồi câu văn thu hẹp từ 'AI tạo sinh' xuống đúng 40 paper về một chủ đề.

</div>

<div class="cau" markdown>

**A4** Nghịch lý <small>19 từ</small>
{ .nhan #a4 }

> ==Although== these studies address ==the same broad research question== and rely on similar methods, they reach ==strikingly different conclusions==.

*Although* cộng với *same* và *similar* loại hết những lời giải thích dễ dãi: không phải vì hỏi khác nhau, cũng không phải vì làm khác hẳn nhau.

<span class="mau">Mẫu</span> Although these studies share [A] and [B], they reach different conclusions.
{ .dongmau }

</div>

<div class="cau" markdown>

**A5-A6** Cách làm <small>35, 30 từ</small>
{ .nhan #a5 }

> <b class="so">A5</b> ==To understand this divergence==, we adapt recent work on integrative experiment design from the social sciences, and decompose the evaluation designs in these papers into ==46 distinct dimensions== along which the studies exhibit considerable variation.
>
> <b class="so">A6</b> ==We then run== 762 counterfactual evaluations by combinatorially varying the evaluation design choices from these original papers ==to see how== conclusions shift under the reasonable alternatives adopted in other papers.

*To understand this divergence* nối thẳng từ A4. Hai câu là hai bước, mỗi bước một con số (46 chiều, 762 lần chạy). *Reasonable alternatives* rất quan trọng: chỉ thử những lựa chọn đã có người dùng thật.

</div>

<div class="cau" markdown>

**A7** Kết quả <small>25 từ</small>
{ .nhan #a7 }

> We find that results are ==remarkably fragile:== a different design choice changes the conclusion from the reproduced evaluations ==as much as 81% of the time==.

Tính từ *fragile* đứng trước, dấu hai chấm, rồi con số chứng minh cho tính từ đó. Nếu viết ngược lại, người đọc phải tự hiểu 81% là tốt hay xấu.

<span class="mau">Mẫu</span> Results are [adjective]: [number with a reference point].
{ .dongmau }

</div>

<div class="cau" markdown>

**A8** Bản lề <small>7 từ</small>
{ .nhan #a8 }

> ==However, this fragility is not always== idiosyncratic.

Bảy từ. *This fragility* gói A7, *not always* mở một lối ra. Sau câu này abstract chuyển từ tin xấu sang tin tốt.

<span class="mau">Mẫu</span> However, this [problem] is not always [adjective].
{ .dongmau }

</div>

<div class="cau" markdown>

**A9** Tia hy vọng <small>36 từ</small>
{ .nhan #a9 }

> ==In some settings==, we can train a model that predicts the result of unseen evaluation designs with a mean held-out predictive R² of 0.779, revealing that seemingly fragile evaluation results ==may still have== a learnable structure.

*In some settings* và *may still* giữ cho khẳng định đúng mức. Để ý số 0,779 ở đây lệch với 0,767 trong intro.

</div>

<div class="cau" markdown>

**A10-A11** Bài học và đề xuất <small>21, 16 từ</small>
{ .nhan #a10 }

> <b class="so">A10</b> ==Overall, these findings suggest that even== rigorous evaluations with reasonable design choices may provide surprisingly limited insight ==when considered in isolation==.
>
> <b class="so">A11</b> ==We therefore propose== large-scale retrospective sensitivity analyses and predictive evaluations as new goals for the field.

A10 nói bài học cho mọi người, không chỉ cho đề tài tuyển dụng. A11 dùng *therefore* để đề xuất nghe như kết luận tất yếu.

</div>

**Nhịp:** A8 chỉ có 7 từ, kẹp giữa câu 25 và 36 từ. Đây là ví dụ tốt nhất trong bộ này về câu ngắn làm bản lề.

## Introduction, từng đoạn

--8<-- "06-evaluation-artifacts.html"

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2612.15599v2#S1.p1.1) | Đánh giá AI tạo sinh khó hơn vì có quá nhiều lựa chọn thiết kế | Câu cuối nêu hậu quả: kết luận trái ngược |
| [2 ↗](https://arxiv.org/html/2612.15599v2#S1.p2.1) | Chọn lọc hồ sơ làm ví dụ, bốn lý do | Vậy hỏi gì về nó? |
| [3 ↗](https://arxiv.org/html/2612.15599v2#S1.p3.1) | Ba câu hỏi, mỗi câu kèm trả lời | Làm bằng cách nào? |
| [4 ↗](https://arxiv.org/html/2612.15599v2#S1.p4.1) | Khung phương pháp mượn từ khoa học xã hội | Khung có một khó khăn |
| [5 ↗](https://arxiv.org/html/2612.15599v2#S1.p5.1) | Cách vượt qua: lấy lựa chọn từ chính các paper cũ | Vậy ta có gì? |
| [6 ↗](https://arxiv.org/html/2612.15599v2#S1.p6.1) | Lưới thí nghiệm phản thực | Tổng kết |
| [7-11 ↗](https://arxiv.org/html/2612.15599v2#S1.p7.1) | Câu dẫn và bốn đóng góp | Khép bài |

## Văn phong

**Phễu có điểm dừng.** Đoạn 1 đi từ tầm quan trọng của việc đánh giá AI tạo sinh, qua so sánh với AI dự đoán để thấy vì sao khó hơn, tới tự do của người nghiên cứu và những kết luận trái ngược. Đoạn 2 dừng ở đúng một đề tài. Đoạn so sánh là một bước rẽ ngang có ích: nó giải thích cái khó đến từ đâu.

**Đánh số lý do.** *First*, *Second*, *Third*, *Finally* cho bốn lý do chọn ví dụ. Người phản biện khó hỏi "sao lại là đề tài này?".

**Hỏi rồi đáp ngay.** Đoạn 3 không dồn ba câu hỏi vào một chỗ. Mỗi câu hỏi có câu trả lời ngắn đi kèm, rồi câu trả lời đó sinh ra câu hỏi kế tiếp.

**Hình ảnh mượn đúng chỗ.** Vườn có nhiều lối rẽ (*garden of forking paths*) là hình ảnh quen trong thống kê, giúp hiểu ngay ý lựa chọn nhỏ dẫn tới kết quả khác.

## Chỗ còn khó đọc

- Bốn đóng góp (đoạn 8-11) gần như lặp lại abstract.
- Đoạn 4 kể một ví dụ của lĩnh vực khác (làm việc nhóm). Có ích cho người mới, nhưng làm đứt mạch.
- Chỉ số R² là 0,779 ở abstract nhưng 0,767 ở intro ([I11.2](https://arxiv.org/html/2612.15599v2#S1.I1.i4.p1.1)). Lỗi nhỏ, nhưng người đọc kỹ sẽ thấy.
- Số liệu trên arXiv (762 thí nghiệm, 81%) khác với phần giới thiệu của NeurIPS (1.134 và 26%). Xem bản chính thức trước khi trích.

## Thử áp dụng

Khi chọn một case study, viết ngay sau đó:

> *[Đề tài] is a useful test case for three reasons. First, ... Second, ... Third, ...*
