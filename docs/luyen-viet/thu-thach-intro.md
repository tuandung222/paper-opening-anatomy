# Thử thách: viết lại 13 introduction

Mỗi bài dưới đây chia sẵn thành năm đoạn. Mỗi đoạn có **dữ kiện** và **khung**. Việc của bạn là viết một introduction ngắn bằng tiếng Anh, khoảng 200-250 từ, chưa nhìn bản gốc.

1. Đọc dữ kiện cả năm đoạn trước, rồi mới viết. Đặt giờ 30 phút.
2. Mở **Bản viết mẫu**. Trang này viết nó từ dữ kiện của bài, **không phải lời của tác giả**, và cũng không phải đáp án duy nhất.
3. Mở **Bản gốc và so sánh**, tìm một chỗ bạn viết hay hơn và một chỗ họ viết hay hơn.

Chữ bạn gõ chỉ lưu trong trình duyệt này, không gửi đi đâu.

Bản gốc dài gấp nhiều lần, có trích dẫn và chi tiết kỹ thuật. Trang này không chép lại mà mở thẳng từ arXiv, vì [bản quyền thuộc về tác giả](../nguon.md). Khi so sánh, hãy xem *mỗi đoạn làm việc gì*, đừng so độ dài.

Ba khung nằm ở trang [Khuôn introduction](../nghe-thuat/introduction.md#khung-ien). Chưa quen thì làm [thử thách abstract](thu-thach.md) trước.

| Mức | Bài |
|---|---|
| **1. Gần như vừa khung** | [Does RL Really](#bai-2), [D4RT](#bai-9), [Motion Attribution](#bai-10), [Superposition](#bai-12) |
| **2. Đổi vài đoạn** | [Safety Alignment](#bai-1), [Flexibility Trap](#bai-3), [Lost in Conversation](#bai-4), [VGGT](#bai-8), [Why Diffusion](#bai-11), [1000 Layers](#bai-13) |
| **3. Dựng lại cả khung** | [How much memorize](#bai-5), [Evaluation Artifacts](#bai-6), [Roll the dice](#bai-7) |

## Tự chấm

- [ ] Chép riêng câu đầu của năm đoạn, đọc liền vẫn thành một câu chuyện
- [ ] Cuối đoạn 2, người đọc biết rõ câu hỏi hoặc chỗ còn thiếu
- [ ] Công trình trước được tóm bằng một điểm chung, không chỉ liệt kê
- [ ] Mọi con số đều đúng với dữ kiện, và có mốc để so
- [ ] Đóng góp viết thành kết luận, không viết thành công việc

## Mức 1. Gần như vừa khung

### Bài 2. Does RL Really { #bai-2 }

Khung **bài phát hiện**, đã chỉnh. Đoạn 4 bỏ câu đặt tên, vì bài gốc không đặt tên cho hiện tượng này.

**Đoạn 1. Niềm tin.** Các mô hình suy luận như OpenAI-o1 và DeepSeek-R1 tiến nhanh nhờ RLVR, tức học tăng cường với phần thưởng máy tự chấm được. Nhiều người tin RLVR giúp mô hình tự tìm ra cách suy luận mới, vì học tăng cường từng làm được vậy trong các trò chơi như Go.

> [Sự thật về lĩnh vực]. It is widely believed that [niềm tin], because [lý do nghe hợp lý].

**Đoạn 2. Câu hỏi.** Niềm tin này chưa được xem xét kỹ. Điểm trung bình với ít lần thử có thể đánh giá thấp khả năng thật của mô hình.

> Yet [điều chưa ai kiểm tra]. [Vì sao cách đo quen thuộc chưa trả lời được]. We therefore ask: [câu hỏi]?

**Đoạn 3. Cách kiểm tra.** Dùng *pass@k*: cho mỗi mô hình thử k lần, đúng một lần là tính giải được. So mô hình gốc với mô hình sau RLVR.

> To answer this question, we [cách làm]. This design lets us [phân biệt được điều gì].

**Đoạn 4. Kết quả và lý do.** Ít lần thử thì RLVR hơn. Nhiều lần thử thì mô hình gốc vượt, ở mọi benchmark và mọi họ mô hình. Đường suy luận của mô hình RLVR vốn đã có trong mô hình gốc.

> We find that [kết quả ngược]: [con số hoặc mốc so sánh]. The reason is that [cơ chế].

**Đoạn 5. Đóng góp và thông điệp.** Phạm vi giải được hẹp đi. Các thuật toán RLVR cho kết quả gần như nhau. Distillation thì mở rộng được phạm vi. Cần cách huấn luyện tốt hơn, ví dụ khám phá tốt hơn.

> In short, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. These results suggest that [thông điệp].

<textarea class="viet" data-bai="intro-2" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 2" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (244 từ)"
    > <b class="so">1</b> Reasoning models such as OpenAI-o1 and DeepSeek-R1 owe much of their progress to RLVR, a form of reinforcement learning that rewards answers a program can check. ==It is widely believed that== RLVR teaches models new ways to reason, ==because== reinforcement learning has found new strategies in games such as Go.
    >
    > <b class="so">2</b> ==Yet== the evidence for this belief is thin. A higher average score may only mean that a model finds a known solution sooner, not that it can solve more problems. ==We therefore ask==: does RLVR add new abilities, or does it make better use of those the base model already has?
    >
    > <b class="so">3</b> ==To answer this question, we== give base and RLVR-trained models many attempts at each problem, and count it as solved if any attempt is correct. ==This design lets us== separate what a model can solve from what it solves on the first try.
    >
    > <b class="so">4</b> ==We find that== the advantage reverses as attempts increase: RLVR models win with few attempts, but base models win with many, on every benchmark and model family we test. ==The reason is that== the reasoning paths of RLVR models already exist in the base model, and training only makes them easier to sample.
    >
    > <b class="so">5</b> ==In short, we show that== current RLVR often narrows the range of solvable problems, that different RLVR algorithms behave alike, ==and== that distillation, by contrast, can widen this range. ==These results suggest that== going beyond the base model will take better training methods, starting with better exploration.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2504.13837v5#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc dành hẳn một đoạn giải thích vì sao phải đổi thước đo (đoạn 3). Bản mẫu chỉ có hai câu, nên người đọc khó tính sẽ hỏi thêm.
    - Bốn phát hiện của bản gốc thành bốn đoạn, mỗi đoạn mở bằng một câu kết luận. Bản mẫu gộp vào một câu: gọn hơn, nhưng khó trích lại hơn.
    - Cả hai đều dùng câu hỏi hai vế: khả năng mới, hay dùng tốt hơn cái đã có. Đọc câu hỏi là biết hai kết cục có thể xảy ra.

    Tác giả bản gốc: Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Yang Yue, Shiji Song, Gao Huang. [Mở ở arXiv ↗](https://arxiv.org/html/2504.13837v5#S1.p1.1) · [Phân tích từng đoạn](../papers/02-rlvr.md#introduction-tung-oan)

### Bài 9. D4RT { #bai-9 }

Khung **bài phương pháp**.

**Đoạn 1. Bài toán.** Muốn hiểu video phải biết vật ở đâu và chuyển động ra sao. Cách dựng 3D truyền thống cố lấy hình khối của mọi thứ cùng một lúc, không hợp với cảnh động.

> [Bài toán, và vì sao nó đáng làm]. [Cách làm quen thuộc]. That approach suits [trường hợp dễ], but [trường hợp khó].

**Đoạn 2. Vì sao chưa giải được.** MegaSaM ghép nhiều mô hình có sẵn, rồi tối ưu tốn kém. VGGT dùng một bộ giải mã riêng cho mỗi loại đầu ra. Cả hai không nối được điểm trên phần đang chuyển động.

> Prior work either [nhóm 1] or [nhóm 2]. Both [điểm chung], and neither can [điều còn thiếu].

**Đoạn 3. Ý tưởng.** D4RT là mô hình feedforward. Mã hóa cả video thành một biểu diễn, rồi trả lời từng câu hỏi về một điểm trong không gian và thời gian.

> We introduce [tên], a [loại] that [làm gì]. The key idea is to [một động từ]. [Tên] first [bước 1], then [bước 2].

**Đoạn 4. Kết quả.** Tốt nhất về dựng lại và theo dõi cảnh động, nhanh hơn và chính xác hơn các cách trước. Intro gốc không có con số.

> On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. The gain comes from [nguồn của kết quả].

**Đoạn 5. Đóng góp và ý nghĩa.** Một giao diện cho tương ứng điểm, đám mây điểm, độ sâu và camera. Theo dõi được mọi điểm ảnh trong video.

> In summary, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. [Ý nghĩa rộng hơn].

<textarea class="viet" data-bai="intro-9" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 9" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (207 từ)"
    > <b class="so">1</b> To understand a video, a system must know where things are and how they move. Most reconstruction methods try to recover the geometry of the whole scene at once. ==That approach suits== scenes that stay still, ==but== it fits poorly when objects move.
    >
    > <b class="so">2</b> ==Prior work either== combines several ready-made models and then runs costly optimization, as in MegaSaM, ==or== trains a separate decoder for each output, as in VGGT. ==Both== split the problem into parts, ==and neither can== match points on moving objects.
    >
    > <b class="so">3</b> ==We introduce== D4RT, ==a== feedforward model ==that== reconstructs a moving scene by answering questions about single points. ==The key idea is to== query points on demand instead of decoding every frame. D4RT ==first== encodes the whole video into one representation, ==then== answers each query independently.
    >
    > <b class="so">4</b> ==On== dynamic reconstruction and tracking, D4RT improves both speed and accuracy ==compared with== existing methods. ==The gain comes from== the query design, which decodes only the points that are needed.
    >
    > <b class="so">5</b> ==In summary, we show that== point queries are enough for full 4D reconstruction, that one interface can return correspondence, point clouds, depth ==and== cameras, and that the same decoder can follow every pixel in a video. A moving scene may not need many specialized parts, only the right question.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2512.08924v2#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc mở bằng một câu hỏi dí dỏm rồi bác luôn cách hỏi đó. Bản mẫu mở hiền hơn, dễ hiểu nhưng khó nhớ hơn.
    - Bản gốc còn xét SpatialTrackerV2, vốn có xử lý chuyển động nhưng phải tinh chỉnh lặp tốn kém. Bản mẫu bỏ qua, nên thiếu đối thủ gần nhất. Người phản biện sẽ hỏi ngay.
    - Cả hai đều thiếu con số ở phần kết quả. Nếu là bài của bạn, hãy thêm.

    Tác giả bản gốc: Chuhan Zhang, Guillaume Le Moing, Skanda Koppula, Ignacio Rocco, Liliane Momeni, Junyu Xie, Shuyang Sun, Rahul Sukthankar, Joëlle K. Barral, Raia Hadsell, Zoubin Ghahramani, Andrew Zisserman, Junlin Zhang, Mehdi S. M. Sajjadi. [Mở ở arXiv ↗](https://arxiv.org/html/2512.08924v2#S1.p1.1) · [Phân tích từng đoạn](../papers/09-d4rt.md#introduction-tung-oan)

### Bài 10. Motion Attribution { #bai-10 }

Khung **bài phương pháp**, đã chỉnh. Đoạn 2 đổi từ *hai nhóm công trình* sang *ba khó khăn*, vì trước đó gần như chưa ai làm cho video. Đoạn 4 đổi câu cuối để nói về lượng dữ liệu.

**Đoạn 1. Bài toán.** Chưa rõ dữ liệu huấn luyện nào tạo ra chuyển động trong video sinh ra. Các cách truy nguồn dữ liệu trước đây tập trung vào ảnh, chỉ giải thích được nội dung tĩnh.

> [Bài toán, và vì sao nó đáng làm]. [Cách làm quen thuộc]. That approach suits [trường hợp dễ], but [trường hợp khó].

**Đoạn 2. Vì sao chưa giải được.** Ba khó khăn: khoanh đúng vùng chuyển động, tính gradient trên chuỗi nhiều khung hình, nắm được quan hệ theo thời gian. Nếu bê thẳng cách cũ sang video, chuyển động bị lẫn vào hình ảnh.

> Moving to [bối cảnh mới] brings three difficulties: [1], [2], and [3]. Without solving them, [hậu quả].

**Đoạn 3. Ý tưởng.** Motive tính gradient có mặt nạ theo chuyển động, dùng xấp xỉ để chạy được ở quy mô lớn. Điểm số dùng để chọn clip cho fine-tune.

> We introduce [tên], a [loại] that [làm gì]. The key idea is to [một động từ]. [Tên] first [bước 1], then [bước 2].

**Đoạn 4. Kết quả.** Trên VBench, video mượt và động hơn; hơn các cách truy nguồn không xét chuyển động. Chỉ dùng 10% dữ liệu mà ngang hoặc hơn fine-tune trên toàn bộ.

> On [bài toán], [cách làm] [kết quả] compared with [mốc so sánh]. With only [nguồn lực ít hơn], it [kết quả].

**Đoạn 5. Đóng góp và ý nghĩa.** Tách được ảnh hưởng tới chuyển động khỏi hình ảnh. Chạy được với mô hình và dữ liệu lớn. Ít clip nhưng chọn kỹ là đủ.

> In summary, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. [Ý nghĩa rộng hơn].

<textarea class="viet" data-bai="intro-10" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 10" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (213 từ)"
    > <b class="so">1</b> When a video model moves an object badly, we would like to know which training clips taught it to. Most attribution methods were built for images. ==That approach suits== static content, ==but== a single frame says nothing about speed or direction.
    >
    > <b class="so">2</b> ==Moving to== video ==brings three difficulties==: finding the regions that move, computing gradients over many frames, ==and== capturing change over time. ==Without solving them==, attribution explains how a clip looks rather than how it moves.
    >
    > <b class="so">3</b> ==We introduce== Motive, ==an== attribution method ==that== traces generated motion back to the clips behind it. ==The key idea is to== weight gradients by motion, so that moving regions count more than still ones. Motive ==first== scores training clips by their influence on motion, ==then== uses the scores to choose clips for fine-tuning.
    >
    > <b class="so">4</b> ==On== VBench, fine-tuning on clips chosen by Motive gives smoother and more dynamic videos ==compared with== attribution that ignores motion. ==With only== 10% of the data, ==it== matches or exceeds fine-tuning on the full dataset.
    >
    > <b class="so">5</b> ==In summary, we show that== motion can be traced separately from appearance, that the method scales to large models ==and== datasets, and that a small, well-chosen set of clips can be enough. Choosing clips by their motion gives model builders a direct way to improve how their videos move.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2601.08828v2#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc đặt câu hỏi nghiên cứu tách riêng, ngay sau đoạn 1. Bản mẫu không hỏi thành lời, nên mục tiêu mờ hơn.
    - Bản gốc dùng nhãn đầu đoạn như *Why it matters* và *Our method*. Người đọc lướt sẽ tìm nhanh hơn.
    - Bản gốc liệt kê bốn đóng góp, ba ý đầu viết theo kiểu công việc. Bản mẫu viết thành kết luận, đọc xong biết ngay đã tìm ra gì.

    Tác giả bản gốc: Xindi Wu, Despoina Paschalidou, Jun Gao, Antonio Torralba, Laura Leal-Taixé, Olga Russakovsky, Sanja Fidler, Jonathan Lorraine. [Mở ở arXiv ↗](https://arxiv.org/html/2601.08828v2#S1.p1.1) · [Phân tích từng đoạn](../papers/10-motion-attribution.md#introduction-tung-oan)

### Bài 12. Superposition { #bai-12 }

Khung **bài giải thích**.

**Đoạn 1. Quy luật.** Mô hình ngôn ngữ càng lớn thì loss càng giảm theo quy luật lũy thừa. Quy luật này dẫn đường cho việc xây mô hình ngày càng lớn. Nguồn gốc chưa rõ.

> [Quy luật quan sát được]. [Quy luật đó đang được dùng vào việc gì]. Why it holds, however, remains unclear.

**Đoạn 2. Lời giải thích cũ.** Lời giải thích cũ: mô hình lớn xấp xỉ hàm tốt hơn, hoặc học được nhiều kỹ năng hơn. Chúng cần dữ liệu cũng theo quy luật lũy thừa. Mô hình thật phải nhét hơn 50.000 token vào không gian vài nghìn chiều.

> Existing explanations point to [nguyên nhân thường được nêu]. They work when [điều kiện], but [thực tế khác thế nào].

**Đoạn 3. Giả thuyết.** Superposition: biểu diễn nhiều đặc trưng hơn số chiều. Ví dụ sáu đặc trưng, ba chiều: giữ ba cái hay gặp nhất và bỏ phần còn lại, hoặc giữ nhiều hơn nhưng chồng lên nhau.

> We propose that [giả thuyết]. Consider [ví dụ nhỏ nhất]. [Điều xảy ra trong ví dụ].

**Đoạn 4. Kiểm tra.** Dùng một mô hình thu nhỏ (*toy model*), chỉnh được mức superposition. Yếu: loss chỉ theo quy luật lũy thừa khi tần suất đặc trưng cũng vậy. Mạnh: loss tỉ lệ nghịch với số chiều, với nhiều loại dữ liệu. Mô hình thật giống trường hợp mạnh.

> We test this account by [cách làm, có một thứ chỉnh được]. When [điều kiện yếu], [kết quả 1]; when [điều kiện mạnh], [kết quả 2]. Real [hệ thống] fall in the second case.

**Đoạn 5. Được gì.** Giải thích vì sao quy luật xuất hiện ở nhiều họ mô hình. Gợi ý khi nào quy luật cải thiện được, khi nào nó sẽ gãy.

> This account explains [hiện tượng] and predicts [điều kiểm chứng được]. It also tells us [điều có ích cho người làm].

<textarea class="viet" data-bai="intro-12" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 12" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (220 từ)"
    > <b class="so">1</b> As language models grow, their loss falls along a smooth power law. Developers rely on this pattern when they decide to build a larger model. ==Why it holds, however, remains unclear==.
    >
    > <b class="so">2</b> ==Existing explanations point to== larger models fitting functions better or learning more skills. ==They work when== the data itself follows a power law, ==but== they say little about a limit that real models face: fitting more than fifty thousand tokens into a few thousand dimensions.
    >
    > <b class="so">3</b> ==We propose that== the pattern comes from superposition, in which a model stores more features than it has dimensions. ==Consider== six features and a space with three dimensions. A model can keep the three most common features and drop the rest, or it can keep more of them and accept some overlap.
    >
    > <b class="so">4</b> ==We test this account by== training a toy model in which superposition can be turned up or down. ==When== superposition is weak, loss obeys a power law only ==when== feature frequencies do; when superposition is strong, loss falls in inverse proportion to the dimension for many kinds of data. ==Real== language models ==fall in the second case==.
    >
    > <b class="so">5</b> ==This account explains== why the pattern appears across so many model families ==and predicts== how loss should fall as models get wider. ==It also tells us== where to look when the pattern begins to break.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2505.10465v4#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc mãi tới đoạn 4 mới nói bài này làm gì, sau hơn nửa số từ. Bản mẫu nói ở đoạn 3.
    - Bản gốc đóng khung câu hỏi nghiên cứu và phần đóng góp. Bản mẫu không có khung nào, nên khó lướt hơn.
    - Ví dụ sáu đặc trưng, ba chiều có ở cả hai bản. Bản gốc kèm hình, nên hiểu nhanh hơn nhiều.

    Tác giả bản gốc: Yizhou Liu, Ziming Liu, Jeff Gore. [Mở ở arXiv ↗](https://arxiv.org/html/2505.10465v4#S1.p1.1) · [Phân tích từng đoạn](../papers/12-superposition.md#introduction-tung-oan)

## Mức 2. Đổi vài đoạn

### Bài 1. Safety Alignment { #bai-1 }

Khung **bài giải thích**, đã chỉnh. Bài này là **chẩn đoán**: nhiều triệu chứng, một nguyên nhân. Đoạn 1 kể triệu chứng thay vì quy luật. Bỏ đoạn *lời giải thích cũ*, thay bằng tên gọi của nguyên nhân. Đoạn cuối thêm cách chữa.

**Đoạn 1. Triệu chứng.** Mô hình ngôn ngữ được huấn luyện để từ chối yêu cầu gây hại. Nhưng nhiều cách phá rất khác nhau đều thành công: câu nhập được tối ưu, vài bước fine-tune, đổi thiết lập giải mã.

> [Cách làm hiện nay]. Yet [các triệu chứng]. Why [chúng có điểm chung gì] remains unclear.

**Đoạn 2. Nguyên nhân và tên.** Căn chỉnh chủ yếu chỉ đổi vài token đầu của câu trả lời. Tên: *shallow safety alignment*.

> We argue that these failures share one cause: [nguyên nhân]. We call this problem [tên].

**Đoạn 3. Ví dụ nhỏ nhất.** Nếu câu trả lời bị ép mở đầu bằng lời đồng ý, mô hình dễ viết tiếp theo hướng đó.

> Consider [ví dụ nhỏ nhất]. [Điều xảy ra trong ví dụ].

**Đoạn 4. Kiểm tra.** So mô hình đã căn chỉnh với mô hình chưa căn chỉnh: khác nhau chủ yếu ở vài token đầu. Điền sẵn lời từ chối thì mô hình chưa căn chỉnh cũng an toàn ngang. Giải thích được cả bốn kiểu tấn công.

> We test this account by [cách làm]. [Kết quả, kèm bằng chứng mạnh nhất]. This account explains [các triệu chứng ở đoạn 1].

**Đoạn 5. Cách chữa và thông điệp.** Hai cách: dạy mô hình quay về từ chối sau khi lỡ mở đầu gây hại; và giữ các token đầu không đổi nhiều khi fine-tune. Cả hai giúp chống được một số kiểu tấn công.

> It also points to [cách chữa]. [Kết quả], which suggests that [thông điệp].

<textarea class="viet" data-bai="intro-1" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 1" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (224 từ)"
    > <b class="so">1</b> Language models are trained to refuse harmful requests, usually with a mix of supervised fine-tuning and preference optimization. ==Yet== this training is easy to undo: an optimized prompt, a few steps of fine-tuning, or a change in decoding settings can be enough. ==Why== such different attacks all succeed ==remains unclear==.
    >
    > <b class="so">2</b> ==We argue that these failures share one cause==: safety training mostly changes the first few tokens of a response. ==We call this problem== shallow safety alignment.
    >
    > <b class="so">3</b> ==Consider== a model that is made to begin its answer with an agreeable phrase. It learned to refuse in the opening words, so once those words are gone, little stops it from continuing.
    >
    > <b class="so">4</b> ==We test this account by== comparing aligned models with their unaligned versions, token by token. The two differ mainly at the start of the response, and an unaligned model that is given a refusal as its first words becomes about as safe as an aligned one. ==This account explains== why attacks on prompts, prefixes, decoding and fine-tuning all work: each one disturbs how a response begins.
    >
    > <b class="so">5</b> ==It also points to== two remedies: training models to return to a refusal after a harmful start, and limiting how far fine-tuning can move the first tokens. Both improve robustness against some of these attacks, ==which suggests that== safety training should reach deeper than the opening of a response.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2406.05946v1#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc đưa một ví dụ hội thoại cụ thể ở đoạn 2. Bản mẫu tả chung chung, nên kém ấn tượng hơn.
    - Bản gốc đặt tên cho cả hai phía: *shallow* và *deep*. Có cặp đối lập, thông điệp cuối bài dễ nói hơn.
    - Bản gốc chia ba đóng góp thành ba đoạn, mở bằng *First, Second, Third*. Bản mẫu để đóng góp chìm trong mạch kể.

    Tác giả bản gốc: Xiangyu Qi, Ashwinee Panda, Kaifeng Lyu, Xiao Ma, Subhrajit Roy, Ahmad Beirami, Prateek Mittal, Peter Henderson. [Mở ở arXiv ↗](https://arxiv.org/html/2406.05946v1#S1.p1.1) · [Phân tích từng đoạn](../papers/01-safety-alignment.md#introduction-tung-oan)

### Bài 3. Flexibility Trap { #bai-3 }

Khung **bài phát hiện**, đã chỉnh. Phát hiện dẫn tới một phương pháp, nên đoạn 5 giới thiệu phương pháp trước khi nói thông điệp.

**Đoạn 1. Niềm tin.** Mô hình ngôn ngữ khuếch tán (dLLM) không phải viết từ trái sang phải. Nhiều người tin thứ tự tự do giúp suy luận tốt hơn: nó bao gồm cả thứ tự trái sang phải, và đã giúp giải sudoku.

> [Sự thật về lĩnh vực]. It is widely believed that [niềm tin], because [lý do nghe hợp lý].

**Đoạn 2. Câu hỏi.** Lợi ích về tốc độ nhờ giải mã song song đã rõ. Ảnh hưởng của thứ tự tự do tới toán và lập trình thì chưa.

> Yet [điều chưa ai kiểm tra]. [Vì sao cách đo quen thuộc chưa trả lời được]. We therefore ask: [câu hỏi]?

**Đoạn 3. Cách kiểm tra.** Cho LLaDA-Instruct thử nhiều lần mỗi bài, theo hai kiểu thứ tự. Đúng một lần là tính giải được (*Pass@k*).

> To answer this question, we [cách làm]. This design lets us [phân biệt được điều gì].

**Đoạn 4. Kết quả và lý do.** Ép viết từ trái sang phải lại giải được nhiều hơn. Thứ tự tự do cho mô hình né các từ rẽ nhánh như *Therefore*; lúc quay lại thì chữ xung quanh đã định sẵn. Tên: *entropy degradation*.

> We find that [kết quả ngược]: [con số hoặc mốc so sánh]. The reason is that [cơ chế]. We call this effect [tên].

**Đoạn 5. Phương pháp và thông điệp.** JustGRPO: khi huấn luyện, coi dLLM như mô hình viết từ trái sang phải và dùng GRPO chuẩn. Đạt 89,1% trên GSM8K và 45,1% trên MATH-500. Vẫn giải mã song song được.

> We therefore propose [tên], which [làm gì]. It reaches [con số], while [điều vẫn giữ được]. These results suggest that [thông điệp].

<textarea class="viet" data-bai="intro-3" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 3" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (258 từ)"
    > <b class="so">1</b> Diffusion language models do not have to write from left to right: they can fill in tokens in any order. ==It is widely believed that== this freedom helps reasoning, ==because== free order includes left-to-right order as a special case and already helps with puzzles such as sudoku.
    >
    > <b class="so">2</b> ==Yet== for mathematics and coding, the benefit of free order has received little study. Faster parallel decoding is well established, but speed says nothing about how many problems a model can solve. ==We therefore ask==: does free order widen the range of problems these models can solve, or narrow it?
    >
    > <b class="so">3</b> ==To answer this question, we== let LLaDA-Instruct attempt each problem many times, both in free order and from left to right, and count a problem as solved if any attempt succeeds. ==This design lets us== compare the range that each order can reach within the same model.
    >
    > <b class="so">4</b> ==We find that== free order narrows this range: the same model tends to solve more problems when it must write from left to right. ==The reason is that== free order lets the model skip difficult branching words such as *Therefore* and fill them in later, when the surrounding text has already decided them. ==We call this effect== entropy degradation.
    >
    > <b class="so">5</b> ==We therefore propose== JustGRPO, ==which== trains the model as if it wrote from left to right and uses standard GRPO without changes. ==It reaches== 89.1% on GSM8K and 45.1% on MATH-500, ==while== keeping parallel decoding available after training. ==These results suggest that== more freedom in how a model writes does not always mean better reasoning.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2601.15165v4#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc nói phát hiện ngay câu đầu đoạn 3, trước cả cách đo. Bản mẫu nói cách đo trước. Cách của bản gốc hồi hộp hơn, cách của bản mẫu chặt chẽ hơn.
    - Bản gốc giải thích cơ chế bằng một đoạn dài có hình. Đây là phần khó nhất của bài, một câu như bản mẫu là chưa đủ.
    - Bản gốc có thêm đoạn 6: giữ thứ tự tự do thì tốn kém ra sao. Nhờ vậy phương pháp ở đoạn 7 xuất hiện rất tự nhiên.

    Tác giả bản gốc: Zanlin Ni, Shenzhi Wang, Yang Yue, Tianyu Yu, Weilin Zhao, Yeguo Hua, Tianyi Chen, Jun Song, Cheng Yu, Bo Zheng, Gao Huang. [Mở ở arXiv ↗](https://arxiv.org/html/2601.15165v4#S1.p1.1) · [Phân tích từng đoạn](../papers/03-flexibility-trap.md#introduction-tung-oan)

### Bài 4. Lost in Conversation { #bai-4 }

Khung **bài phát hiện**, đã chỉnh. Không có niềm tin để lật. Khoảng trống nằm ở chỗ *người ta dùng một đằng, đánh giá một nẻo*, nên đoạn 1 và 2 đổi theo.

**Đoạn 1. Dùng một đằng, đo một nẻo.** Người dùng thường chưa nói đủ yêu cầu ở tin nhắn đầu, rồi bổ sung dần. Nhưng mô hình thường được đánh giá bằng một lượt, đủ thông tin.

> [Thực tế người ta dùng thế nào]. Yet evaluation mostly assumes that [giả định].

**Đoạn 2. Câu hỏi.** Đã có đánh giá nhiều lượt, nhưng phần lớn coi mỗi lượt là một việc riêng, chấm riêng được.

> Some [công trình trước] do [phần đã làm được], but [chỗ chưa tới]. They miss [điều quan trọng nhất]. We therefore ask: [câu hỏi]?

**Đoạn 3. Cách kiểm tra.** Lấy đề có sẵn, cắt thành mảnh, mỗi lượt lộ nhiều nhất một mảnh. Tổng thông tin như nhau. Thử 15 mô hình, sáu loại việc.

> To answer this question, we [cách làm]. This design lets us [phân biệt được điều gì].

**Đoạn 4. Kết quả và lý do.** Trung bình từ 90% xuống 65%. Chỉ hai lượt đã giảm, và mô hình nào cũng giảm. Phần lớn là do kém ổn định: trả lời quá sớm, đoán bừa chi tiết còn thiếu, bám vào câu trả lời sai. Tên: *lost in conversation*.

> We find that [kết quả]: [con số và mốc so sánh]. Most of the drop comes from [nguồn]: [cơ chế]. We call this effect [tên].

**Đoạn 5. Đóng góp và thông điệp.** Có khoảng cách giữa cách dùng và cách đánh giá. Người làm mô hình nên coi trọng độ ổn định qua nhiều lượt.

> In short, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. These results suggest that [thông điệp].

<textarea class="viet" data-bai="intro-4" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 4" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (235 từ)"
    > <b class="so">1</b> People often leave details out of their first message to a chatbot and add them later. ==Yet evaluation mostly assumes that== the full request arrives at once, in a single turn.
    >
    > <b class="so">2</b> ==Some== benchmarks ==do== cover several turns, ==but== most of them treat each turn as a separate task. ==They miss== what makes real conversations hard: a request that becomes complete only over time. ==We therefore ask==: what happens to a model when the same information arrives piece by piece?
    >
    > <b class="so">3</b> ==To answer this question, we== cut complete instructions into small pieces and reveal at most one piece per turn, for six tasks and 15 models. ==This design lets us== compare two settings that contain the same information and differ only in when it arrives.
    >
    > <b class="so">4</b> ==We find that== every model gets worse: average performance falls from 90% with the full instruction to 65% over several turns, and two turns are enough to cause a drop. ==Most of the drop comes from== lower reliability: models tend to answer too early, guess the missing details, and then hold on to their own mistakes. ==We call this effect== getting lost in conversation.
    >
    > <b class="so">5</b> ==In short, we show that== strong single-turn scores do not carry over to conversation, that small ==and== large models are both affected, and that unreliability explains most of the loss. ==These results suggest that== models should be tested, and improved, for the way people actually talk to them.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2505.06120v1#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc nối với người dùng mới (đoạn 7): họ khó nói đủ yêu cầu ngay từ đầu, nên có thể chịu thiệt nhiều hơn. Bản mẫu bỏ mất ý này, rất đáng giữ.
    - Bản gốc tách *khả năng* và *độ ổn định* thành một đoạn riêng, rồi các nguyên nhân thành đoạn khác. Bản mẫu gộp, nên đoạn 4 hơi dày.
    - Bản gốc kết bằng một đoạn dài giới thiệu bố cục. Bản mẫu bỏ đoạn đó mà mạch vẫn liền.

    Tác giả bản gốc: Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville. [Mở ở arXiv ↗](https://arxiv.org/html/2505.06120v1#S1.p1.1) · [Phân tích từng đoạn](../papers/04-lost-in-conversation.md#introduction-tung-oan)

### Bài 8. VGGT { #bai-8 }

Khung **bài phương pháp**, đã chỉnh. Đoạn 1 thêm cái giá của cách cũ. Đoạn 2 khen công trình trước rồi chỉ ra chỗ dừng, và kết bằng câu hỏi.

**Đoạn 1. Bài toán.** Dựng 3D từ ảnh lâu nay dựa vào hình học và tối ưu lặp, học máy chỉ bổ trợ. Vì vậy hệ thống phức tạp và tốn tính toán.

> [Bài toán] has long relied on [cách làm quen thuộc]. This reliance [cái giá phải trả].

**Đoạn 2. Chỗ người trước dừng lại.** DUSt3R và MASt3R đã để mạng dự đoán trực tiếp, nhưng mỗi lần chỉ nhận hai ảnh, rồi phải ghép các cặp lại.

> Recent [công trình trước] [đã tiến tới đâu], but [còn vướng gì]. We therefore ask: [câu hỏi]?

**Đoạn 3. Ý tưởng.** VGGT: một transformer lớn khá chuẩn, gần như không thiết kế riêng cho 3D, học từ nhiều dữ liệu. Nhận từ một tới hàng trăm ảnh, trả về camera, độ sâu, bản đồ điểm, đường đi của điểm, trong một lượt, tính bằng giây.

> We introduce [tên], a [loại] that [làm gì]. The key idea is to [một động từ]. [Tên] [đầu vào], [đầu ra].

**Đoạn 4. Kết quả.** Thường hơn các cách có tối ưu, dù không hậu xử lý. Học chung nhiều đại lượng liên quan giúp tăng độ chính xác.

> On [bài toán], [tên] is [hơn ở điểm nào] than [mốc so sánh]. Part of the gain comes from [nguồn của kết quả].

**Đoạn 5. Đóng góp và ý nghĩa.** Đầu ra dùng được ngay. Thêm bước tối ưu cổ điển thì còn tốt hơn. Đặc trưng của nó giúp cả việc theo dõi điểm trong video động.

> In summary, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. [Ý nghĩa rộng hơn].

<textarea class="viet" data-bai="intro-8" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 8" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (226 từ)"
    > <b class="so">1</b> Recovering a 3D scene from images ==has long relied on== geometry and iterative optimization, with learning in a supporting role. ==This reliance== makes systems complex and expensive to run.
    >
    > <b class="so">2</b> ==Recent== networks such as DUSt3R and MASt3R move toward predicting geometry directly, ==but== they take only two images at a time and need a separate step to merge the pairs. ==We therefore ask==: can one network do the whole job, with almost no geometry afterwards?
    >
    > <b class="so">3</b> ==We introduce== VGGT, ==a== feed-forward transformer ==that== predicts cameras, depth maps, point maps and 3D point tracks from one to hundreds of images. ==The key idea is to== rely on data rather than on 3D-specific design: the architecture stays close to a standard transformer. VGGT takes in all the images together and returns every output in one pass, within seconds.
    >
    > <b class="so">4</b> ==On== standard 3D tasks, VGGT ==is== often more accurate ==than== methods built on optimization, even with no further processing. ==Part of the gain comes from== learning related outputs together, which raises accuracy overall.
    >
    > <b class="so">5</b> ==In summary, we show that== one network can predict the main 3D attributes of a scene, that its outputs can be used as they are, ==and== that adding classical optimization makes them better still. Its features also help with related tasks such as point tracking in dynamic videos, so VGGT can serve as a base for later 3D systems.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2503.11651v1#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc mở bằng *We consider the problem of*, đúng nhưng khô. Bản mẫu vào thẳng câu chuyện.
    - Bản gốc có hẳn đoạn 4 nói vì sao không cần thiết kế riêng cho 3D. Đây là ý làm bài khác biệt nhất, bản mẫu chỉ dành một câu.
    - Bản gốc nêu kết quả ở đoạn 3 rồi nhắc lại ở đoạn 6. Bản mẫu nói một lần, nên gọn hơn.

    Tác giả bản gốc: Jianyuan Wang, Minghao Chen, Nikita Karaev, Andrea Vedaldi, Christian Rupprecht, David Novotny. [Mở ở arXiv ↗](https://arxiv.org/html/2503.11651v1#S1.p1.1) · [Phân tích từng đoạn](../papers/08-vggt.md#introduction-tung-oan)

### Bài 11. Why Diffusion { #bai-11 }

Khung **bài giải thích**, đã chỉnh. Đoạn 1 đặt lý thuyết cạnh thực tế để tạo câu đố. Đoạn 4 thêm một câu về cơ chế.

**Đoạn 1. Câu đố.** Mô hình khuếch tán tạo ảnh, âm thanh, video rất tốt. Theo lý thuyết, mô hình khớp hoàn hảo với mục tiêu huấn luyện sẽ chỉ chép lại dữ liệu. Thực tế, khi dữ liệu đủ nhiều, việc chép biến mất.

> [Thành tựu, thật ngắn]. In theory, [điều đáng lẽ xảy ra]. Why [điều thực tế xảy ra], however, remains unclear.

**Đoạn 2. Lời giải thích cũ.** Lời giải thích cũ: regularization, kiến trúc mạng, tốc độ học. Chúng có vai trò, nhưng ngay cả khi có đủ các yếu tố đó, bước chuyển từ chép sang tổng quát vẫn xuất hiện theo cỡ dữ liệu.

> Existing explanations point to [nguyên nhân thường được nêu]. They all play a part, but [điều chưa giải thích được].

**Đoạn 3. Giả thuyết.** Câu trả lời nằm ở thời gian huấn luyện. Mốc 1: bắt đầu sinh mẫu tốt, không phụ thuộc cỡ dữ liệu. Mốc 2: bắt đầu chép, lùi xa dần gần như tỉ lệ với cỡ dữ liệu.

> We propose that [giả thuyết]. Consider [ví dụ nhỏ nhất]. [Điều xảy ra trong ví dụ].

**Đoạn 4. Kiểm tra.** Thí nghiệm với ảnh khuôn mặt, và phân tích toán học trên mô hình đơn giản. Dừng giữa hai mốc thì tổng quát; huấn luyện rất lâu thì chép. Lý do có thể là: mạng học phần mượt trước, chi tiết riêng của từng mẫu sau.

> We test this account by [cách làm]. When [điều kiện 1], [kết quả 1]; when [điều kiện 2], [kết quả 2]. A likely reason is that [cơ chế].

**Đoạn 5. Được gì.** Giải thích vì sao mô hình rất nhiều tham số vẫn tránh được việc chép. Cho biết nên dừng lúc nào.

> This account explains [hiện tượng] and predicts [điều kiểm chứng được]. It also tells us [điều có ích cho người làm].

<textarea class="viet" data-bai="intro-11" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 11" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (227 từ)"
    > <b class="so">1</b> Diffusion models generate convincing images, audio and video. ==In theory==, a model that fits its training objective perfectly should do nothing but copy its training data. ==Why== copying fades once the training set is large enough, ==however, remains unclear==.
    >
    > <b class="so">2</b> ==Existing explanations point to== regularization, network architecture and the learning rate. ==They all play a part, but== the change from copying to generalizing still appears when all of them are present, which hints at a deeper cause.
    >
    > <b class="so">3</b> ==We propose that== the answer lies in training time. ==Consider== two moments: the one when a model starts to produce good samples, and the one when it starts to copy. The first does not depend on how much data there is, while the second moves later as the training set grows, almost in proportion to its size.
    >
    > <b class="so">4</b> ==We test this account by== training networks on images of faces and by analyzing a simplified model mathematically. ==When== training stops between the two moments, the model generalizes; ==when== training goes on far longer, the model copies. ==A likely reason is that== networks learn smooth patterns first and the details of single examples much later.
    >
    > <b class="so">5</b> ==This account explains== why even very large networks can avoid copying ==and predicts== that more data leaves a wider window for safe training. ==It also tells us== when to stop: after the samples become good and before copying begins.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2505.17638v2#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc dùng đoạn 1 để tả mô hình khuếch tán hoạt động ra sao, câu đố chờ tới đoạn 2. Bản mẫu đưa câu đố lên đoạn 1.
    - Bản gốc đặt ký hiệu cho hai mốc thời gian. Người trong ngành tra lại chính xác hơn, người ngoài ngành thì đọc bản mẫu dễ hơn.
    - Bản gốc gộp cả công trình liên quan vào intro, nên dài hơn hẳn. Nếu hội nghị giới hạn trang, hãy tách phần đó ra.

    Tác giả bản gốc: Tony Bonnaire, Raphaël Urfin, Giulio Biroli, Marc Mézard. [Mở ở arXiv ↗](https://arxiv.org/html/2505.17638v2#S1.p1.1) · [Phân tích từng đoạn](../papers/11-diffusion-memorize.md#introduction-tung-oan)

### Bài 13. 1000 Layers { #bai-13 }

Khung **bài phát hiện**, đã chỉnh. Đoạn 3 thêm câu nói cách giữ ổn định. Đoạn 4 thay lý do bằng thay đổi về chất.

**Đoạn 1. Niềm tin.** Ở thị giác và ngôn ngữ, mạng hàng trăm lớp không hiếm, và có khả năng chỉ xuất hiện khi mô hình đủ lớn. Trong học tăng cường (RL), nhiều người tin mạng rất lớn khó huấn luyện, vì phản hồi quá ít so với số tham số.

> [Sự thật về lĩnh vực]. It is widely believed that [niềm tin], because [lý do nghe hợp lý].

**Đoạn 2. Câu hỏi.** Mạng RL thường chỉ 2 đến 5 lớp. Các thử nghiệm trước chủ yếu tăng bề rộng; tăng độ sâu thì ít lợi, có khi còn kém đi.

> Yet [điều chưa ai kiểm tra]. [Vì sao cách đo quen thuộc chưa trả lời được]. We therefore ask: [câu hỏi]?

**Đoạn 3. Cách kiểm tra.** Ghép ba thứ: RL tự giám sát, không cần hàm phần thưởng; mô phỏng trên GPU để có nhiều dữ liệu; mạng sâu hơn tới 100 lần. Giữ ổn định nhờ residual, layer normalization, Swish.

> To answer this question, we combine three ingredients: [1], [2], and [3]. [Điều giữ cho cách làm này chạy được].

**Đoạn 4. Kết quả.** Tăng hơn 20 lần ở một nửa số môi trường. Tăng độ sâu lợi hơn chỉ tăng bề rộng. Khi mạng lớn dần, xuất hiện hành vi khác hẳn về chất.

> We find that [kết quả ngược]: [con số và mốc so sánh]. The change is not only in [con số]: [điều đổi về chất].

**Đoạn 5. Đóng góp và thông điệp.** RL tự giám sát dùng được mạng rất sâu. Mong người sau tìm thêm các thành phần khác.

> In short, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. These results suggest that [thông điệp].

<textarea class="viet" data-bai="intro-13" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 13" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (217 từ)"
    > <b class="so">1</b> In vision and language, networks with hundreds of layers are common, and some abilities appear only at that scale. ==It is widely believed that== reinforcement learning cannot benefit in the same way, ==because== its feedback is too sparse to train so many parameters.
    >
    > <b class="so">2</b> ==Yet== most networks in this field still have only 2 to 5 layers. Earlier attempts to scale them mostly added width, and often found little or no gain from depth. ==We therefore ask==: can depth bring the same kind of jump to reinforcement learning?
    >
    > <b class="so">3</b> ==To answer this question, we combine three ingredients==: a self-supervised algorithm that needs no reward function, fast simulation that supplies more data, ==and== networks up to 100 times deeper than usual. Residual connections, layer normalization and Swish activations keep the training stable.
    >
    > <b class="so">4</b> ==We find that== depth pays off: performance rises more than 20 times in half of the environments, and adding depth helps more than adding width alone. ==The change is not only in== scores: as networks grow, agents learn behaviors of a different kind.
    >
    > <b class="so">5</b> ==In short, we show that== self-supervised reinforcement learning can make use of very deep networks, that depth can matter more than width, ==and== that new behaviors appear with scale. ==These results suggest that== the small networks common today are a habit rather than a limit.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2503.14858v5#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc trình bày niềm tin cũ bằng cả một đoạn, mở bằng *At first glance*, và còn đồng ý một phần. Công bằng như vậy thì lật lại mới thuyết phục.
    - Bản gốc kể tên Llama 3 và Stable Diffusion 3 để người đọc thấy ngay độ chênh. Bản mẫu nói chung chung hơn.
    - Bản gốc kết bằng một câu ngắn về tương lai. Bản mẫu kết bằng thông điệp, dễ nhớ hơn nhưng cũng mạnh miệng hơn.

    Tác giả bản gốc: Kevin Wang, Ishaan Javali, Michał Bortkiewicz, Tomasz Trzciński, Benjamin Eysenbach. [Mở ở arXiv ↗](https://arxiv.org/html/2503.14858v5#S1.p1.1) · [Phân tích từng đoạn](../papers/13-1000-layers.md#introduction-tung-oan)

## Mức 3. Dựng lại cả khung

### Bài 5. How much memorize { #bai-5 }

Khung **bài phát hiện**, đã chỉnh. Khung này dựng lại quanh một **định nghĩa mới**: điều lạ, cách đo cũ hỏng ở đâu, định nghĩa mới, đo được gì, giải thích thêm được gì.

**Đoạn 1. Điều lạ.** Một mô hình gần đây có 8 tỉ tham số (khoảng 32GB), nhưng học từ 15 nghìn tỉ token (khoảng 7TB).

> [Hai con số lệch nhau, đặt cạnh nhau]. [Câu hỏi mà ai đọc cũng nghĩ tới]?

**Đoạn 2. Cách đo cũ hỏng ở đâu.** Cách cũ: thử xem mô hình có viết lại được mẫu huấn luyện không. Nhưng mô hình cộng đúng hai số có thể chưa từng thấy phép tính đó. Giới hạn độ dài câu nhập cũng chưa phân biệt được.

> A common test is to [cách đo cũ]. The trouble is that [lỗ hổng]: [ví dụ nhỏ]. Fixes such as [cách vá] still cannot [điều còn thiếu].

**Đoạn 3. Định nghĩa mới.** Đo bằng khả năng nén: mô hình ghi nhớ một mẫu nếu có mô hình thì mẫu đó nén được ngắn hơn. Tách hai phần: thông tin về riêng tập dữ liệu, và hiểu biết về quá trình sinh ra dữ liệu.

> We propose to measure [khái niệm] by [thước đo]: [giải nghĩa]. This measure separates [phần A] from [phần B].

**Đoạn 4. Đo được gì.** Bắt đầu với chuỗi bit ngẫu nhiên, nơi không có gì để tổng quát. Mô hình kiểu GPT chứa 3,5 đến 4 bit mỗi tham số. Với văn bản thật, mô hình ghi nhớ tới khi đầy, rồi chuyển sang học quy luật chung.

> We first test [trường hợp sạch nhất], where [vì sao sạch]. We find that [kết quả, có con số]. On [trường hợp thật], [điều xảy ra].

**Đoạn 5. Giải thích thêm được gì.** Double descent bắt đầu khi dữ liệu vượt sức chứa. Dữ liệu càng nhiều, càng khó biết một mẫu có trong tập huấn luyện hay không; với phần lớn mô hình hiện đại, đoán không còn tin cậy cho một mẫu trung bình.

> This view also explains [hiện tượng] and predicts [điều kiểm chứng được]. [Hệ quả thực tế].

<textarea class="viet" data-bai="intro-5" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 5" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (230 từ)"
    > <b class="so">1</b> Language models are trained on far more data than their own size: one recent model takes up about 32GB on disk but learned from about 7TB of tokens. How much of that data does a model actually keep?
    >
    > <b class="so">2</b> ==A common test is to== check whether a model can be made to output a training example. ==The trouble is that== output alone proves little: a model that adds two numbers correctly may never have seen that sum before. ==Fixes such as== limiting the prompt length ==still cannot== separate memorization from good generalization.
    >
    > <b class="so">3</b> ==We propose to measure== memorization ==by== compression: a model has memorized an example if access to the model lets us encode that example in fewer bits. ==This measure separates== what a model keeps about one particular dataset ==from== what it has learned about the process behind the data.
    >
    > <b class="so">4</b> ==We first test== random strings of bits, ==where== there is nothing to generalize. ==We find that== GPT-style models store between 3.5 and 4 bits per parameter. ==On== real text, models memorize until this capacity is full, then turn to patterns they can reuse.
    >
    > <b class="so">5</b> ==This view also explains== when double descent begins, namely once the data exceeds the capacity of the model, ==and predicts== that membership inference gets harder as datasets grow. For most modern models, we should not expect to tell reliably whether an average example was in the training data.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2505.24832v3#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc đặt hai con số cạnh nhau rồi dừng, để người đọc tự thấy lạ. Bản mẫu hỏi thẳng. Cách của bản gốc tinh tế hơn, cách của bản mẫu an toàn hơn.
    - Ví dụ phép cộng có ở cả hai bản. Chỉ một ví dụ nhỏ đã đủ làm lung lay cách đo cũ.
    - Bản gốc nói rõ ý tưởng bắt nguồn từ Kolmogorov và Shannon. Bản mẫu bỏ đi cho dễ đọc, nhưng trong bài thật bạn phải ghi nguồn.

    Tác giả bản gốc: John X. Morris, Chawin Sitawarin, Chuan Guo, Narine Kokhlikyan, G. Edward Suh, Alexander M. Rush, Kamalika Chaudhuri, Saeed Mahloujifar. [Mở ở arXiv ↗](https://arxiv.org/html/2505.24832v3#S1.p1.1) · [Phân tích từng đoạn](../papers/05-memorize.md#introduction-tung-oan)

### Bài 6. Evaluation Artifacts { #bai-6 }

Khung **bài phát hiện**, đã chỉnh. Khung này dựng lại quanh một **tình huống nghiên cứu**: vấn đề rất rộng, một tình huống hẹp, cách kiểm tra, kết quả, thông điệp.

**Đoạn 1. Vấn đề rộng.** Đánh giá AI tạo sinh rất cần, nhưng khó: người đánh giá phải tự chọn việc cần thử, cách hỏi, dữ liệu đưa vào. Nhiều lựa chọn đều hợp lý, mà kết quả có thể trái nhau.

> [Việc cần làm] is essential, but [vì sao khó]. Two teams can [làm giống nhau ở điểm nào] and still [khác nhau ở đâu].

**Đoạn 2. Tình huống hẹp.** Chọn việc sàng lọc hồ sơ xin việc: 40 bài cùng hỏi AI có thiên lệch về giới hoặc chủng tộc không. Các bài chung gốc phương pháp, chưa có cách làm chuẩn, và ảnh hưởng tới người thật.

> We study this problem in [tình huống]. This case is useful because [lý do 1], [lý do 2], and [lý do 3].

**Đoạn 3. Câu hỏi và cách kiểm tra.** Tách thiết kế của các bài thành 46 chiều, rồi chạy 762 đánh giá trộn lại các lựa chọn đó. Lựa chọn nào cũng từng được một nhóm nghiên cứu dùng.

> We therefore ask: [câu hỏi]? To answer this question, we [cách làm]. This design lets us [phân biệt được điều gì].

**Đoạn 4. Kết quả.** Đổi thiết kế làm đổi kết luận tới 81% trường hợp. Chỉ đổi một nhóm lựa chọn cũng có thể đổi kết luận hơn 50%. Nhưng có khi vẫn đoán được kết quả của thiết kế chưa thử.

> We find that [kết quả]: [con số]. Even [thay đổi nhỏ nhất] can [hậu quả]. The pattern is not pure noise, however: [điều vẫn học được].

**Đoạn 5. Thông điệp.** Một đánh giá đơn lẻ, dù cẩn thận, có thể nói được rất ít. Nên xem kết luận thay đổi ra sao khi đổi thiết kế.

> These results suggest that [thông điệp]. [Việc nên làm].

<textarea class="viet" data-bai="intro-6" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 6" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (214 từ)"
    > <b class="so">1</b> Testing generative AI ==is essential, but== there is rarely one obvious way to do it: the evaluator must choose the task, the wording and the inputs. ==Two teams can== ask the same question, make sensible choices, ==and still== reach different answers.
    >
    > <b class="so">2</b> ==We study this problem in== resume screening, where 40 papers ask whether generative AI is biased by gender or race. ==This case is useful because== the papers share a method, have no standard procedure, ==and== bear on real hiring decisions.
    >
    > <b class="so">3</b> ==We therefore ask==: how much do conclusions depend on the way an evaluation is designed? ==To answer this question, we== break the papers down into 46 design dimensions and run 762 evaluations that recombine their choices. ==This design lets us== test only options that other researchers have already considered reasonable.
    >
    > <b class="so">4</b> ==We find that== conclusions are fragile: a different design changes them in up to 81% of cases. ==Even== one group of choices ==can== flip the conclusion more than 50% of the time. ==The pattern is not pure noise, however==: in some settings, a model can predict the outcome of designs it has never seen.
    >
    > <b class="so">5</b> ==These results suggest that== a single evaluation, however careful, may tell us little on its own. The field should also ask how each conclusion changes under other reasonable designs.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2612.15599v2#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc nêu bốn lý do chọn tình huống này, tách bằng *First, Second, Third, Finally*. Bản mẫu gói ba lý do vào một câu.
    - Bản gốc có ba câu hỏi nghiên cứu, mỗi câu gắn với một mục. Bài dài thì cách đó giúp người đọc không lạc.
    - Bản gốc dành riêng một đoạn nói vì sao chỉ dùng lựa chọn của các bài trước. Lập luận này rất mạnh, bản mẫu chỉ kịp nhắc trong một câu.

    Tác giả bản gốc: Nicole Meister, Hannah Cha, Mohammed Alsobay, Alexandra Chouldechova, P. Alex Dow, Carlos Guestrin, Jennifer Wortman Vaughan, Hanna Wallach, Tatsunori Hashimoto, Solon Barocas. [Mở ở arXiv ↗](https://arxiv.org/html/2612.15599v2#S1.p1.1) · [Phân tích từng đoạn](../papers/06-evaluation-artifacts.md#introduction-tung-oan)

### Bài 7. Roll the dice { #bai-7 }

Khung **bài phát hiện**, đã chỉnh. Khung này dựng lại quanh một **luận điểm**: loại việc đang nói tới, vì sao cách hiện nay không hợp, phiên bản nhỏ để đo, kết quả, phạm vi.

**Đoạn 1. Loại việc.** Có việc không có một đáp án đúng duy nhất: ra đề toán hay, tìm ý tưởng nghiên cứu, nghĩ phép so sánh mới. Câu trả lời cần đúng, khác nhau giữa các lần, và mới so với dữ liệu huấn luyện.

> Some tasks have no single right answer: [ví dụ]. A good answer must be [tiêu chí quen], but also [tiêu chí hay bị bỏ qua].

**Đoạn 2. Luận điểm.** Những việc này cần tính trước nhiều lựa chọn ngẫu nhiên rồi mới viết. Mô hình hiện nay học đoán từng token. Đo trên việc thật thì chủ quan, và khó biết câu trả lời có mới hay không.

> We argue that [cách làm hiện nay] fit these tasks poorly. Such tasks require [điều cần], whereas [cách hiện nay làm gì]. Testing this claim on real tasks is hard because [lý do].

**Đoạn 3. Phiên bản nhỏ để đo.** Thiết kế việc nhỏ dạng thuật toán, mô phỏng hai kiểu sáng tạo: nối ý cũ theo cách mới, và tạo mẫu mới theo luật. Đếm được câu nào hợp lệ, không trùng, và mới.

> We therefore turn to [phiên bản nhỏ, chấm được]. This design lets us [đo được điều gì].

**Đoạn 4. Kết quả.** Học nhiều token cùng lúc (teacherless training hoặc diffusion) sáng tạo hơn đoán từng token. Thêm ngẫu nhiên ở đầu vào cho kết quả ngang cách lấy mẫu quen thuộc ở đầu ra, có khi hơn.

> We find that [kết quả 1]. We also find that [kết quả 2].

**Đoạn 5. Đóng góp và phạm vi.** Kết luận chỉ chắc trong phạm vi các việc nhỏ này. Mong mở đường cho nghiên cứu về việc mở, vốn rất khó đo.

> In short, we show that [kết luận 1], [kết luận 2], and [kết luận 3]. These results suggest that [thông điệp], at least [phạm vi].

<textarea class="viet" data-bai="intro-7" rows="14" spellcheck="true" lang="en" aria-label="Introduction của bạn, bài 7" placeholder="Viết introduction của bạn ở đây, cách mỗi đoạn một dòng trống"></textarea>

??? success "Bản viết mẫu, do trang này viết (230 từ)"
    > <b class="so">1</b> ==Some tasks have no single right answer==: writing a clever math problem, proposing a research idea, or finding a fresh analogy. ==A good answer must be== correct, ==but also== different from other answers and from the training data.
    >
    > <b class="so">2</b> ==We argue that== current language models ==fit these tasks poorly==. ==Such tasks require== several random choices to be planned together before anything is written, ==whereas== models learn to predict one token at a time. ==Testing this claim on real tasks is hard because== judgments are subjective, and we rarely know what a model has already seen.
    >
    > <b class="so">3</b> ==We therefore turn to== small algorithmic tasks that imitate two kinds of creativity: making new connections, and building new patterns under given rules. ==This design lets us== count exactly how many answers are valid, distinct and new.
    >
    > <b class="so">4</b> ==We find that== models trained to predict several tokens together are more creative on these tasks than models trained on the next token alone. ==We also find that== randomness can enter at the input, as a random prefix, with results comparable to the usual sampling at the output.
    >
    > <b class="so">5</b> ==In short, we show that== one side of creativity can be measured on small tasks, that the training objective can limit it, ==and== that randomness need not come from the output. ==These results suggest that== open-ended work may need more than next-token prediction, ==at least== when it depends on planning ahead.

??? quote "Bản gốc và so sánh"
    <button class="goc" type="button" data-src="https://arxiv.org/html/2504.15266v4#S1.p1.1">Mở bản gốc tại đây</button>

    - Bản gốc mở bằng một câu rất rộng về trí thông minh, rồi đưa ba câu lệnh cụ thể. Ba ví dụ đó kéo người đọc về mặt đất ngay.
    - Bản gốc tự giới hạn ngay khi nêu kết quả: *to an extent, within our tasks*. Bản mẫu cũng rào lại, nhưng tới câu cuối mới nói.
    - Bản gốc kể đóng góp trong ba đoạn, rồi liệt kê lại ở cuối. Bản mẫu chỉ nói một lần.

    Tác giả bản gốc: Vaishnavh Nagarajan, Chen Henry Wu, Charles Ding, Aditi Raghunathan. [Mở ở arXiv ↗](https://arxiv.org/html/2504.15266v4#S1.p1.1) · [Phân tích từng đoạn](../papers/07-roll-the-dice.md#introduction-tung-oan)
