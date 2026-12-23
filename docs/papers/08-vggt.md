# VGGT: Visual Geometry Grounded Transformer

[arXiv:2503.11651](https://arxiv.org/abs/2503.11651) · CVPR 2025, Best Paper · CV

<small>**Tác giả:** Jianyuan Wang, Minghao Chen, Nikita Karaev, Andrea Vedaldi, Christian Rupprecht, David Novotny<br>**Giấy phép bài gốc:** [giấy phép phân phối của arXiv (giữ mọi quyền khác)](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). Abstract trích theo CC0 của arXiv. Lời phân tích là của trang này.</small>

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

Bấm **Mở bản gốc tại đây** để đọc nguyên văn đoạn đó, tải trực tiếp từ arXiv. Đọc bản gốc trước, rồi mới đọc phần mổ xẻ. Số ở đầu mỗi dòng là số câu trong đoạn.

<div class="cau" markdown>

**[Đoạn 1 ↗](https://arxiv.org/html/2503.11651v1#S1.p1.1)** Bài toán trong một câu, rồi lịch sử: hình học trước, học máy lấn dần <small>5 câu, 109 từ</small>
{ .nhan #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p1.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>bài toán, trong một câu</span></li>
<li><b>2</b><span>cách truyền thống</span></li>
<li><b>3</b><span>học máy giúp được phần nào</span></li>
<li><b>4</b><span>hai bên ngày càng gắn chặt</span></li>
<li><b>5</b><span><em>Even so</em>: vẫn phức tạp và tốn kém</span></li>
</ul>

Lịch sử cả lĩnh vực trong bốn câu. Bí quyết là mỗi câu một mốc, và các mốc cùng chạy về một phía.

<span class="mau">Khung đoạn</span> We consider the problem of [task]. Traditionally, [approach A]. [Approach B] has helped with [part]. The two have grown closer: [example]. Even so, [A] still [cost].
{ .dongmau }

<small>**Nối sang đoạn sau:** Câu cuối: hình học vẫn còn đó và tốn kém</small>

</div>

<div class="cau" markdown>

**[Đoạn 2 ↗](https://arxiv.org/html/2503.11651v1#S1.p2.1)** Câu hỏi: bỏ hẳn hình học được chưa? Những bước đầu và giới hạn của chúng <small>2 câu, 61 từ</small>
{ .nhan #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p2.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>câu hỏi nghiên cứu</span></li>
<li><b>2</b><span>bước đầu đã có, và hai giới hạn của nó</span></li>
</ul>

Câu 2 vừa khen (*promising results in this direction*) vừa chỉ ra chỗ dừng. Công trình trước thành bậc thang, không thành đối thủ.

<span class="mau">Khung đoạn</span> As [trend], we ask if [old component] can be dropped entirely. Recent work such as [A] has shown promising results, but it [limit 1] and [limit 2].
{ .dongmau }

<small>**Nối sang đoạn sau:** Đi tiếp bước nữa</small>

</div>

<div class="cau" markdown>

**[Đoạn 3 ↗](https://arxiv.org/html/2503.11651v1#S1.p3.1)** VGGT làm được gì, nhanh ra sao, khác gì <small>6 câu, 108 từ</small>
{ .nhan #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p3.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đi tiếp một bước</span></li>
<li><b>2</b><span>tên, loại, đầu vào</span></li>
<li><b>3</b><span>đầu ra</span></li>
<li><b>4</b><span>nhanh, 10 từ</span></li>
<li><b>5</b><span>tốt, 10 từ</span></li>
<li><b>6</b><span>khác các bài trước ở đâu</span></li>
</ul>

Câu 3 đến 5 giữ nguyên chủ ngữ (*VGGT, It, it*), nên ba thông tin đi liền một mạch. Hai câu ngắn nhất dành cho hai điều đáng khoe nhất.

<span class="mau">Khung đoạn</span> We take a further step towards [goal]. We introduce [Name], which [does what] from [input]. It predicts [outputs]. It does so in [time]. Remarkably, it often outperforms [alternatives]. This departs from [prior work], which still needs [cost].
{ .dongmau }

<small>**Nối sang đoạn sau:** Chắc phải thiết kế đặc biệt?</small>

</div>

<div class="cau" markdown>

**[Đoạn 4 ↗](https://arxiv.org/html/2503.11651v1#S1.p4.1)** Không: transformer gần như tiêu chuẩn, cộng nhiều dữ liệu <small>5 câu, 124 từ</small>
{ .nhan #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p4.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>không cần mạng đặc biệt</span></li>
<li><b>2</b><span><em>Instead</em>: dùng transformer gần như tiêu chuẩn</span></li>
<li><b>3</b><span>cùng khuôn với GPT, CLIP...</span></li>
<li><b>4</b><span>những mô hình đó rất đa dụng</span></li>
<li><b>5</b><span><em>Similarly</em>: mô hình này cũng vậy</span></li>
</ul>

Một phép loại suy ba bước: giống họ về cách làm, họ đa dụng, nên ta cũng đa dụng. Rồi đưa bằng chứng.

<small>**Nối sang đoạn sau:** Có ai làm giống vậy chưa?</small>

</div>

<div class="cau" markdown>

**[Đoạn 5 ↗](https://arxiv.org/html/2503.11651v1#S1.p5.1)** So với mô hình 3D lớn khác: họ làm một việc, đây làm tất cả <small>5 câu, 102 từ</small>
{ .nhan #i5 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p5.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đã có những mô hình 3D lớn</span></li>
<li><b>2</b><span><em>However</em>: mỗi cái chỉ làm một việc</span></li>
<li><b>3</b><span><em>In contrast</em>: bài này làm tất cả</span></li>
<li><b>4</b><span>học chung còn tốt hơn</span></li>
<li><b>5</b><span>thêm một phát hiện phụ</span></li>
</ul>

Ba câu đầu là một khuôn định vị rất gọn: có gì, thiếu gì, mình khác gì.

<span class="mau">Khung đoạn</span> There are several recent [systems], including [A] and [B]. However, they focus on [single task]. In contrast, [Name] [does all of them] together.
{ .dongmau }

<small>**Nối sang đoạn sau:** Tổng kết</small>

</div>

<div class="cau" markdown>

**[Đoạn 6 ↗](https://arxiv.org/html/2503.11651v1#S1.p6.1)** Ba đóng góp, viết liền trong một đoạn <small>3 câu, 111 từ</small>
{ .nhan #i6 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p6.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>đóng góp một: dự đoán mọi thứ</span></li>
<li><b>2</b><span>đóng góp hai: dùng được ngay</span></li>
<li><b>3</b><span>đóng góp ba: thêm tối ưu thì tốt nhất</span></li>
</ul>

Ba mức tăng dần: làm được, dùng được ngay, và nếu cần thì còn tốt hơn nữa.

<small>**Nối sang đoạn sau:** Công bố mã nguồn</small>

</div>

<div class="cau" markdown>

**[Đoạn 7 ↗](https://arxiv.org/html/2503.11651v1#S1.p7.1)** Mã nguồn, kỳ vọng <small>2 câu, 39 từ</small>
{ .nhan #i7 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p7.1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b><span>công bố mã nguồn</span></li>
<li><b>2</b><span>kỳ vọng</span></li>
</ul>

Câu 2 nói chung chung, bỏ được.

</div>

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
