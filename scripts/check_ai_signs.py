#!/usr/bin/env python3
"""Quét nhanh các cụm từ sáo quen thuộc của văn AI trong văn bản tiếng Việt.

Cách dùng:
    python3 scripts/check_ai_signs.py bai-viet.txt
    python3 scripts/check_ai_signs.py bai-viet.md --strict

Mã thoát: 0 = không thấy dấu hiệu (hoặc có nhưng không dùng --strict),
1 = có dấu hiệu và dùng --strict, 2 = lỗi đọc file / sai tham số.

Giới hạn: script chỉ bắt cụm từ cố định. Bài không dính cụm nào vẫn có
thể nghe cứng; một cụm dùng đúng chỗ thì không sao. Luôn đọc lại bằng mắt.
"""

import argparse
import re
import sys
import unicodedata

# Cụm từ sáo thường gặp. So khớp không phân biệt hoa thường.
PHRASES = [
    "đóng vai trò then chốt",
    "là minh chứng cho",
    "đánh dấu bước ngoặt",
    "để lại dấu ấn sâu sắc",
    "mở ra kỷ nguyên mới",
    "nâng tầm trải nghiệm",
    "nâng tầm chất lượng",
    "khẳng định vị thế",
    "khai thác sức mạnh",
    "tận dụng sức mạnh",
    "giải pháp toàn diện",
    "bức tranh toàn cảnh",
    "khám phá thế giới",
    "đắm chìm",
    "đa dạng và phong phú",
    "trong thời đại",
    "phát triển như vũ bão",
    "góp phần thúc đẩy",
    "qua đó nhấn mạnh",
    "các chuyên gia cho rằng",
    "nhiều người nhận định",
    "hy vọng bài viết hữu ích",
    "hành trình chuyển đổi",
]

# Mẫu có cấu trúc, dùng biểu thức chính quy.
PATTERNS = [
    (re.compile(r"không chỉ\b.{0,80}?\bmà còn\b", re.IGNORECASE | re.DOTALL),
     "không chỉ... mà còn... (kiểm tra xem có phải câu đệm không)"),
    (re.compile(r"—"),
     "dấu gạch dài — (dùng nhiều sẽ lộ mùi AI, cân nhắc dấu phẩy/chấm)"),
]


def normalize(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def scan(text: str):
    """Trả về danh sách (số dòng, cụm tìm thấy)."""
    findings = []
    lines = text.splitlines()
    lowered = [normalize(line).lower() for line in lines]
    for phrase in PHRASES:
        needle = normalize(phrase).lower()
        for idx, line in enumerate(lowered, start=1):
            if needle in line:
                findings.append((idx, phrase))
    # Mẫu "không chỉ... mà còn" có thể vắt qua hai dòng: quét toàn văn.
    full = normalize(text)
    for pattern, label in PATTERNS:
        for match in pattern.finditer(full):
            line_no = full.count("\n", 0, match.start()) + 1
            findings.append((line_no, label))
    findings.sort()
    return findings


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Quét cụm từ sáo kiểu văn AI trong file tiếng Việt.")
    parser.add_argument("file", help="Đường dẫn file .txt hoặc .md cần kiểm tra")
    parser.add_argument("--strict", action="store_true",
                        help="Thoát với mã 1 nếu tìm thấy dấu hiệu (dùng cho CI)")
    args = parser.parse_args(argv)

    try:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        print(f"Không đọc được file: {exc}", file=sys.stderr)
        return 2

    findings = scan(text)
    if not findings:
        print(f"{args.file}: không thấy cụm sáo quen thuộc. "
              "Vẫn nên đọc lại bằng mắt trước khi đăng.")
        return 0

    print(f"{args.file}: thấy {len(findings)} dấu hiệu đáng xem lại:")
    for line_no, phrase in findings:
        print(f"  dòng {line_no}: {phrase}")
    print("Lưu ý: đây là gợi ý rà soát, không phải kết luận bài do AI viết.")
    return 1 if args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
