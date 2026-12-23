# How much do language models memorize?

[arXiv:2505.24832](https://arxiv.org/abs/2505.24832) · ICML 2026, Honorable Mention · LLM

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

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2505.24832v3#S1.p1.1) | Đặt hai con số cạnh nhau: mô hình 32GB, dữ liệu 7TB | Vậy nó nhớ được bao nhiêu? |
| [2 ↗](https://arxiv.org/html/2505.24832v3#S1.p2.1) | Hai cách nghiên cứu hiện có | Đoạn sau xét kỹ cách thứ nhất |
| [3 ↗](https://arxiv.org/html/2505.24832v3#S1.p3.1) | Vì sao sinh ra được chưa chắc là đã thuộc, kết bằng ví dụ phép cộng | Cần định nghĩa khác |
| [4 ↗](https://arxiv.org/html/2505.24832v3#S1.p4.1) | Định nghĩa mới bằng độ nén, tách hai thành phần | Đo thử xem |
| [5 ↗](https://arxiv.org/html/2505.24832v3#S1.p5.1) | Thử trên chuỗi ngẫu nhiên, ra con số | Còn văn bản thật? |
| [6 ↗](https://arxiv.org/html/2505.24832v3#S1.p6.1) | Văn bản thật: đầy rồi mới khái quát | Dùng được gì? |
| [7 ↗](https://arxiv.org/html/2505.24832v3#S1.p7.1) | Quy luật dự đoán | Khép bài |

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
