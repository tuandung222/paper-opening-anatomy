# VGGT: Visual Geometry Grounded Transformer

[arXiv:2503.11651](https://arxiv.org/abs/2503.11651) · CVPR 2025, Best Paper · CV

**Đọc bài này để học:** cách viết cho một ý tưởng đơn giản: để sự đơn giản tự nói, không phải bào chữa.

## Abstract, từng câu

??? quote "Đọc cả abstract một mạch trước đã"
    We present VGGT, a feed-forward neural network that directly infers all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views. This approach is a step forward in 3D computer vision, where models have typically been constrained to and specialized for single tasks. It is also simple and efficient, reconstructing images in under one second, and still outperforming alternatives that require post-processing with visual geometry optimization techniques. The network achieves state-of-the-art results in multiple 3D tasks, including camera parameter estimation, multi-view depth estimation, dense point cloud reconstruction, and 3D point tracking. We also show that using pretrained VGGT as a feature backbone significantly enhances downstream tasks, such as non-rigid point tracking and feed-forward novel view synthesis.

<div class="cau" markdown>

**A1** Đóng góp <small>37 từ</small>
{ .nhan #a1 }

> ==We present VGGT==, a feed-forward neural network ==that directly infers== all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, ==from one, a few, or hundreds== of its views.

Khuôn chuẩn của câu giới thiệu phương pháp: tên, loại, làm gì, từ đầu vào nào. *Directly* là từ quan trọng nhất, vì các cách cũ đều phải tối ưu thêm. Cuối câu, *one, a few, or hundreds* tăng dần.

<span class="mau">Mẫu</span> We present [Name], a [type] that directly [does X] from [input].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Vì sao đáng kể <small>22 từ</small>
{ .nhan #a2 }

> This approach ==is a step forward in== 3D computer vision, where models ==have typically been constrained to== and specialized for single tasks.

*This approach* nối từ A1. Mệnh đề *where models have typically been...* đưa bối cảnh vào nửa sau của câu, nên không tốn một câu riêng.

<span class="mau">Mẫu</span> This is a step forward in [field], where [methods] have typically been limited to [scope].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Ưu điểm phụ <small>24 từ</small>
{ .nhan #a3 }

> ==It is also simple and efficient==, reconstructing images in under one second, ==and still outperforming== alternatives that require post-processing with visual geometry optimization techniques.

*Also* cộng thêm ưu điểm, *and still* chặn suy nghĩ 'nhanh thì chắc kém'. *Under one second* là con số ai cũng cảm nhận được.

</div>

<div class="cau" markdown>

**A4** Kết quả <small>24 từ</small>
{ .nhan #a4 }

> The network ==achieves state-of-the-art results in== multiple 3D tasks, including camera parameter estimation, multi-view depth estimation, dense point cloud reconstruction, and 3D point tracking.

Bốn bài toán liệt kê thẳng, không tính từ. Khi kết quả đã mạnh, danh sách tự nói thay.

</div>

<div class="cau" markdown>

**A5** Dùng tiếp được <small>25 từ</small>
{ .nhan #a5 }

> ==We also show that== using pretrained VGGT as a feature backbone ==significantly enhances== downstream tasks, such as non-rigid point tracking and feed-forward novel view synthesis.

*We also show* mở rộng giá trị: mô hình còn làm nền cho việc khác. Abstract kết bằng tương lai chứ không bằng bảng điểm.

</div>

**Nhịp:** chỉ 5 câu, 132 từ, ngắn nhất trong 13 bài. Không câu nào chỉ dành để nêu bối cảnh. Cách này hợp khi người đọc đã biết rõ bài toán.

## Introduction, từng đoạn

--8<-- "08-vggt.html"

Bấm số đoạn để mở đúng đoạn đó trên arXiv, rồi đọc song song với phần phân tích.

| Đoạn | Nhiệm vụ | Móc sang đoạn sau |
|---|---|---|
| [1 ↗](https://arxiv.org/html/2503.11651v1#S1.p1.1) | Bài toán trong một câu, rồi lịch sử: hình học trước, học máy lấn dần | Câu cuối: hình học vẫn còn đó và tốn kém |
| [2 ↗](https://arxiv.org/html/2503.11651v1#S1.p2.1) | Câu hỏi: bỏ hẳn hình học được chưa? Những bước đầu và giới hạn của chúng | Đi tiếp bước nữa |
| [3 ↗](https://arxiv.org/html/2503.11651v1#S1.p3.1) | VGGT làm được gì, nhanh ra sao, khác gì | Chắc phải thiết kế đặc biệt? |
| [4 ↗](https://arxiv.org/html/2503.11651v1#S1.p4.1) | Không: transformer gần như tiêu chuẩn, cộng nhiều dữ liệu | Có ai làm giống vậy chưa? |
| [5 ↗](https://arxiv.org/html/2503.11651v1#S1.p5.1) | So với mô hình 3D lớn khác: họ làm một việc, đây làm tất cả | Tổng kết |
| [6 ↗](https://arxiv.org/html/2503.11651v1#S1.p6.1) | Ba đóng góp, viết liền trong một đoạn | Công bố mã nguồn |
| [7 ↗](https://arxiv.org/html/2503.11651v1#S1.p7.1) | Mã nguồn, kỳ vọng | Khép bài |

## Văn phong

**Lịch sử có hướng đi.** Đoạn 1 dùng các mốc nối nhau: *Traditionally*, *often*, *increasingly tight*, *Even so*. Đó không phải danh sách trích dẫn, mà là một xu thế đang chạy về phía bài này. Vì vậy câu hỏi ở đoạn 2 nghe như bước kế tiếp tự nhiên.

**Câu ngắn đặt ở chỗ đáng khoe.** Sau hai câu 31 và 19 từ là hai câu liên tiếp 10 từ ([I3.4](https://arxiv.org/html/2503.11651v1#S1.p3.1) và [I3.5](https://arxiv.org/html/2503.11651v1#S1.p3.1)): chạy một lượt, vài giây; và thường hơn cả cách tối ưu. Điểm mạnh nhất được nói bằng câu ngắn nhất.

**So sánh đúng một chiều mỗi lần.** Với nhóm cũ: họ cần tối ưu phía sau. Với mô hình 3D lớn: họ chỉ làm một việc. Không có câu nào liệt kê năm khác biệt cùng lúc.

**Biến cái thường thành luận điểm.** Đoạn 4 nói *không cần* thiết kế mạng đặc biệt. Điều dễ bị chê là thiếu mới được trình bày như một phát hiện, rồi đặt cạnh GPT, CLIP, DINO.

## Chỗ còn khó đọc

- Danh sách đầu ra (camera, depth, point map, track) và cụm *một, vài, hàng trăm* ảnh xuất hiện lặp lại nhiều lần trong abstract và intro.
- Đoạn 6 gộp ba đóng góp vào ba câu liền nhau (50, 26 và 35 từ). Xuống dòng từng ý sẽ dễ quét hơn.

## Thử áp dụng

Viết đoạn lịch sử bằng bốn mốc, mỗi mốc một câu:

> *Traditionally, [cách A]. [Cách B] has helped with [phần việc]. The two have grown closer: [ví dụ]. Even so, [cách A] still [chi phí]. We ask whether it is needed at all.*
