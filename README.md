# Giải phẫu abstract và introduction

Phân tích cách viết abstract và introduction của 13 paper được giải tại ICLR, ICML, NeurIPS và CVPR 2025-2026: từng câu của abstract, từng đoạn của introduction, và cách họ dẫn người đọc. Có thêm mục Luyện viết để tham khảo.

**Trang web:** https://tuandung222.github.io/paper-opening-anatomy/

## Xem ở máy

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Mở http://127.0.0.1:8000/paper-opening-anatomy/

## Đưa lên GitHub Pages

1. Tạo repo `paper-opening-anatomy` trên GitHub, để công khai (Pages cho repo riêng tư cần gói trả phí).
2. Vào **Settings → Pages → Build and deployment → Source**, chọn **GitHub Actions**. Làm bước này trước khi push, nếu không lần deploy đầu sẽ lỗi.
3. Push nhánh `main`. Workflow `.github/workflows/deploy.yml` sẽ build và deploy. Từ đó, mỗi lần push là trang tự cập nhật.

Nếu dùng tài khoản hoặc tên repo khác, sửa `site_url` và `repo_url` trong `mkdocs.yml`.

## Thêm một paper

1. Thêm một dòng vào `data/papers.json` (`arxiv`, `slug`, `short`, `title`, `authors`, `license`).
2. Chạy `python3 scripts/measure.py <arxiv-id>` để đo nhịp câu và vẽ biểu đồ.
3. Chép `templates/paper.md` thành `docs/papers/<slug>.md`, thay `SLUG`, rồi viết phân tích.
4. Thêm trang vào `nav` trong `mkdocs.yml` và vào bảng ở `docs/index.md`, `docs/nguon.md`.

## Về bản quyền

- **Abstract** được trích nguyên văn từ metadata của arXiv, phát hành theo [CC0](https://info.arxiv.org/help/license/index.html).
- **Introduction** không được chép lại; các trang chỉ phân tích, dẫn link, và khi người đọc bấm nút thì mở đúng đoạn đó trực tiếp từ arXiv. Bản quyền thuộc về tác giả. Trước khi trích thêm, hãy xem giấy phép của từng bài ở trang arXiv.
- Phân tích, số đo, khung, mẫu câu, bản viết lại mẫu và bài tập là của repo này, theo [CC BY 4.0](LICENSE). Giấy phép này không áp dụng cho abstract và nội dung của các paper.
- Tên tác giả và giấy phép từng paper: [docs/nguon.md](docs/nguon.md).
