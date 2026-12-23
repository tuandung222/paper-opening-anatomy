# Thử thách: viết lại 13 abstract

Mỗi bài dưới đây cho bạn **dữ kiện** và **khung**. Việc của bạn là viết lại abstract bằng tiếng Anh, chưa nhìn bản gốc.

1. Đọc dữ kiện, viết vào ô trống. Đặt giờ 15 phút.
2. Mở **Bản viết lại mẫu**. Trang này viết nó từ dữ kiện của bài, **không phải lời của tác giả**, và cũng không phải đáp án duy nhất.
3. Mở **Bản gốc và so sánh**, tìm một chỗ bạn viết hay hơn và một chỗ họ viết hay hơn.

Chữ bạn gõ chỉ lưu trong trình duyệt này, không gửi đi đâu.

Ba khung nằm ở trang [Khuôn abstract](../nghe-thuat/abstract.md#khung-ien). Xong phần này, thử tiếp [viết lại 13 introduction](thu-thach-intro.md). Không phải bài nào cũng vừa khung, nên thử thách chia làm ba mức:

| Mức | Bài |
|---|---|
| **1. Gần như vừa khung** | [Motion Attribution](#bai-10), [D4RT](#bai-9), [VGGT](#bai-8), [Superposition](#bai-12) |
| **2. Đổi hoặc thêm một hai câu** | [Does RL Really](#bai-2), [Flexibility Trap](#bai-3), [Lost in Conversation](#bai-4), [Why Diffusion](#bai-11), [1000 Layers](#bai-13) |
| **3. Dựng lại một phần khung** | [Safety Alignment](#bai-1), [How much memorize](#bai-5), [Evaluation Artifacts](#bai-6), [Roll the dice](#bai-7) |

## Tự chấm

- [ ] Mọi con số đều đúng với dữ kiện, và có mốc để so
- [ ] Không câu nào khẳng định mạnh hơn dữ kiện
- [ ] Mỗi câu bắt đầu từ thứ câu trước vừa nói
- [ ] Câu cuối nói được *vậy thì sao*
- [ ] Đọc to không bị hụt hơi

## Mức 1. Gần như vừa khung

### Bài 10. Motion Attribution { #bai-10 }

**Dữ kiện**

- Mô hình sinh video tiến rất nhanh, nhưng chưa ai rõ dữ liệu huấn luyện ảnh hưởng tới *chuyển động* ra sao
- Tên: Motive, một cách truy nguồn dữ liệu dựa trên gradient
- Cơ chế: đặt trọng số cho loss theo chuyển động, tách chuyển động khỏi hình ảnh tĩnh
- Dùng để biết đoạn video nào giúp, đoạn nào hại khi fine-tune
- Kết quả: mượt hơn và động hơn trên VBench; người chấm chọn 74,1% so với mô hình gốc
- Lần đầu truy nguồn chuyển động thay vì hình ảnh

**Khung bài phương pháp**

> <b class="so">1</b>Despite [tiến bộ], [điều vẫn chưa làm được]. <b class="so">2</b>We present [tên], a [loại] that [làm gì]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [thứ vừa có], [tên] can [khả năng mới]. <b class="so">5</b>On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. <b class="so">6</b>[Ý nghĩa rộng hơn].

<textarea class="viet" data-bai="10" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 10" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (107 từ)"
    > <b class="so">1</b>==Despite== rapid advances in video generation, we know little about how training data shapes motion. <b class="so">2</b>==We present== Motive, ==a== gradient-based attribution framework ==that== traces motion back to the clips behind it. <b class="so">3</b>==The key idea is to== weight the loss by motion, so that moving regions count more than static appearance. <b class="so">4</b>==With== these motion scores, Motive ==can== tell which fine-tuning clips help motion and which ones hurt it. <b class="so">5</b>==On== text-to-video models, Motive makes videos smoother and more dynamic on VBench, and wins 74.1% of human preferences ==compared with== the pretrained base model. <b class="so">6</b>Training data can now be chosen for how it moves, not only for how it looks.

??? quote "Bản gốc (149 từ) và so sánh"
    > Despite the rapid progress of video generation models, the role of data in influencing motion is poorly understood. We present Motive (MOTIon attribution for Video gEneration), a motion-centric, gradient-based data attribution framework that scales to modern, large, high-quality video datasets and models. We use this to study which fine-tuning clips improve or degrade temporal dynamics. Motive isolates temporal dynamics from static appearance via motion-weighted loss masks, yielding efficient and scalable motion-specific influence computation. On text-to-video models, Motive identifies clips that strongly affect motion and guides data curation that improves temporal consistency and physical plausibility. With Motive-selected high-influence data, our method improves both motion smoothness and dynamic degree on VBench, achieving a 74.1% human preference win rate compared with the pretrained base model. To our knowledge, this is the first framework to attribute motion rather than visual appearance in video generative models and to use it to curate fine-tuning data.

    - Bản gốc nói rõ mình là *khung đầu tiên* làm việc này, và rào lại bằng *To our knowledge*. Bản mẫu bỏ mất ý đó.
    - Bản mẫu nói cơ chế trước, công dụng sau. Bản gốc làm ngược lại: công dụng ở A3, cơ chế ở A4.

    Tác giả bản gốc: Xindi Wu, Despoina Paschalidou, Jun Gao, Antonio Torralba, Laura Leal-Taixé, Olga Russakovsky, Sanja Fidler, Jonathan Lorraine. [Phân tích từng câu](../papers/10-motion-attribution.md)

### Bài 9. D4RT { #bai-9 }

**Dữ kiện**

- Dựng lại hình khối và chuyển động của cảnh động từ video vẫn rất khó
- Các cách hiện có dùng nhiều bộ giải mã, mỗi việc một bộ, và giải mã dày đặc từng khung hình
- Tên: D4RT, một transformer chạy thẳng một lượt (feedforward)
- Đầu vào: một video. Đầu ra: độ sâu, tương ứng theo không gian và thời gian, thông số camera
- Ý tưởng: *hỏi* từng điểm trong không gian và thời gian, thay vì giải mã tất cả
- Kết quả: vượt các phương pháp trước trên nhiều bài toán 4D, huấn luyện và chạy đều nhanh. Abstract gốc không có con số

**Khung bài phương pháp**

> <b class="so">1</b>Despite [tiến bộ], [điều vẫn chưa làm được]. <b class="so">2</b>We present [tên], a [loại] that [làm gì]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [thứ vừa có], [tên] can [khả năng mới]. <b class="so">5</b>On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. <b class="so">6</b>[Ý nghĩa rộng hơn].

<textarea class="viet" data-bai="9" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 9" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (104 từ)"
    > <b class="so">1</b>==Despite== good models for individual tasks, recovering the shape and motion of a moving scene from video is still hard. <b class="so">2</b>==We present== D4RT, ==a== feedforward transformer ==that== infers depth, correspondence and camera parameters from one video. <b class="so">3</b>==The key idea is to== query single points in space and time instead of decoding every frame. <b class="so">4</b>==With== these queries, D4RT ==can== locate any point at any moment, using one decoder for every task. <b class="so">5</b>==On== a wide range of 4D reconstruction tasks, D4RT gives better results ==compared with== previous methods, while staying fast to train and run. <b class="so">6</b>A single light interface can replace a collection of specialized decoders.

??? quote "Bản gốc (141 từ) và so sánh"
    > Understanding and reconstructing the complex geometry and motion of dynamic scenes from video remains a formidable challenge in computer vision. This paper introduces D4RT, a simple yet powerful feedforward model designed to efficiently solve this task. D4RT utilizes a unified transformer architecture to jointly infer depth, spatio-temporal correspondence, and full camera parameters from a single video. Its core innovation is a novel querying mechanism that sidesteps the heavy computation of dense, per-frame decoding and the complexity of managing multiple, task-specific decoders. Our decoding interface allows the model to independently and flexibly probe the 3D position of any point in space and time. The result is a lightweight and highly scalable method that enables remarkably efficient training and inference. We demonstrate that our approach sets a new state of the art, outperforming previous methods across a wide spectrum of 4D reconstruction tasks.

    - Cả hai bản đều thiếu con số. Nếu đây là bài của bạn, câu 5 là chỗ phải thêm.
    - Bản gốc dùng *simple yet powerful*, *novel*, *remarkably*. Bản mẫu bỏ hết mà không mất thông tin nào.

    Tác giả bản gốc: Chuhan Zhang, Guillaume Le Moing, Skanda Koppula, Ignacio Rocco, Liliane Momeni, Junyu Xie, Shuyang Sun, Rahul Sukthankar, Joëlle K. Barral, Raia Hadsell, Zoubin Ghahramani, Andrew Zisserman, Junlin Zhang, Mehdi S. M. Sajjadi. [Phân tích từng câu](../papers/09-d4rt.md)

### Bài 8. VGGT { #bai-8 }

**Dữ kiện**

- Mô hình thị giác 3D thường chỉ làm một việc; nhiều cách còn cần bước tối ưu hình học chậm chạp ở cuối
- Tên: VGGT, một mạng feed-forward
- Đầu vào: một, vài, hoặc hàng trăm ảnh. Đầu ra: camera, bản đồ điểm, bản đồ độ sâu, đường đi của điểm 3D
- Dựng lại cảnh trong chưa tới một giây, không cần tối ưu thêm
- Kết quả tốt nhất ở bốn bài toán: camera, độ sâu nhiều góc nhìn, đám mây điểm dày, theo dõi điểm 3D
- Đặc trưng của nó còn giúp các bài toán khác

**Khung bài phương pháp**

> <b class="so">1</b>Despite [tiến bộ], [điều vẫn chưa làm được]. <b class="so">2</b>We present [tên], a [loại] that [làm gì]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [thứ vừa có], [tên] can [khả năng mới]. <b class="so">5</b>On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. <b class="so">6</b>[Ý nghĩa rộng hơn].

<textarea class="viet" data-bai="8" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 8" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (115 từ)"
    > <b class="so">1</b>==Despite== ever stronger networks, most 3D vision models still handle one task, and many methods end with slow geometric optimization. <b class="so">2</b>==We present== VGGT, ==a== feed-forward network ==that== predicts cameras, depth maps, point maps and 3D point tracks from anywhere between one and hundreds of images. <b class="so">3</b>==The key idea is to== infer all of these directly, with no optimization step at the end. <b class="so">4</b>==With== this design, VGGT ==can== reconstruct a scene in under one second. <b class="so">5</b>==On== camera estimation, multi-view depth, dense point clouds and 3D point tracking, VGGT reaches state-of-the-art results, even ==compared with== methods that add optimization. <b class="so">6</b>Its features also help downstream tasks, so one network can serve as a base for many 3D problems.

??? quote "Bản gốc (132 từ) và so sánh"
    > We present VGGT, a feed-forward neural network that directly infers all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views. This approach is a step forward in 3D computer vision, where models have typically been constrained to and specialized for single tasks. It is also simple and efficient, reconstructing images in under one second, and still outperforming alternatives that require post-processing with visual geometry optimization techniques. The network achieves state-of-the-art results in multiple 3D tasks, including camera parameter estimation, multi-view depth estimation, dense point cloud reconstruction, and 3D point tracking. We also show that using pretrained VGGT as a feature backbone significantly enhances downstream tasks, such as non-rigid point tracking and feed-forward novel view synthesis.

    - Bản gốc mở thẳng bằng *We present VGGT*, bối cảnh tới câu 2 mới có. Cách đó mạnh khi người đọc đã quen bài toán. Khung thì mở bằng bối cảnh, an toàn hơn cho người ngoài ngành.
    - Bản mẫu nhấn vào chỗ khác biệt (*no optimization step*) sớm hơn.

    Tác giả bản gốc: Jianyuan Wang, Minghao Chen, Nikita Karaev, Andrea Vedaldi, Christian Rupprecht, David Novotny. [Phân tích từng câu](../papers/08-vggt.md)

### Bài 12. Superposition { #bai-12 }

**Dữ kiện**

- Mô hình ngôn ngữ càng lớn càng tốt; loss giảm theo quy luật lũy thừa
- Chưa rõ quy luật này từ đâu ra
- Giả thuyết: do *superposition*, tức mô hình biểu diễn nhiều đặc trưng hơn số chiều nó có
- Khi superposition yếu: chỉ có quy luật lũy thừa nếu tần suất đặc trưng cũng theo lũy thừa
- Khi superposition mạnh: loss tỉ lệ nghịch với số chiều, đúng với nhiều kiểu phân bố
- LLM mã nguồn mở nằm ở trường hợp mạnh; quy luật Chinchilla cũng khớp

**Khung bài giải thích, đã chỉnh**

> <b class="so">1</b>[Quy luật quan sát được]. <b class="so">2</b>Why this [quy luật] holds is unclear. <b class="so">3</b>We propose that [giả thuyết], meaning that [giải nghĩa]. <b class="so">4</b>When [điều kiện yếu], [kết quả 1]; when [điều kiện mạnh], [kết quả 2]. <b class="so">5</b>Real [hệ thống] fall in the second case. <b class="so">6</b>This account is consistent with [điều đã biết] and sheds light on [câu hỏi còn mở].

Câu 6 đổi *explains... predicts* thành *is consistent with... sheds light on*. Bài gốc chỉ nói kết quả của mình *phù hợp với* quy luật Chinchilla, nên không được nói mạnh hơn.

<textarea class="viet" data-bai="12" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 12" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (102 từ)"
    > <b class="so">1</b>Larger language models perform better, and their loss falls as a power law of their size. <b class="so">2</b>==Why this== law ==holds is unclear==. <b class="so">3</b>==We propose that== superposition is a key contributor, ==meaning that== models represent more features than they have dimensions. <b class="so">4</b>==When== superposition is weak, loss follows a power law only if feature frequencies do; ==when== it is strong, loss shrinks in inverse proportion to model dimension for many kinds of data. <b class="so">5</b>==Real== open-source LLMs ==fall in the second case==. <b class="so">6</b>==This account is consistent with== the Chinchilla scaling laws ==and sheds light on== when scaling can improve and when it will break down.

??? quote "Bản gốc (196 từ) và so sánh"
    > The success of today's large language models (LLMs) depends on the observation that larger models perform better. However, the origin of this neural scaling law, that loss decreases as a power law with model size, remains unclear. We propose that representation superposition, meaning that LLMs represent more features than they have dimensions, can be a key contributor to loss and cause neural scaling. Based on Anthropic's toy model, we use weight decay to control the degree of superposition, allowing us to systematically study how loss scales with model size. When superposition is weak, the loss follows a power law only if data feature frequencies are power-law distributed. In contrast, under strong superposition, the loss generically scales inversely with model dimension across a broad class of frequency distributions, due to geometric overlaps between representation vectors. We confirmed that open-sourced LLMs operate in the strong superposition regime and have loss scaling inversely with model dimension, and that the Chinchilla scaling laws are also consistent with this behavior. Our results identify representation superposition as a central driver of neural scaling laws, providing insights into questions like when neural scaling laws can be improved and when they will break down.

    - Bản gốc nói cả *cách kiểm soát* superposition (dùng weight decay trên một mô hình đồ chơi). Bản mẫu bỏ, nên người trong ngành sẽ hỏi "làm sao biết?".
    - Bản mẫu gộp hai trường hợp yếu và mạnh vào một câu có hai vế. Bản gốc tách thành A5 và A6, dễ đọc hơn khi mỗi vế dài.

    Tác giả bản gốc: Yizhou Liu, Ziming Liu, Jeff Gore. [Phân tích từng câu](../papers/12-superposition.md)

## Mức 2. Đổi hoặc thêm một hai câu

### Bài 2. Does RL Really { #bai-2 }

**Dữ kiện**

- RLVR (học tăng cường với phần thưởng kiểm chứng được) giúp LLM giỏi toán và lập trình hơn
- Nhiều người tin RLVR dạy mô hình cách suy luận mới, giống RL truyền thống
- Cách thử: đo pass@k với k lớn, tức cho mô hình nhiều lượt thử, trên nhiều mô hình, thuật toán và bài toán
- Mô hình đã học RLVR hơn ở k = 1, nhưng mô hình gốc vượt lên khi k lớn
- Khả năng suy luận quan sát được đều bắt nguồn từ mô hình gốc và bị mô hình gốc giới hạn
- Chưng cất (distillation) từ một mô hình thầy thì có mở rộng được khả năng

**Khung bài phát hiện, đã chỉnh**

> <b class="so">1</b>[Sự thật ngắn về lĩnh vực]. <b class="so">2</b>It is widely assumed that [niềm tin]. <b class="so">3</b>We test this belief by [cách làm]. <b class="so">4</b>Surprisingly, [kết quả trái ngược]: [con số và mốc so sánh]. <b class="so">5</b>The reason is that [cơ chế]. <b class="so">6</b>By contrast, [thứ khác] can [làm được điều đó]. <b class="so">7</b>Our results suggest that [thông điệp].

Bài này không đặt tên cho hiện tượng, nên câu 6 đổi thành một phép so sánh.

<textarea class="viet" data-bai="2" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 2" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (131 từ)"
    > <b class="so">1</b>Reinforcement learning with verifiable rewards (RLVR) has made language models better at math and programming. <b class="so">2</b>==It is widely assumed that== RLVR teaches models new ways to reason, as classical RL does for game-playing agents. <b class="so">3</b>==We test this belief by== giving trained models and their base models many attempts at each problem, measured by pass@k. <b class="so">4</b>==Surprisingly==, the advantage of training disappears: RLVR models win at k = 1, but their base models overtake them when k is large. <b class="so">5</b>==The reason is that== the reasoning we observe comes from the base model and stays within its limits. <b class="so">6</b>==By contrast==, distillation ==can== pass on reasoning patterns that the student did not have. <b class="so">7</b>==Our results suggest that== RLVR in its current form has not yet unlocked new reasoning, and that better RL paradigms are needed.

??? quote "Bản gốc (261 từ) và so sánh"
    > Reinforcement Learning with Verifiable Rewards (RLVR) has recently demonstrated notable success in enhancing the reasoning performance of large language models (LLMs), particularly on mathematics and programming tasks. Similar to how traditional RL helps agents explore and learn new strategies, RLVR is believed to enable LLMs to continuously self-improve, thus acquiring novel reasoning abilities beyond those of the corresponding base models. In this study we critically examine the current state of RLVR by systematically probing the reasoning capability boundaries of RLVR-trained LLMs across various model families, RL algorithms, and math, coding, and visual reasoning benchmarks, using pass@k at large k values as the evaluation metric. Surprisingly, we find that the current training setup does not elicit fundamentally new reasoning patterns. While RLVR-trained models outperform their base models at small k (e.g., k = 1), the base models achieve a higher pass@k score when k is large. Coverage and perplexity analyses show that the observed reasoning abilities originate from and are bounded by the base model. Treating the base model as an upper bound, our quantitative analysis shows that six popular RLVR algorithms perform similarly and remain far from optimal in leveraging the potential of the base model. By contrast, we find that distillation can introduce new reasoning patterns from the teacher and genuinely expand the model's reasoning capabilities. Overall, our findings suggest that current RLVR methods have not yet realized the potential of RL to elicit truly novel reasoning abilities in LLMs. This highlights the need for improved RL paradigms, such as continual scaling and multi-turn agent-environment interaction, to unlock this potential.

    - Bản gốc viết *is believed to*, bản mẫu viết *It is widely assumed that*. Cả hai đều kể niềm tin mà không nhận là của mình.
    - Bản gốc còn so sáu thuật toán RLVR với nhau (A7). Bản mẫu bỏ để giữ một mạch. Bỏ được không? Tùy bài của bạn có cần khoe ý đó.

    Tác giả bản gốc: Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Yang Yue, Shiji Song, Gao Huang. [Phân tích từng câu](../papers/02-rlvr.md)

### Bài 3. Flexibility Trap { #bai-3 }

**Dữ kiện**

- Mô hình ngôn ngữ khuếch tán (dLLM) sinh token theo thứ tự bất kỳ, không bắt buộc từ trái sang phải
- Về lý thuyết, tự do như vậy phải suy luận tốt hơn
- Cách thử: so sinh tự do với giải mã từ trái sang phải (ý này lấy từ introduction)
- Thực ra, với toán và lập trình, thứ tự tự do có thể *hạn chế* khả năng suy luận: các lời giải tìm được bị thu hẹp quá sớm
- Vì mô hình né những token khó đoán, mà đó lại là chỗ cần khám phá
- Tên gọi, lấy từ tiêu đề: *flexibility trap*
- Cách làm: JustGRPO, bỏ thứ tự tự do khi học RL và dùng GRPO tiêu chuẩn. Đạt 89,1% trên GSM8K, vẫn giữ được giải mã song song

**Khung bài phát hiện, đã chỉnh**

> <b class="so">1</b>[Sự thật ngắn về lĩnh vực]. <b class="so">2</b>It is widely assumed that [niềm tin]. <b class="so">3</b>We test this belief by [cách làm]. <b class="so">4</b>Surprisingly, [kết quả trái ngược]: [hệ quả cụ thể]. <b class="so">5</b>The reason is that [cơ chế]. <b class="so">6</b>We call this effect [tên]. <b class="so">7</b>We therefore [cách làm mới], which [kết quả, có con số]. <b class="so">8</b>Our results suggest that [thông điệp].

Câu 4 thay con số bằng một hệ quả cụ thể, vì con số duy nhất trong abstract thuộc về phương pháp. Thêm câu 7 cho phương pháp đó.

<textarea class="viet" data-bai="3" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 3" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (117 từ)"
    > <b class="so">1</b>Diffusion language models can generate tokens in any order, not only from left to right. <b class="so">2</b>==It is widely assumed that== this freedom gives them more room to reason. <b class="so">3</b>==We test this belief by== comparing free-order generation with plain left-to-right decoding on math and coding. <b class="so">4</b>==Surprisingly==, the freedom can hold reasoning back: the range of solutions a model reaches collapses too early. <b class="so">5</b>==The reason is that== models use the freedom to skip uncertain tokens, exactly where exploration matters. <b class="so">6</b>==We call this effect== the flexibility trap. <b class="so">7</b>==We therefore== train with standard GRPO in left-to-right order, ==which== reaches 89.1% on GSM8K and keeps parallel decoding. <b class="so">8</b>==Our results suggest that== protecting free order during RL may cost more than it gives.

??? quote "Bản gốc (166 từ) và so sánh"
    > Diffusion Large Language Models (dLLMs) break the rigid left-to-right constraint of traditional LLMs, enabling token generation in arbitrary orders. Intuitively, this flexibility implies a solution space that strictly supersets the fixed autoregressive trajectory, theoretically unlocking superior reasoning potential. However, in this paper, we find that for general reasoning tasks (e.g., mathematics and coding), arbitrary order generation may in fact limit the reasoning potential of dLLMs. We observe that dLLMs tend to exploit this order flexibility to bypass high-uncertainty tokens that are crucial for exploration, which can lead to a premature collapse of solution coverage. This observation motivates a rethink of RL approaches for dLLMs, where considerable complexities, such as handling combinatorial trajectories and intractable likelihoods, are often devoted to preserving this flexibility. We show that effective reasoning can be elicited by simply forgoing arbitrary order and applying standard Group Relative Policy Optimization (GRPO) instead. Our approach, JustGRPO, is minimalist yet surprisingly effective (e.g., 89.1% accuracy on GSM8K) while fully retaining the parallel decoding ability of dLLMs.

    - Bản gốc mở niềm tin bằng *Intuitively* và *theoretically*, không nói là ai tin. Như vậy an toàn hơn *widely assumed* nếu bạn không có trích dẫn.
    - Bản gốc không đặt tên hiện tượng trong abstract dù tiêu đề có sẵn. Bản mẫu tận dụng cái tên đó.

    Tác giả bản gốc: Zanlin Ni, Shenzhi Wang, Yang Yue, Tianyu Yu, Weilin Zhao, Yeguo Hua, Tianyi Chen, Jun Song, Cheng Yu, Bo Zheng, Gao Huang. [Phân tích từng câu](../papers/03-flexibility-trap.md)

### Bài 4. Lost in Conversation { #bai-4 }

**Dữ kiện**

- Người ta dùng LLM bằng cách trò chuyện, và lúc đầu thường nói thiếu thông tin
- Nhưng LLM chủ yếu được đánh giá bằng một lượt, yêu cầu đầy đủ
- Cách thử: mô phỏng hơn 200.000 cuộc trò chuyện, sáu loại bài toán sinh, so một lượt với nhiều lượt
- Mọi mô hình hàng đầu được thử đều kém đi, trung bình giảm 39%
- Năng lực chỉ giảm chút ít; phần lớn là do mất ổn định
- Mô hình đoán bừa từ sớm, vội đưa lời giải cuối, rồi bám vào đó
- Tên gọi, lấy từ tiêu đề: *lost in conversation*

**Khung bài phát hiện, đã chỉnh**

> <b class="so">1</b>[Sự thật ngắn về lĩnh vực]. <b class="so">2</b>Yet evaluation mostly assumes that [điều không khớp thực tế]. <b class="so">3</b>We test this assumption by [cách làm]. <b class="so">4</b>We find that [kết quả]: [con số và mốc so sánh]. <b class="so">5</b>Most of the drop comes from [phần chính], not [phần phụ]. <b class="so">6</b>The reason is that [cơ chế]. <b class="so">7</b>We call this effect [tên]. <b class="so">8</b>Our results suggest that [thông điệp].

Câu 2 không phải niềm tin mà là một giả định trong cách đo. Câu 4 bỏ *Surprisingly*, vì bài gốc nói thí nghiệm *xác nhận*. Thêm câu 5 để mổ xẻ con số.

<textarea class="viet" data-bai="4" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 4" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (123 từ)"
    > <b class="so">1</b>People use language models by talking to them, and they often leave out details at first. <b class="so">2</b>==Yet evaluation mostly assumes that== a user gives one complete instruction in a single turn. <b class="so">3</b>==We test this assumption by== simulating more than 200,000 conversations on six generation tasks. <b class="so">4</b>==We find that== every top model we test gets worse when the conversation has several turns: performance falls by 39% on average. <b class="so">5</b>==Most of the drop comes from== lower reliability, ==not== lower ability. <b class="so">6</b>==The reason is that== models guess missing details early, propose a final answer too soon, and then lean on it. <b class="so">7</b>==We call this effect== getting lost in conversation. <b class="so">8</b>==Our results suggest that== a model that takes a wrong turn does not find its way back.

??? quote "Bản gốc (186 từ) và so sánh"
    > Large Language Models (LLMs) are conversational interfaces. As such, LLMs have the potential to assist their users not only when they can fully specify the task at hand, but also to help them define, explore, and refine what they need through multi-turn conversational exchange. Although analysis of LLM conversation logs has confirmed that underspecification occurs frequently in user instructions, LLM evaluation has predominantly focused on the single-turn, fully-specified instruction setting. In this work, we perform large-scale simulation experiments to compare LLM performance in single- and multi-turn settings. Our experiments confirm that all the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, with an average drop of 39% across six generation tasks. Analysis of 200,000+ simulated conversations decomposes the performance degradation into two components: a minor loss in aptitude and a significant increase in unreliability. We find that LLMs often make assumptions in early turns and prematurely attempt to generate final solutions, on which they overly rely. In simpler terms, we discover that *when LLMs take a wrong turn in a conversation, they get lost and do not recover*.

    - Câu mở của bản gốc chỉ 7 từ. Bản mẫu dài hơn nhưng nói luôn được chuyện *nói thiếu thông tin*.
    - Bản gốc để dành câu hay nhất cho cuối, báo trước bằng *In simpler terms*. Bản mẫu kết bằng cùng ý, nhưng mở bằng *Our results suggest* nên nhẹ hơn.

    Tác giả bản gốc: Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville. [Phân tích từng câu](../papers/04-lost-in-conversation.md)

### Bài 11. Why Diffusion { #bai-11 }

**Dữ kiện**

- Mô hình khuếch tán tạo ra dữ liệu mới, dù đủ lớn để học thuộc dữ liệu huấn luyện
- Chưa rõ cơ chế nào ngăn nó học thuộc
- Giả thuyết: do chính quá trình huấn luyện. Có hai mốc thời gian: mốc sinh tốt đến sớm, mốc học thuộc đến muộn
- Mốc sinh tốt không đổi; mốc học thuộc lùi xa tỉ lệ với số dữ liệu
- Vì vậy khoảng an toàn ở giữa rộng dần khi có thêm dữ liệu
- Kiểm chứng: U-Net trên dữ liệu thật và tổng hợp, cộng lý thuyết trên mô hình random features

**Khung bài giải thích, đã chỉnh**

> <b class="so">1</b>[Quy luật quan sát được]. <b class="so">2</b>Why this [quy luật] holds is unclear. <b class="so">3</b>We propose that [giả thuyết], meaning that [giải nghĩa]. <b class="so">4</b>When [điều kiện yếu], [kết quả 1]; when [điều kiện mạnh], [kết quả 2]. <b class="so">5</b>We confirm this with [thí nghiệm] and with [lý thuyết]. <b class="so">6</b>This account explains [hiện tượng] and predicts [điều kiểm chứng được].

Bài này không xếp hệ thống thật vào trường hợp nào, nên câu 5 đổi thành cách kiểm chứng.

<textarea class="viet" data-bai="11" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 11" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (114 từ)"
    > <b class="so">1</b>Diffusion models can create new data rather than copies, even when they are large enough to memorize their training set. <b class="so">2</b>==Why this== behavior ==holds is unclear==. <b class="so">3</b>==We propose that== training itself protects them, ==meaning that== good samples appear early and memorization only much later. <b class="so">4</b>==When== the training set is small, the two moments lie close together; ==when== it grows, memorization is delayed in proportion to its size, while good samples appear just as early. <b class="so">5</b>==We confirm this with== U-Net experiments on realistic and synthetic data ==and with== a theory of random features models. <b class="so">6</b>==This account explains== how very large models avoid memorization ==and predicts== that the safe window for training widens as data grows.

??? quote "Bản gốc (193 từ) và so sánh"
    > Diffusion models have achieved remarkable success across a wide range of generative tasks. A key challenge is understanding the mechanisms that prevent their memorization of training data and allow generalization. In this work, we investigate the role of the training dynamics in the transition from generalization to memorization. Through extensive experiments and theoretical analysis, we identify two distinct timescales: an early time τ<sub>gen</sub> at which models begin to generate high-quality samples, and a later time τ<sub>mem</sub> beyond which memorization emerges. Crucially, we find that τ<sub>mem</sub> increases linearly with the training set size <i>n</i>, while τ<sub>gen</sub> remains constant. This creates a growing window of training times with <i>n</i> where models generalize effectively, despite showing strong memorization if training continues beyond it. It is only when <i>n</i> becomes larger than a model-dependent threshold that overfitting disappears at infinite training times. These findings reveal a form of implicit dynamical regularization in the training dynamics, which allow to avoid memorization even in highly overparameterized settings. Our results are supported by numerical experiments with standard U-Net architectures on realistic and synthetic datasets, and by a theoretical analysis using a tractable random features model studied in the high-dimensional limit.

    - Bản gốc đưa ký hiệu cho hai mốc thời gian ngay trong abstract. Hợp với người đọc lý thuyết, còn bản mẫu dùng lời thường.
    - Câu mở của bản gốc hợp với mọi bài về diffusion. Bản mẫu mở thẳng bằng câu đố: *đủ lớn để thuộc mà lại không thuộc*.

    Tác giả bản gốc: Tony Bonnaire, Raphaël Urfin, Giulio Biroli, Marc Mézard. [Phân tích từng câu](../papers/11-diffusion-memorize.md)

### Bài 13. 1000 Layers { #bai-13 }

**Dữ kiện**

- Tăng quy mô đã tạo đột phá ở ngôn ngữ và thị giác, nhưng RL thì chưa
- Hầu hết bài RL dùng mạng 2-5 lớp; bài này tăng tới 1024 lớp
- RL tự giám sát: tác tử tự khám phá để đạt mục tiêu, không có phần thưởng hay người làm mẫu
- Hiệu quả tăng 2 tới 50 lần trên thuật toán contrastive RL, ở các bài di chuyển và thao tác mô phỏng; hơn các baseline cùng loại
- Mạng sâu hơn không chỉ thành công nhiều hơn mà còn học được hành vi khác hẳn

**Khung bài phương pháp, đã chỉnh**

> <b class="so">1</b>Despite [tiến bộ], [điều vẫn chưa làm được]. <b class="so">2</b>We show that [điều làm được]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [thứ vừa có], [ai] can [khả năng mới]. <b class="so">5</b>On [bài toán], [tên] [kết quả, có con số] compared with [mốc so sánh]. <b class="so">6</b>[Ý nghĩa rộng hơn].

Bài này không đặt tên cho phương pháp, nên câu 2 đổi *We present* thành *We show that*.

<textarea class="viet" data-bai="13" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 13" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (111 từ)"
    > <b class="so">1</b>==Despite== the gains that scale has brought to language and vision, reinforcement learning (RL) has seen little of the kind. <b class="so">2</b>==We show that== self-supervised RL can benefit from networks of up to 1024 layers, where most work uses 2 to 5. <b class="so">3</b>==The key idea is to== scale depth while agents explore on their own, with no rewards and no demonstrations. <b class="so">4</b>==With== this depth, agents ==can== learn new kinds of behavior, not just succeed more often. <b class="so">5</b>==On== simulated locomotion and manipulation tasks, depth improves contrastive RL by 2 to 50 times, a clear lead ==compared with== other goal-conditioned baselines. <b class="so">6</b>Depth, which RL has mostly avoided, may be a key to scaling it.

??? quote "Bản gốc (151 từ) và so sánh"
    > Scaling up self-supervised learning has driven breakthroughs in language and vision, yet comparable progress has remained elusive in reinforcement learning (RL). In this paper, we study building blocks for self-supervised RL that unlock substantial improvements in scalability, with network depth serving as a critical factor. Whereas most RL papers in recent years have relied on shallow architectures (around 2 - 5 layers), we demonstrate that increasing the depth up to 1024 layers can significantly boost performance. Our experiments are conducted in an unsupervised goal-conditioned setting, where no demonstrations or rewards are provided, so an agent must explore (from scratch) and learn how to maximize the likelihood of reaching commanded goals. Evaluated on simulated locomotion and manipulation tasks, our approach increases performance on the self-supervised contrastive RL algorithm by 2× - 50×, outperforming other goal-conditioned baselines. Increasing the model depth not only increases success rates but also qualitatively changes the behaviors learned.

    - Bản gốc để điều thú vị nhất, *hành vi khác hẳn*, ở câu cuối có nội dung. Bản mẫu phải đặt nó ở câu 4 vì khung đòi vậy. Thử đổi chỗ xem bản nào hay hơn.
    - Bản gốc dành hẳn một câu 34 từ tả bài toán. Bản mẫu rút còn nửa câu.

    Tác giả bản gốc: Kevin Wang, Ishaan Javali, Michał Bortkiewicz, Tomasz Trzciński, Benjamin Eysenbach. [Phân tích từng câu](../papers/13-1000-layers.md)

## Mức 3. Dựng lại một phần khung

### Bài 1. Safety Alignment { #bai-1 }

**Dữ kiện**

- Tấn công đơn giản, thậm chí fine-tune vô hại, cũng phá được lớp an toàn của LLM
- Nguyên nhân chung: alignment chủ yếu chỉ đổi vài token đầu của câu trả lời
- Tên gọi: *shallow safety alignment*
- Giúp giải thích bốn kiểu tấn công: hậu tố đối kháng, điền sẵn câu trả lời, đổi tham số giải mã, fine-tune
- Cách chữa một: làm alignment sâu hơn vài token đầu, thường chống được tốt hơn một số kiểu tấn công
- Cách chữa hai: hạn chế thay đổi ở các token đầu khi fine-tune, giúp alignment bền hơn

**Khung bài giải thích, đã chỉnh**

> <b class="so">1</b>[Nhiều triệu chứng]. <b class="so">2</b>We argue that many of these [triệu chứng] share one cause: [nguyên nhân]. <b class="so">3</b>We call this problem [tên]. <b class="so">4</b>This account helps explain [các hiện tượng đã biết]. <b class="so">5</b>It also points to a remedy: [cách chữa và mức hiệu quả]. <b class="so">6</b>[Thông điệp].

Bỏ câu *Why... is unclear* và cặp *When... when*. Đây là bài **chẩn đoán**: nhiều triệu chứng, một nguyên nhân, rồi cách chữa.

<textarea class="viet" data-bai="1" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 1" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (94 từ)"
    > <b class="so">1</b>Simple attacks, and even harmless fine-tuning, can undo the safety training of a language model. <b class="so">2</b>==We argue that many of these== failures ==share one cause==: alignment mostly changes the first few tokens of a response. <b class="so">3</b>==We call this problem== shallow safety alignment. <b class="so">4</b>==This account helps explain== why adversarial suffixes, prefilled answers, altered decoding parameters and fine-tuning all work as attacks. <b class="so">5</b>==It also points to a remedy==: extending alignment past those first tokens often improves robustness, and protecting them during fine-tuning makes safety last longer. <b class="so">6</b>Safety alignment has to go deeper than the opening words.

??? quote "Bản gốc (208 từ) và so sánh"
    > The safety alignment of current Large Language Models (LLMs) is vulnerable. Relatively simple attacks, or even benign fine-tuning, can jailbreak aligned models. We argue that many of these vulnerabilities are related to a shared underlying issue: safety alignment can take shortcuts, wherein the alignment adapts a model's generative distribution primarily over only its very first few output tokens. We refer to this issue as shallow safety alignment. In this paper, we present case studies to explain why shallow safety alignment can exist and provide evidence that current aligned LLMs are subject to this issue. We also show how these findings help explain multiple recently discovered vulnerabilities in LLMs, including the susceptibility to adversarial suffix attacks, prefilling attacks, decoding parameter attacks, and fine-tuning attacks. Importantly, we discuss how this consolidated notion of shallow safety alignment sheds light on promising research directions for mitigating these vulnerabilities. For instance, we show that deepening the safety alignment beyond just the first few tokens can often meaningfully improve robustness against some common exploits. Finally, we design a regularized finetuning objective that makes the safety alignment more persistent against fine-tuning attacks by constraining updates on initial tokens. Overall, we advocate that future safety alignment should be made more than just a few tokens deep.

    - Bản gốc mở bằng một câu 11 từ rất thẳng: alignment *is vulnerable*. Bản mẫu gộp hai câu đầu, mất cái giật mình đó.
    - Bản gốc dùng cả một câu (A5) để nói *sẽ trình bày bằng chứng*. Bản mẫu bỏ, vì câu ấy nói việc sẽ làm chứ không nói điều tìm ra.

    Tác giả bản gốc: Xiangyu Qi, Ashwinee Panda, Kaifeng Lyu, Xiao Ma, Subhrajit Roy, Ahmad Beirami, Prateek Mittal, Peter Henderson. [Phân tích từng câu](../papers/01-safety-alignment.md)

### Bài 5. How much memorize { #bai-5 }

**Dữ kiện**

- Nhiều nghiên cứu về việc mô hình học thuộc, nhưng khó tách *học thuộc* khỏi *khái quát hóa*
- Đề xuất một cách ước lượng mô hình biết bao nhiêu về một điểm dữ liệu
- Tách làm hai: điều mô hình giữ về đúng bộ dữ liệu đó, và điều nó hiểu về quá trình sinh ra dữ liệu
- Khi loại bỏ hẳn phần khái quát, đo được sức chứa: khoảng 3,6 bit mỗi tham số, với mô hình kiểu GPT
- Khi tăng dữ liệu: học thuộc tới khi đầy, rồi mới bắt đầu khái quát, và học thuộc giảm đi
- Huấn luyện hàng trăm mô hình, rút ra quy luật nối sức chứa và lượng dữ liệu với membership inference

**Khung bài phương pháp, đã chỉnh**

> <b class="so">1</b>Despite [tiến bộ], [điều vẫn chưa làm được]. <b class="so">2</b>We present a [loại] that [làm gì]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [điều kiện đặc biệt], we can [đo được gì]: [con số]. <b class="so">5</b>As [yếu tố] grows, [diễn biến]. <b class="so">6</b>[Ý nghĩa rộng hơn].

Đây là bài về **cách đo**, không có đối thủ để so. Câu 4 trở thành phép đo, câu 5 kể diễn biến khi thay đổi một yếu tố.

<textarea class="viet" data-bai="5" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 5" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (110 từ)"
    > <b class="so">1</b>==Despite== many studies of memorization in language models, it is still hard to tell memorizing from generalizing. <b class="so">2</b>==We present a== method ==that== estimates how much a model knows about a single datapoint. <b class="so">3</b>==The key idea is to== split this knowledge into what the model keeps about one dataset and what it understands about the process behind the data. <b class="so">4</b>==With== generalization removed, ==we can== measure capacity directly: GPT-style models hold about 3.6 bits per parameter. <b class="so">5</b>==As== the training set ==grows==, models memorize until they are full, then start to generalize and memorize less. <b class="so">6</b>From hundreds of trained models, we derive scaling laws that link capacity and data size to membership inference.

??? quote "Bản gốc (163 từ) và so sánh"
    > We propose a new method for estimating how much a model knows about a datapoint and use it to measure the capacity of modern language models. Prior studies of language model memorization have struggled to disentangle memorization from generalization. We formally separate memorization into two components: unintended memorization, the information a model contains about a specific dataset, and generalization, the information a model contains about the true data-generation process. When we completely eliminate generalization, we can compute the total memorization, which provides an estimate of model capacity: our measurements estimate that GPT-style models have a capacity of approximately 3.6 bits per parameter. We train language models on datasets of increasing size and observe that models memorize until their capacity fills, at which point "grokking" begins, and unintended memorization decreases as models begin to generalize. We train hundreds of transformer language models ranging from 500K to 1.5B parameters and produce a series of scaling laws relating model capacity and data size to membership inference.

    - Bản gốc mở bằng đóng góp, rồi mới nói vì sao người trước chưa làm được. Bản mẫu làm ngược lại.
    - Bản gốc dùng từ *grokking* cho lúc mô hình bắt đầu khái quát, tiện cho người đã biết từ đó. Bản mẫu chỉ kể điều xảy ra.

    Tác giả bản gốc: John X. Morris, Chawin Sitawarin, Chuan Guo, Narine Kokhlikyan, G. Edward Suh, Alexander M. Rush, Kamalika Chaudhuri, Saeed Mahloujifar. [Phân tích từng câu](../papers/05-memorize.md)

### Bài 6. Evaluation Artifacts { #bai-6 }

**Dữ kiện**

- Có rất nhiều cách hợp lý để đánh giá AI tạo sinh
- Phân tích 40 bài về thiên kiến giới và chủng tộc khi dùng AI sàng lọc hồ sơ xin việc
- Các bài này hỏi cùng một câu, dùng cách làm giống nhau, mà kết luận rất khác nhau
- Tách thiết kế của chúng thành 46 chiều, theo một khung mượn từ khoa học xã hội
- Chạy lại 762 đánh giá, trộn các lựa chọn thiết kế với nhau
- Đổi thiết kế làm đổi kết luận tới 81% số lần
- Nhưng ở vài trường hợp vẫn đoán trước được kết quả của thiết kế chưa thử, R² trung bình 0,779
- Một đánh giá đứng riêng, dù làm kỹ, cũng có thể cho biết rất ít

**Khung bài phát hiện, đã chỉnh**

> <b class="so">1</b>[Sự thật ngắn về lĩnh vực]. <b class="so">2</b>One would expect [kỳ vọng hợp lý]. <b class="so">3</b>We test this expectation by [cách làm]. <b class="so">4</b>We find that [kết quả]: [con số]. <b class="so">5</b>However, [điều bất ngờ thứ hai]: [con số]. <b class="so">6</b>Our results suggest that [thông điệp].

Câu 2 là một *kỳ vọng*, không phải niềm tin có người nói ra. Bỏ câu nguyên nhân và câu đặt tên. Thêm cú rẽ *However*. Có dữ kiện thừa: hãy tự chọn bỏ cái nào.

<textarea class="viet" data-bai="6" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 6" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (107 từ)"
    > <b class="so">1</b>Generative AI can be evaluated in many reasonable ways. <b class="so">2</b>==One would expect== studies that ask the same question with similar methods to agree. <b class="so">3</b>==We test this expectation by== examining 40 papers on gender and racial bias in AI resume screening, then running 762 evaluations that recombine their design choices. <b class="so">4</b>==We find that== conclusions are fragile: a different design changes them up to 81% of the time. <b class="so">5</b>==However==, the changes are not always random: in some settings, a model can predict the results of unseen designs, with a mean R² of 0.779. <b class="so">6</b>==Our results suggest that== one evaluation, even a careful one, can say little on its own.

??? quote "Bản gốc (256 từ) và so sánh"
    > Generative AI supports a remarkable diversity of tasks, variation in how those tasks are formulated, and a wide range of input types. This same flexibility also creates many researcher degrees of freedom in the design of evaluations, where even seemingly minor design differences can substantially affect findings. We demonstrate this phenomenon through an analysis of 40 papers on gender and racial bias in generative AI resume screening. Although these studies address the same broad research question and rely on similar methods, they reach strikingly different conclusions. To understand this divergence, we adapt recent work on integrative experiment design from the social sciences, and decompose the evaluation designs in these papers into 46 distinct dimensions along which the studies exhibit considerable variation. We then run 762 counterfactual evaluations by combinatorially varying the evaluation design choices from these original papers to see how conclusions shift under the reasonable alternatives adopted in other papers. We find that results are remarkably fragile: a different design choice changes the conclusion from the reproduced evaluations as much as 81% of the time. However, this fragility is not always idiosyncratic. In some settings, we can train a model that predicts the result of unseen evaluation designs with a mean held-out predictive R² of 0.779, revealing that seemingly fragile evaluation results may still have a learnable structure. Overall, these findings suggest that even rigorous evaluations with reasonable design choices may provide surprisingly limited insight when considered in isolation. We therefore propose large-scale retrospective sensitivity analyses and predictive evaluations as new goals for the field.

    - Bản mẫu bỏ con số 46 và khung khoa học xã hội. Người đọc abstract chưa cần tới hai thứ đó.
    - Bản gốc có câu bản lề rất gọn, chỉ 7 từ (A8), rồi mới đưa con số. Bản mẫu gộp hai việc nên câu 5 nặng hơn.
    - Bản gốc kết bằng lời đề xuất cho cả ngành. Bản mẫu dừng sớm hơn một bước.

    Tác giả bản gốc: Nicole Meister, Hannah Cha, Mohammed Alsobay, Alexandra Chouldechova, P. Alex Dow, Carlos Guestrin, Jennifer Wortman Vaughan, Hanna Wallach, Tatsunori Hashimoto, Solon Barocas. [Phân tích từng câu](../papers/06-evaluation-artifacts.md)

### Bài 7. Roll the dice { #bai-7 }

**Dữ kiện**

- Người ta muốn LLM sáng tạo, nhưng đo sáng tạo trên việc thật thì chủ quan (ý này lấy từ introduction)
- Đề xuất một bộ bài toán nhỏ, là bản tối giản của việc sáng tạo ngoài đời
- Mỗi bài buộc mô hình phải tính trước một bước ẩn: tìm mối nối mới, hoặc dựng khuôn mẫu mới
- Nhờ vậy đo được giới hạn sáng tạo một cách rõ ràng
- Phát hiện 1: học từng token một thì thiển cận; các cách nhiều token (teacherless training, diffusion) cho kết quả đa dạng và mới hơn
- Phát hiện 2: thêm nhiễu ở đầu vào (*seed-conditioning*) tốt ngang temperature sampling, có lúc hơn

**Khung bài phương pháp, đã chỉnh**

> <b class="so">1</b>Despite [mối quan tâm], [điều vẫn khó làm]. <b class="so">2</b>We present [cái gì] that [làm gì]. <b class="so">3</b>The key idea is to [một động từ]. <b class="so">4</b>With [thứ vừa có], we can [khả năng mới]. <b class="so">5</b>We find that [phát hiện 1]. <b class="so">6</b>We also find that [phát hiện 2]. <b class="so">7</b>[Ý nghĩa rộng hơn].

Đóng góp là một **bộ bài thử** cộng hai phát hiện. Câu 5 tách làm đôi, vì hai phát hiện nói về hai chuyện khác nhau.

<textarea class="viet" data-bai="7" rows="7" spellcheck="true" lang="en" aria-label="Bài viết của bạn, bài 7" placeholder="Viết abstract của bạn ở đây"></textarea>

??? success "Bản viết lại mẫu, do trang này viết (123 từ)"
    > <b class="so">1</b>==Despite== the interest in creative language models, creativity is hard to measure on real tasks. <b class="so">2</b>==We present== a set of small algorithmic tasks ==that== stand in for open-ended creative work. <b class="so">3</b>==The key idea is to== require a hidden planning step, where the model must find new connections or build new patterns. <b class="so">4</b>==With== these tasks, ==we can== measure the creative limits of a model under full control. <b class="so">5</b>==We find that== learning one token at a time is short-sighted, while multi-token methods such as teacherless training and diffusion give more diverse and original output. <b class="so">6</b>==We also find that== adding noise to the input works as well as temperature sampling, and sometimes better. <b class="so">7</b>Creative models may have to move past both next-token learning and temperature sampling.

??? quote "Bản gốc (174 từ) và so sánh"
    > We design a suite of minimal algorithmic tasks that are a loose abstraction of open-ended real-world tasks. This allows us to cleanly and controllably quantify the creative limits of the present-day language model. Much like real-world tasks that require a creative, far-sighted leap of thought, our tasks require an implicit, open-ended stochastic planning step that either (a) discovers new connections in an abstract knowledge graph (like in wordplay, drawing analogies, or research) or (b) constructs new patterns (like in designing math problems or new proteins). In these tasks, we empirically and conceptually argue how next-token learning is myopic; multi-token approaches, namely teacherless training and diffusion models, comparatively excel in producing diverse and original output. Secondly, to elicit randomness without hurting coherence, we find that injecting noise at the input layer (dubbed seed-conditioning) works surprisingly as well as (and in some conditions, better than) temperature sampling from the output layer. Thus, our work offers a principled, minimal test-bed for analyzing open-ended creative skills, and offers new arguments for going beyond next-token learning and temperature sampling.

    - Câu dài nhất của bản gốc (A3) có 52 từ vì chèn nhiều ví dụ đời thật: chơi chữ, đặt đề toán, thiết kế protein. Bản mẫu gọn hơn nhưng khô hơn.
    - Bản gốc nói đây là *loose abstraction*, tự nhận là chỉ gần giống việc thật. Bản mẫu viết *stand in for*, cần cẩn thận hơn.

    Tác giả bản gốc: Vaishnavh Nagarajan, Chen Henry Wu, Charles Ding, Aditi Raghunathan. [Phân tích từng câu](../papers/07-roll-the-dice.md)
