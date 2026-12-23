# Bài tập có đáp án

Tự làm trước, rồi mới mở đáp án. Đáp án là *một* cách viết tốt, không phải cách duy nhất.

## Bài 1. Nối câu bằng "cũ trước, mới sau"

Viết lại để câu sau bắt đầu từ thứ câu trước vừa nói.

1. *Language models memorize training data. Privacy risks are created by memorization.*
2. *We train a small model. Expiry times are predicted by this model.*
3. *Users often give incomplete instructions. Wrong assumptions are made by models when instructions are incomplete.*

??? success "Đáp án"
    1. *Language models memorize training data. **This memorization** creates privacy risks.*
    2. *We train a small model. **It** predicts expiry times.*
    3. *Users often give incomplete instructions. **Faced with such gaps**, models make wrong assumptions.*

    Cả ba đều làm một việc: đưa thứ vừa nhắc lên đầu câu, và bỏ thể bị động.

## Bài 2. Chọn từ nối

Điền *while, however, instead, thus*, hoặc **để trống**.

1. *Most caches use one schedule. ______, FreshCache gives each result its own.*
2. *______ short expiry times keep results fresh, they waste computation.*
3. *Popular results rarely change. ______, refreshing them often is wasteful.*
4. *We test on three query logs. ______ the logs cover web, shopping and news search.*

??? success "Đáp án"
    1. ***Instead***. Thay cái này bằng cái khác. *However* cũng được, nhưng kém rõ hơn.
    2. ***While***. Hai vế trái nhau trong một câu.
    3. ***Thus***. Câu sau suy ra từ câu trước.
    4. **Để trống.** *The logs* đã tự nối. Thêm *Moreover* là thừa.

## Bài 3. Chỉnh độ mạnh

Bạn thử trên ba bộ dữ liệu tiếng Anh, giảm lỗi 40%. Câu nào vừa mức? Sửa hai câu còn lại.

1. *FreshCache proves that fixed schedules are useless.*
2. *FreshCache cuts stale answers by 40% on three English query logs.*
3. *It may be possible that FreshCache could potentially help to reduce some errors.*

??? success "Đáp án"
    **Câu 2 vừa mức**: có con số, có phạm vi.

    - Câu 1 quá tay: *Our results suggest that fixed schedules leave much room for improvement.*
    - Câu 3 quá yếu, bốn từ dè dặt cho một ý: *FreshCache reduces errors in most of our tests.*

## Bài 4. Sửa lỗi

1. *Although our method is simple, but it is effective.*
2. *This allows to improve the accuracy.*
3. *Many researches focus on this problem.*
4. *By adding noise, the accuracy increases.*
5. *We propose novel framework for caching.*

??? success "Đáp án"
    1. *Although our method is simple, it is effective.* Bỏ *but*.
    2. *This change improves accuracy.* Thêm danh từ sau *this*, và dùng thẳng động từ chính.
    3. *Many studies address this problem.*
    4. *Adding noise increases accuracy.* Biến việc *adding noise* thành chủ ngữ.
    5. *We propose a framework that [làm gì].* Thêm *a*, và thay *novel* bằng việc nó làm.

## Bài 5. Xếp lại một abstract thật

Tám câu dưới đây là abstract của một bài được giải ở ICLR 2026, đã bị xáo thứ tự. Xếp lại, và gạch chân từ nào giúp bạn đoán ra.

(a) Analysis of 200,000+ simulated conversations decomposes the performance degradation into two components: a minor loss in aptitude and a significant increase in unreliability.

(b) Although analysis of LLM conversation logs has confirmed that underspecification occurs frequently in user instructions, LLM evaluation has predominantly focused on the single-turn, fully-specified instruction setting.

(c) In simpler terms, we discover that *when LLMs take a wrong turn in a conversation, they get lost and do not recover*.

(d) Large Language Models (LLMs) are conversational interfaces.

(e) Our experiments confirm that all the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, with an average drop of 39% across six generation tasks.

(f) As such, LLMs have the potential to assist their users not only when they can fully specify the task at hand, but also to help them define, explore, and refine what they need through multi-turn conversational exchange.

(g) We find that LLMs often make assumptions in early turns and prematurely attempt to generate final solutions, on which they overly rely.

(h) In this work, we perform large-scale simulation experiments to compare LLM performance in single- and multi-turn settings.

??? success "Đáp án"
    **d → f → b → h → e → a → g → c**

    - **d** không dựa vào câu nào, nên đứng đầu.
    - **f** mở bằng *As such*, phải có câu trước để dựa vào.
    - **b** nêu khoảng trống, nên đứng trước việc đã làm.
    - **h** có *In this work*, bắt đầu phần đóng góp.
    - **e** nhắc *Our experiments*, nên theo sau **h**.
    - **a** mổ xẻ *the performance degradation*, tức mức giảm vừa nêu ở **e**.
    - **g** nói nguyên nhân cụ thể.
    - **c** có *In simpler terms*, nói lại tất cả.

    Một abstract tốt gần như chỉ xếp được theo một cách. Thử xáo abstract của chính bạn: nếu xếp kiểu nào cũng được, các câu chưa thật sự nối nhau.

    [Xem phân tích từng câu](../papers/04-lost-in-conversation.md)

## Bài 6. Sửa một abstract từ dở thành tốt

Đọc bản nháp này và tự ghi ra ít nhất năm vấn đề. Đề tài và số liệu là giả định.

> In recent years, caching has achieved great success in many search systems. Caches are very important and many researches focus on them. However, there are still some problems. In this paper, we propose a novel method named FreshCache. FreshCache uses a small model and it can predict the expiry time, besides it is also very simple and effective. We conduct extensive experiments on three datasets. The results prove that our method is better than the baselines and it has a lot of potential applications.

??? question "Các vấn đề"
    1. Hai câu đầu đúng với mọi đề tài.
    2. *Some problems*: vấn đề nào?
    3. *Novel, simple, effective*: ba lời khen, không bằng chứng.
    4. Không nói **vì sao** dự đoán thời hạn lại có ích.
    5. *Better than the baselines*: hơn bao nhiêu, hơn ai?
    6. Câu cuối không để lại điều gì.
    7. Lỗi tiếng Anh: *many researches*, *besides*, *prove*, *a lot of*.

??? example "Bước 1. Tìm một ý chính"
    Trước khi sửa câu, trả lời: *nếu người đọc chỉ nhớ một điều thì là điều gì?*

    > Kết quả tìm kiếm cũ đi với tốc độ khác nhau, nhưng bộ nhớ đệm lại xóa chúng theo cùng một lịch.

    Câu nào không phục vụ ý này thì bỏ.

??? example "Bước 2. Viết lại phần mở và khoảng trống"
    > Search engines cache results to answer faster. But results change at very different rates, and most caches expire them all on one fixed schedule.

    Câu một chỉ còn 7 từ. Câu hai bắt đầu lại từ *results*, rồi chỉ ra đúng chỗ lệch. Dùng [mẫu 1 và 2](mau-cau.md#1-mo-boi-canh).

??? example "Bước 3. Thay lời khen bằng cơ chế"
    > We present FreshCache, a caching policy that predicts how soon each result will change and expires it just before then.

    Không còn *novel, simple, effective*. Người đọc tự thấy ý tưởng đơn giản. Dùng [mẫu 5](mau-cau.md#5-gioi-thieu-ong-gop).

??? example "Bước 4. Cho con số một cái mốc"
    > On three query logs, FreshCache cuts stale answers by 40% at the same hit rate as a fixed schedule.

    Có phạm vi, có mức, có mốc so sánh, và chặn luôn câu hỏi "có phải trả giá bằng hit rate không?".

??? example "Bước 5. Nói vì sao, rồi kết"
    > Most of the gain comes from a few entries: the 5% that change fastest cause over half of all stale answers. Freshness is a property of each result, and caches should treat it that way.

    Dấu hai chấm nối kết luận với bằng chứng. Câu cuối là bài học dùng được cả khi quên tên FreshCache.

??? success "Bản cuối"
    > Search engines cache results to answer faster. But results change at very different rates, and most caches expire them all on one fixed schedule. We present FreshCache, a caching policy that predicts how soon each result will change and expires it just before then. On three query logs, FreshCache cuts stale answers by 40% at the same hit rate as a fixed schedule. Most of the gain comes from a few entries: the 5% that change fastest cause over half of all stale answers. Freshness is a property of each result, and caches should treat it that way.

    Bản nháp 84 từ, bản cuối 98 từ. Dài hơn một chút, nhưng bản cuối nói được: vấn đề nào, ý tưởng gì, hơn bao nhiêu, vì sao, và rút ra điều gì.

## Bài 7. Abstract của bạn

Chọn một [mạch kể](mau-cau.md#sau-mach-ke), viết 6 câu, rồi tự chấm. Mỗi mục một điểm.

- [ ] Hai câu đầu không dùng được cho đề tài khác
- [ ] Khoảng trống nói rõ *cái gì* lệch với *cái gì*
- [ ] Ý chính nằm gọn trong một câu có một động từ mạnh
- [ ] Có ít nhất một con số kèm mốc so sánh
- [ ] Có một câu trả lời *vì sao*
- [ ] Câu cuối không phải là tóm tắt
- [ ] Mỗi câu bắt đầu từ thứ đã biết
- [ ] Không có tính từ khen nào thiếu bằng chứng

Từ 6 điểm trở lên thì đưa cho người khác đọc. Dưới 6 thì làm lại từ bước 1 của bài 6.
