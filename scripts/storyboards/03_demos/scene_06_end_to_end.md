# Act 3 - Scene 6: End-to-End Face Recognition
# Mã số file code đích: scenes/03_demos/scene_06_end_to_end.py
# Khung thời gian dự kiến: 02:55:00 -> 03:00:00 (5 phút)

## I. THÔNG TIN METADATA & ĐỒ HỌA CHUẨN
- Hệ màu sử dụng: BLUE (Truyền thống), RED (CryptoFace), GREEN (An toàn)
- Đối tượng Manim chủ đạo: VGroup chia 2 cột, Line (Vách ngăn)
- Trạng thái Audio: Giọng nói AI TTS - Nhịp điệu: Nhấn mạnh sự tương phản, mang tính khẳng định.

## II. KỊCH BẢN CHI TIẾT (STORYBOARD)

### Phân đoạn 6.1: So sánh hai hệ thống (00:00 - 05:00)
- **Lời thoại AI (Audio Voiceover):**
  "Let's compare the two paradigms side by side. In traditional systems, data remains in plaintext, vulnerable at multiple stages. In CryptoFace, the data is transformed into ciphertext at the source. Every single step—from image transmission to feature extraction and matching—is protected. Privacy is preserved at all stages, offering a truly end-to-end secure recognition system."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Màn hình chia làm 2 cột bằng một đường thẳng đứng (`Line`). Trái: "Traditional" (Xanh). Phải: "CryptoFace" (Đỏ).
  2. Cột trái hiện luồng chữ: Raw Image -> Raw Features.
  3. Cột phải hiện luồng `CiphertextBlock`: E(Image) -> E(Features).
  4. Hiển thị dòng chữ chốt hạ ở dưới cùng màu Xanh lục (GREEN): "Privacy Preserved at All Stages!". Tô sáng/Indicate toàn bộ cột bên phải.

## III. QUẢN LÝ TÀI NGUYÊN BỔ TRỢ (ASSETS MAPPING)
- Audio gốc: `assets/audio/03_demos/act3_scene06_end_to_end.mp3`
- Tài liệu tham khảo cấu trúc: So sánh Baseline vs CryptoFace.