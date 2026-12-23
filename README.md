# Giải phẫu abstract và introduction

Phân tích cách viết abstract và introduction của 13 paper được giải tại ICLR, ICML, NeurIPS và CVPR 2025-2026: từng câu, từng đoạn, và nghệ thuật dẫn người đọc.

**Trang web:** https://tuandung222.github.io/paper-writing-anatomy/

## Xem ở máy

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Mở http://127.0.0.1:8000/paper-writing-anatomy/

## Đưa lên GitHub Pages

1. Tạo repo `paper-writing-anatomy` trên GitHub, để công khai (Pages cho repo riêng tư cần gói trả phí).
2. Vào **Settings → Pages → Build and deployment → Source**, chọn **GitHub Actions**. Làm bước này trước khi push, nếu không lần deploy đầu sẽ lỗi.
3. Push nhánh `main`. Workflow `.github/workflows/deploy.yml` sẽ build và deploy. Từ đó, mỗi lần push là trang tự cập nhật.

Nếu dùng tài khoản hoặc tên repo khác, sửa `site_url` và `repo_url` trong `mkdocs.yml`.

## Thêm một paper

1. Thêm một dòng vào `data/papers.json` (`arxiv`, `slug`, `short`).
2. Chạy `python3 scripts/measure.py <arxiv-id>` để đo nhịp câu và vẽ biểu đồ.
3. Chép `templates/paper.md` thành `docs/papers/<slug>.md`, thay `SLUG`, rồi viết phân tích.
4. Thêm trang vào `nav` trong `mkdocs.yml` và vào bảng ở `docs/index.md`.

## Về bản quyền

Repo chỉ chứa phân tích, số đo và khung câu tự viết. Không lưu nội dung hay hình của paper gốc. Bản quyền các paper thuộc về tác giả của chúng.
