# Act 3 - Scene 5: CryptoFace Architecture
# Mã số file code đích: scenes/03_demos/scene_05_cryptoface_arch.py
# Khung thời gian dự kiến: 02:45:00 -> 02:55:00 (10 phút)

## I. THÔNG TIN METADATA & ĐỒ HỌA CHUẨN
- Hệ màu sử dụng: COLOR_PLAINTEXT (Blue), COLOR_CIPHERTEXT (Red), YELLOW (Mạng CNN)
- Đối tượng Manim chủ đạo: PlaintextBlock, CiphertextBlock, Rectangle (CNN)
- Trạng thái Audio: Giọng nói AI TTS - Nhịp điệu: Chuyên nghiệp, mang tính tổng hợp hệ thống.

## II. KỊCH BẢN CHI TIẾT (STORYBOARD)

### Phân đoạn 5.1: Đưa toàn bộ pipeline vào không gian mã hóa (00:00 - 05:00)
- **Lời thoại AI (Audio Voiceover):**
  "We have seen encrypted matching, but what about the feature extraction itself? CryptoFace takes privacy a step further. It performs the entire recognition pipeline, starting from the raw image, directly in the encrypted space."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Hiện tiêu đề "CryptoFace Architecture".
  2. `PlaintextBlock` (Raw Face) xuất hiện và ngay lập tức đi qua mũi tên "FHE Encrypt" biến thành `CiphertextBlock` (Encrypted Face).

### Phân đoạn 5.2: CNN tương thích FHE (05:00 - 10:00)
- **Lời thoại AI (Audio Voiceover):**
  "The encrypted image is fed into a specialized FHE-Compatible CNN. Despite the mathematical barriers we discussed earlier, this network successfully extracts facial features without ever decrypting the input."
- **Hoạt ảnh Manim (Visual Actions):**
  1. `CiphertextBlock` di chuyển vào một khối chữ nhật lớn màu Vàng (CNN).
  2. Khối CNN xử lý (có thể nhấp nháy hoặc có hiệu ứng sóng chạy qua).
  3. Đầu ra của khối CNN tiếp tục là một `CiphertextBlock` (Features). Mũi tên chỉ ra hiển thị sự liền mạch.

## III. QUẢN LÝ TÀI NGUYÊN BỔ TRỢ (ASSETS MAPPING)
- Audio gốc: `assets/audio/03_demos/act3_scene05_cryptoface.mp3`
- Tài liệu tham khảo cấu trúc: Sơ đồ kiến trúc CryptoFace từ CVPR.