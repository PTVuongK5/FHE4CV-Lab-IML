# Act 3 - Scene 1: The Privacy Dilemma in Computer Vision
# Mã số file code đích: scenes/03_demos/scene_01_intro.py
# Khung thời gian dự kiến: 02:10:00 -> 02:15:00 (5 phút)

## I. THÔNG TIN METADATA & ĐỒ HỌA CHUẨN
- Hệ màu sử dụng: COLOR_PLAINTEXT (Blue), RED_C (Cảnh báo), GRAY (Nền)
- Đối tượng Manim chủ đạo: SVGMobject (Icons), Text, Arrow
- Trạng thái Audio: Giọng nói AI TTS - Nhịp điệu: Đặt vấn đề, mang tính kể chuyện và cảnh báo.

## II. KỊCH BẢN CHI TIẾT (STORYBOARD)

### Phân đoạn 1.1: Sự bùng nổ của Computer Vision (00:00 - 02:30)
- **Lời thoại AI (Audio Voiceover):**
  "Welcome to the final act. We have seen the mathematical foundation of FHE and its integration into Convolutional Networks. Now, let's look at the real world. Modern computer vision systems process enormous amounts of highly sensitive personal data every day, from healthcare to biometric authentication."
- **Hoạt ảnh Manim (Visual Actions):**
  1. Hiển thị dòng chữ tiêu đề "Real-world Computer Vision".
  2. Lần lượt xuất hiện các icon đại diện: Bệnh viện (Healthcare), Ngân hàng (Finance), Camera an ninh (Surveillance).
  3. Dưới mỗi icon, dùng `PlaintextBlock` để hiện các dạng dữ liệu tương ứng: Ảnh X-quang, Vân tay, Khuôn mặt.

### Phân đoạn 1.2: Rào cản Quyền riêng tư (02:30 - 05:00)
- **Lời thoại AI (Audio Voiceover):**
  "Traditional AI systems expose this raw data during processing. Once your biometric data is leaked, it cannot be reset like a password. The ultimate question is: Can a cloud server verify your identity while being completely blind to your face?"
- **Hoạt ảnh Manim (Visual Actions):**
  1. Màn hình tối lại. Xuất hiện icon Hacker màu đỏ và các luồng dữ liệu bị đứt gãy.
  2. Các `PlaintextBlock` nhấp nháy viền đỏ cảnh báo ("Privacy Leakage").
  3. Xóa toàn bộ màn hình, hiển thị câu hỏi trọng tâm ở giữa: "Can AI see encrypted data?" với hiệu ứng Typewriter.

## III. QUẢN LÝ TÀI NGUYÊN BỔ TRỢ (ASSETS MAPPING)
- Audio gốc: `assets/audio/03_demos/act3_scene01_intro.mp3`
- Tài liệu tham khảo cấu trúc: Tutorial CVPR 2025 - Phần Motivation.