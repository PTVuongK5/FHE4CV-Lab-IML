# Act 3 - Scene 3: Homomorphic Similarity Search
# Mã số file code đích: scenes/03_demos/scene_03_homomorphic_search.py
# Khung thời gian dự kiến: 02:25:00 -> 02:35:00 (10 phút)

## I. THÔNG TIN METADATA & ĐỒ HỌA CHUẨN
- Hệ màu sử dụng: COLOR_PLAINTEXT (Blue), COLOR_CIPHERTEXT (Red), YELLOW (Toán tử)
- Đối tượng Manim chủ đạo: PlaintextBlock, CiphertextBlock, Text (Toán học)
- Trạng thái Audio: Giọng nói AI TTS - Nhịp điệu: Vừa phải, giải thích rõ các bước tính toán.

## II. KỊCH BẢN CHI TIẾT (STORYBOARD)

### Phân đoạn 3.1: Mã hóa Vector (00:00 - 04:00)
- **Lời thoại AI (Audio Voiceover):**
  "To safely match faces, the feature vector must be encrypted right at the user's device before transmission. We apply Homomorphic Encryption, turning the plaintext vector into a ciphertext block."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Hiển thị `PlaintextBlock` (Feature Vector).
  2. Mũi tên chỉ sang phải, `PlaintextBlock` biến thành `CiphertextBlock` (Encrypted Vector).

### Phân đoạn 3.2: Tính toán trên bản mã (04:00 - 10:00)
- **Lời thoại AI (Audio Voiceover):**
  "Once the server receives this ciphertext, it cannot see the underlying numbers. However, using homomorphic operations, it can still compute the similarity. By performing an Encrypted Dot Product between the query ciphertext and the database ciphertext, it outputs an encrypted similarity score."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Hiện công thức toán học màu vàng: `Encrypted Dot Product: E(A) • E(B)`.
  2. Từ `CiphertextBlock` (Encrypted Vector) trích xuất ra một `CiphertextBlock` mới bên dưới, dán nhãn "Similarity Score".
  3. Nhấn mạnh việc không có bất kỳ phép giải mã nào diễn ra trên Server.

## III. QUẢN LÝ TÀI NGUYÊN BỔ TRỢ (ASSETS MAPPING)
- Audio gốc: `assets/audio/03_demos/act3_scene03_homomorphic_search.mp3`
- Tài liệu tham khảo cấu trúc: Cảnh nối tiếp Scene 2, tập trung vào phép Dot Product.