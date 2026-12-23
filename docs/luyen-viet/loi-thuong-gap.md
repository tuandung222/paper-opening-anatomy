# Lỗi hay gặp của người Việt

Phần lớn các lỗi này đến từ việc dịch thẳng từ tiếng Việt. Câu ví dụ do trang này tự viết.

## Cấu trúc câu

| Hay viết | Nên viết | Vì sao |
|---|---|---|
| *Although caches are fast, **but** they go stale.* | *Although caches are fast, they go stale.* | Tiếng Việt có *tuy... nhưng*; tiếng Anh chỉ dùng một từ |
| *With our method, **it** can reduce errors.* | *Our method reduces errors.* | Đưa thứ gây ra hành động lên làm chủ ngữ |
| *By using a small model, **the errors** are reduced.* | *By using a small model, **we** reduce errors.* | Người *using* phải là chủ ngữ của vế sau |
| *The cache is fast, **however** it is stale.* | *The cache is fast. **However,** it is stale.* | *However* không nối được hai câu bằng dấu phẩy |
| *The model is small, it runs fast.* | *The model is small, **so** it runs fast.* | Hai câu trọn vẹn cần từ nối hoặc dấu chấm |
| *The results of the experiment **shows**...* | *The results of the experiment **show**...* | Động từ chia theo *results* |

## Động từ và giới từ

| Hay viết | Nên viết |
|---|---|
| *allow **to reduce** errors* | *allow **us to reduce** errors* hoặc *help reduce errors* |
| *research **about** caching* | *research **on** caching* |
| *discuss **about** the results* | *discuss the results* |
| *emphasize **on** speed* | *emphasize speed* |
| *contribute **for** the field* | *contribute **to** the field* |
| *compare **with** no baseline named* | *compare X **with** / **to** Y*, luôn nêu Y |

!!! example "Bài được giải cao nhất cũng mắc"
    Câu dưới viết *allow to avoid*, thiếu tân ngữ. Đúng ra là *allow models to avoid* hoặc *help avoid*.

    > These findings reveal a form of implicit dynamical regularization in the training dynamics, which allow to avoid memorization even in highly overparameterized settings.<br><small>[Why Diffusion, A8](../papers/11-diffusion-memorize.md#a8)</small>


## Mạo từ và danh từ

| Hay viết | Nên viết | Vì sao |
|---|---|---|
| *We propose **method**...* | *We propose **a** method...* | Lần đầu nhắc tới: *a/an* |
| ***A method** works by...* (nhắc lại) | ***The method** works by...* | Người đọc đã biết cái nào: *the* |
| ***The caching** is widely used.* | ***Caching** is widely used.* | Nói chung chung: bỏ mạo từ |
| *many **researches*** | *many **studies*** | *Research* không đếm được |
| ***evidences**, **informations**, **feedbacks*** | *evidence, information, feedback* | Không có số nhiều |

**Mẹo:** với mỗi danh từ đếm được số ít, hỏi "người đọc đã biết cái nào chưa?". Chưa thì *a*, rồi thì *the*. Không bao giờ để trống.

## Thì

| Nói về | Thì | Ví dụ |
|---|---|---|
| Việc bài này làm | Hiện tại | *We present... We show that...* |
| Kết quả và sự thật | Hiện tại | *Caches go stale within hours.* |
| Xu hướng tới nay | Hiện tại hoàn thành | *Prior work has focused on...* |
| Thao tác thí nghiệm đã xong | Quá khứ | *We trained each model for ten epochs.* |

Abstract và intro gần như toàn dùng hiện tại. Trong 13 bài, chỉ 2 bài có câu kể kết quả của mình ở quá khứ (*we observed*, *we confirmed*).

## Cách diễn đạt

| Hay viết | Nên viết | Vì sao |
|---|---|---|
| *This is important.* | *This gap is important.* | *This* đứng một mình bắt người đọc đoán |
| *Our method is **faster**.* | *Our method is faster **than** a fixed schedule.* | So sánh phải có mốc |
| *The results **prove**...* | *The results **show**...* | *Prove* dành cho toán |
| ***On the other hand**, it is also simple.* | *It is also simple.* | Cụm này báo hiệu trái ngược, không phải cộng thêm |
| ***Besides**, we test...* | *We also test...* | *Besides* nghe như văn nói |
| *A and B are 3 and 5, **respectively*** (đã rõ) | *A is 3 and B is 5* | *Respectively* bắt người đọc dò ngược lên |
| *query result expiry time prediction model* | *a model that predicts when query results expire* | Quá ba danh từ liền nhau thì tách ra |

## Tự kiểm nhanh

Tìm trong bản nháp của bạn, bằng Ctrl+F:

- [ ] `but` gần `Although`
- [ ] `, however`
- [ ] `This is`, `This shows`, `This means`: *this* nào?
- [ ] `allow to`, `enable to`, `allows to`
- [ ] `researches`, `evidences`, `informations`
- [ ] `prove`
- [ ] `novel`, `powerful`, `effective`: có con số nào thay được không?
