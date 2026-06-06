# Act 3 - Scene 2: Private Image Matching
# Mã số file code đích: scenes/03_demos/scene_02_private_matching.py
# Khung thời gian dự kiến: 02:15:00 -> 02:25:00 (10 phút)

## I. THÔNG TIN METADATA & ĐỒ HỌA CHUẨN
- Hệ màu sử dụng: COLOR_PLAINTEXT (Blue), COLOR_CIPHERTEXT (Red), YELLOW (Toán tử)
- Đối tượng Manim chủ đạo: PlaintextBlock, CiphertextBlock, ArrowFlow, ClientNode, ServerNode
- Trạng thái Audio: Giọng nói AI TTS - Nhịp điệu: Chuyên môn sâu, giải thích logic luồng dữ liệu.

## II. KỊCH BẢN CHI TIẾT (STORYBOARD)

### Phân đoạn 2.1: Lỗ hổng của Embedding Vector (00:00 - 04:00)
- **Lời thoại AI (Audio Voiceover):**
  "In a standard face matching system, your device uses a CNN to extract a feature vector, which is then sent to the server. However, this vector still retains sensitive biometric traits. If intercepted, it poses a severe privacy risk."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Khởi tạo `ClientNode` (trái) và `ServerNode` (phải).
  2. Tại Client: `PlaintextBlock` (User Face) đi qua một Node "CNN" và xuất ra một dãy số `[0.23, -0.11, 0.87]`.
  3. Vector này di chuyển sang Server. Giữa chừng, một viền `SurroundingRectangle` màu đỏ bọc lấy vector kèm dòng chữ "Biometric Exposure".

### Phân đoạn 2.2: Giải pháp FHE Encrypted Matching (04:00 - 10:00)
- **Lời thoại AI (Audio Voiceover):**
  "FHE solves this by encrypting the feature vector directly on your device. The server receives a ciphertext. It then computes the distance, such as Homomorphic Dot Product, directly on the encrypted data. The result is an encrypted similarity score."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Xóa viền đỏ. Dãy số vector biến đổi (Transform) thành `CiphertextBlock` (Encrypted Vector) thông qua phép mã hóa.
  2. `CiphertextBlock` di chuyển an toàn đến `ServerNode`.
  3. Tại Server, xuất hiện công thức tính toán $E(A) \cdot E(B)$.
  4. Server xuất ra kết quả là một `CiphertextBlock` mới (Similarity Score) và trả ngược về cho Client.

## III. QUẢN LÝ TÀI NGUYÊN BỔ TRỢ (ASSETS MAPPING)
- Audio gốc: `assets/audio/03_demos/act3_scene02_matching.mp3`
- Tài liệu tham khảo cấu trúc: Private Image Matching Architecture từ CVPR Tutorial.