# Giải phẫu abstract và introduction

Trang này phân tích cách viết **abstract** và **introduction** của 13 paper được giải tại ICLR, ICML, NeurIPS và CVPR 2025-2026. Câu hỏi duy nhất: **vì sao đọc chúng lại dễ theo dõi đến vậy?**

## Câu trả lời ngắn

Không phải vì câu ngắn. Trung bình mỗi câu trong intro của 13 bài dài **17-27 từ**, có câu hơn 50 từ. Đọc kỹ thì thấy bốn điều lặp lại:

1. **Mỗi câu bắt đầu từ thứ người đọc vừa biết**, rồi mới đưa ra thứ mới.
2. **Mỗi đoạn trả lời câu hỏi mà đoạn trước vừa gợi ra.**
3. **Câu ngắn thì hiếm, và hay nằm ở chỗ quan trọng.** Chỉ 3 trong 13 abstract có câu từ 12 từ trở xuống.
4. **Ý chính có một cái tên, và những bài tốt nhất giữ nguyên tên đó đến cuối.**

## Đọc theo nhu cầu

| Bạn đang cần | Đọc |
|---|---|
| Viết câu văn trôi hơn | [Nghệ thuật dẫn người đọc](nghe-thuat/dan-nguoi-doc.md) |
| Viết abstract | [Khuôn abstract](nghe-thuat/abstract.md) |
| Viết introduction | [Khuôn introduction](nghe-thuat/introduction.md) |
| Tìm mẫu câu để dùng ngay | [Pattern và mẫu câu](luyen-viet/mau-cau.md) |
| Chọn từ cho đúng | [Từ vựng](luyen-viet/tu-vung.md) |
| Tránh lỗi dịch từ tiếng Việt | [Lỗi hay gặp](luyen-viet/loi-thuong-gap.md) |
| Luyện tập | [Bài tập có đáp án](luyen-viet/bai-tap.md) |
| Tự viết lại abstract của 13 bài | [Thử thách abstract](luyen-viet/thu-thach.md) |
| Tự viết lại introduction của 13 bài | [Thử thách introduction](luyen-viet/thu-thach-intro.md) |
| Sửa bản nháp đã có | [Quy trình và checklist](thuc-hanh.md) |

## 13 paper

| Paper | Hội nghị | Học được gì |
|---|---|---|
| [1. Safety Alignment](papers/01-safety-alignment.md) | ICLR 2025 | Đặt tên cho vấn đề |
| [2. Does RL Really...](papers/02-rlvr.md) | NeurIPS 2025 | Phản biện mà không gây phòng thủ |
| [3. The Flexibility Trap](papers/03-flexibility-trap.md) | ICML 2026 | Kể một nghịch lý |
| [4. Lost in Conversation](papers/04-lost-in-conversation.md) | ICLR 2026 | Mở từ trải nghiệm, chốt bằng lời thường |
| [5. How much do LMs memorize?](papers/05-memorize.md) | ICML 2026 | Định nghĩa lại khái niệm |
| [6. Evaluation Artifacts](papers/06-evaluation-artifacts.md) | NeurIPS 2026 | Thu hẹp từ rộng xuống cụ thể |
| [7. Roll the dice](papers/07-roll-the-dice.md) | ICML 2025 | Viết chặt về điều mơ hồ |
| [8. VGGT](papers/08-vggt.md) | CVPR 2025 | Để sự đơn giản tự nói |
| [9. D4RT](papers/09-d4rt.md) | CVPR 2026 | Intro ngắn, đổi cách nhìn bài toán |
| [10. Motion Attribution](papers/10-motion-attribution.md) | ICML 2026 | Khuôn intro dễ dùng lại nhất |
| [11. Why Diffusion Models Don't Memorize](papers/11-diffusion-memorize.md) | NeurIPS 2025 | Dẫn bằng phép loại trừ |
| [12. Superposition](papers/12-superposition.md) | NeurIPS 2025 | Hai trường hợp đối xứng |
| [13. 1000 Layer Networks](papers/13-1000-layers.md) | NeurIPS 2025 | Gỡ phản đối từ sớm |

**Chưa biết bắt đầu từ đâu?** Đọc bài 10 để có khuôn, bài 1 để thấy nhịp câu, bài 3 để thấy cách nối ý.

## Quy ước

- **A3** là câu thứ 3 của abstract. **I2.5** là câu thứ 5, đoạn thứ 2 của introduction. Trong trang từng paper, nút **Mở bản gốc tại đây** hiện đúng đoạn đó của introduction.
- Biểu đồ nhịp câu: mỗi cột là một câu, cột càng cao câu càng dài, số bên dưới là số đoạn. <span class="key key-short"></span> ≤12 từ, <span class="key key-mid"></span> 13-34 từ, <span class="key key-long"></span> ≥35 từ.
- **Abstract được trích nguyên văn**, vì arXiv phát hành phần mô tả bài báo, gồm cả abstract, theo [CC0](https://info.arxiv.org/help/license/index.html). Chỗ ==tô vàng== là cụm đáng học.
- **Introduction không được chép vào đây**, vì vẫn thuộc bản quyền tác giả. Bản gốc hiện ra khi bấm nút là do arXiv phục vụ, và chỉ tải khi bạn bấm.
- Các khung *Mẫu*, câu điền thử, bản viết lại mẫu và bài tập là do trang này tự viết, trừ khi có ghi nguồn. Tên tác giả và giấy phép từng bài: [Nguồn và bản quyền](nguon.md).

## Giới hạn

- **Giải thưởng trao cho nghiên cứu, không trao cho câu văn.** Trang này cũng không so với các bài viết kém. Vì vậy hãy coi đây là quan sát từ 13 ví dụ tốt, không phải bằng chứng rằng viết như thế thì sẽ được giải.
- **Bài được giải vẫn có chỗ viết chưa hay.** Mỗi trang đều có mục *Chỗ còn khó đọc*. Đừng bắt chước tất cả.
- Nhận xét về văn phong là ý kiến phân tích, không phải đánh giá của hội đồng trao giải. Phân tích dựa trên bản arXiv, có thể khác bản chính thức.
