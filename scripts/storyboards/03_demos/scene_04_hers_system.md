# Act 3 - Scene 4: HERS and Parallel Search
# Mã số file code đích: scenes/03_demos/scene_04_hers_system.py
# Khung thời gian dự kiến: 02:35:00 -> 02:45:00 (10 phút)

## I. THÔNG TIN METADATA & ĐỒ HỌA CHUẨN
- Hệ màu sử dụng: COLOR_CIPHERTEXT (Red), GREEN (Hiệu ứng tìm kiếm)
- Đối tượng Manim chủ đạo: CiphertextBlock, VGroup (cho Database), ArrowFlow (nhiều mũi tên)
- Trạng thái Audio: Giọng nói AI TTS - Nhịp điệu: Nhanh, nhấn mạnh vào từ "Parallel" và "SIMD".

## II. KỊCH BẢN CHI TIẾT (STORYBOARD)

### Phân đoạn 4.1: Khởi tạo HERS Database (00:00 - 05:00)
- **Lời thoại AI (Audio Voiceover):**
  "Applying Homomorphic Encryption to a large database introduces a massive computational overhead if we search linearly. Enter HERS: Homomorphically Encrypted Representation Search. In this system, the entire database is already encrypted."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Hiển thị tiêu đề "HERS System".
  2. Đưa vào màn hình một truy vấn đã mã hóa: `CiphertextBlock` (Encrypted Query).
  3. Khởi tạo một `VGroup` gồm nhiều `CiphertextBlock` xếp chồng lên nhau đại diện cho Server Database.

### Phân đoạn 4.2: Tối ưu hóa bằng Parallel Search (05:00 - 10:00)
- **Lời thoại AI (Audio Voiceover):**
  "Instead of comparing the query to each entry one by one, HERS leverages the SIMD capabilities of the CKKS scheme. It performs a parallel representation search, evaluating the encrypted query against all database entries simultaneously. This turns a slow linear search into a highly efficient operation."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Hiệu ứng `ArrowFlow` xuất phát từ Encrypted Query, tỏa ra nhiều nhánh bắn thẳng vào toàn bộ các Block trong Database CÙNG MỘT LÚC.
  2. Dòng chữ "Parallel Search (SIMD)" sáng lên màu Vàng.
  3. Toàn bộ các block trong Database nhấp nháy viền Xanh lục (GREEN) chứng tỏ phép toán đang được thực thi đồng thời.
  4. Hiện một bảng so sánh nhỏ: Linear Search (Thanh tiến trình chạy chậm) vs HERS (Thanh tiến trình chạy ngay lập tức).

## III. QUẢN LÝ TÀI NGUYÊN BỔ TRỢ (ASSETS MAPPING)
- Audio gốc: `assets/audio/03_demos/act3_scene04_hers.mp3`
- Tài liệu tham khảo cấu trúc: HERS (Homomorphically Encrypted Representation Search) Paper.