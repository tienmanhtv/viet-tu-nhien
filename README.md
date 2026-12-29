# Viết tiếng Việt tự nhiên — skill cho AI agent

Skill này giúp AI viết và sửa văn bản tiếng Việt nghe như người thật viết: vào thẳng chuyện, chi tiết cụ thể, bỏ câu sáo rỗng kiểu "đóng vai trò then chốt", "nâng tầm trải nghiệm", "không chỉ... mà còn..." dùng làm câu đệm.

Phù hợp cho người viết blog, bán hàng online, làm video, viết tin tức, hoặc bất kỳ ai dùng AI hỗ trợ viết mà thấy bài ra nghe cứng và "có mùi máy".

## Skill giúp gì

- Viết mới bài blog, quảng cáo, bài bán hàng, mô tả video, kịch bản, email, bài đăng mạng xã hội bằng giọng hợp người đọc.
- Sửa lại đoạn văn sáo, vòng vo thành câu ngắn gọn, cụ thể, giữ nguyên ý và số liệu gốc.
- Rà soát bản thảo trước khi đăng bằng checklist và script quét cụm từ sáo.
- Giữ nguyên tắc không bịa số liệu, giá, đánh giá hay nguồn tin. Thiếu nguồn thì bỏ ý, không viết cho đủ số.

## Khi nào dùng

Dùng khi bạn sắp nhờ AI viết hoặc sửa một đoạn tiếng Việt và muốn kết quả đọc tự nhiên. Chỉ cần nói rõ người đọc là ai và viết để làm gì, ví dụ:

> Viết bài giới thiệu quán cà phê cho khách trẻ, giọng gần gũi, viết tự nhiên như người thật.

> Sửa đoạn quảng cáo này cho bớt mùi AI, giữ nguyên giá và thông tin sản phẩm.

Không nên dùng để che giấu nội dung AI ở nơi bắt buộc khai báo, viết tin giả hay quảng cáo lừa đảo. Skill này làm cho bài dễ đọc và đáng tin hơn, không giúp đánh lừa người đọc.

## Cách cài và dùng

### Với Muse / AI agent hỗ trợ skill

1. Tải thư mục này về máy (nút **Code → Download ZIP** trên GitHub, hoặc `git clone`).
2. Đặt thư mục `viet-tu-nhien` vào thư mục skill của agent bạn đang dùng, sao cho agent đọc được file `SKILL.md` bên trong.
3. Khi viết bài, nhắc agent dùng skill, ví dụ: "Dùng skill viet-tu-nhien viết bài này".

Tên thư mục skill cụ thể tùy từng agent. Nếu agent của bạn chưa hỗ trợ skill, dùng cách dưới đây.

### Với bất kỳ AI chat nào (không cần cài)

Mở file [SKILL.md](SKILL.md), sao chép toàn bộ nội dung, dán vào đầu cuộc trò chuyện kèm yêu cầu của bạn, ví dụ:

> Đây là hướng dẫn viết tôi muốn bạn tuân theo: [dán nội dung SKILL.md]. Giờ viết giúp tôi bài giới thiệu sản phẩm sau đây...

Cách này dùng được với hầu hết AI chat hiện nay.

### Script kiểm tra nhanh (tùy chọn)

Repo kèm script Python quét các cụm từ sáo quen thuộc trong một file văn bản:

```bash
python3 scripts/check_ai_signs.py bai-viet.txt
```

Script in ra từng cụm đáng ngờ kèm số dòng, và tổng số dấu hiệu tìm thấy. Cần Python 3, không cần cài thêm thư viện. Script chỉ bắt cụm từ cố định nên không thay được việc đọc lại bằng mắt: bài không dính cụm nào vẫn có thể nghe cứng, và một cụm sáo dùng đúng chỗ thì không sao.

## Ví dụ trước — sau

**Trước (nghe như máy viết):**

> Trong thời đại công nghệ phát triển như vũ bão ngày nay, việc tận dụng sức mạnh của trí tuệ nhân tạo không chỉ giúp nâng tầm trải nghiệm làm việc mà còn đóng vai trò then chốt trong hành trình chuyển đổi số của doanh nghiệp.

**Sau (người thật viết):**

> Nhiều văn phòng nhỏ đang dùng AI để soạn email, tóm tắt cuộc họp và trả lời khách hàng. Việc nào lặp lại hằng ngày thì giao cho AI trước, nhân viên dành thời gian cho việc cần suy nghĩ.

Thêm ví dụ đầy đủ theo thể loại trong thư mục [examples/](examples/):

- [Bài blog](examples/01-bai-blog.md)
- [Quảng cáo / bài bán hàng](examples/02-quang-cao-ban-hang.md)
- [Mô tả video](examples/03-mo-ta-video.md)

## Kiểm tra trước khi đăng

Dùng [CHECKLIST.md](CHECKLIST.md) để rà nhanh: mở bài có vào thẳng chuyện không, có câu thổi phồng nào không, số liệu có nguồn không, đọc lên có giống người thật nói không.

## Giới hạn trung thực

- Skill cải thiện văn phong, không kiểm chứng sự thật thay bạn. Số liệu, giá cả, tin tức vẫn phải lấy từ nguồn thật.
- Không hứa "qua mặt" công cụ phát hiện AI. Bài viết tự nhiên và đáng tin mới là mục tiêu.
- Văn bản pháp lý, học thuật, hành chính có chuẩn riêng; đừng áp giọng blog vào đó.
- Ví dụ trong repo dùng tình huống minh họa, không phải số liệu hay đánh giá thật về sản phẩm, doanh nghiệp nào.

## Giấy phép

MIT — xem file [LICENSE](LICENSE). Bạn được dùng, sửa và chia sẻ lại, kể cả cho mục đích thương mại, miễn giữ thông báo bản quyền.
