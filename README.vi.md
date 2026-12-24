# Smurf Fitness – Trợ lý tập luyện tại nhà bằng AI

> 🇬🇧 **English version:** [README.md](README.md)

**Smurf Fitness** là ứng dụng web hỗ trợ tập thể dục tại nhà chỉ với **webcam**. Chương trình sử dụng **OpenCV**, **MediaPipe Pose Landmarker (33 điểm khớp cơ thể)** và **FastAPI** để vẽ khung xương trực tiếp, tự động **đếm số lần tập (rep)** cho **10 bài tập** và đưa ra **phản hồi tư thế bằng tiếng Việt** theo thời gian thực.

> **Thành tích:** Đạt **điểm cao nhất (Top 1)** khối ngành Khoa học Dữ liệu tại **Ngày hội Kỹ thuật ĐH Bách Khoa TP.HCM (HCMUT)**.
>
> **Quyền riêng tư:** Ứng dụng chạy hoàn toàn cục bộ trên máy cá nhân (`localhost`). Hình ảnh webcam được xử lý trực tiếp trên bộ nhớ, **không lưu video và không gửi ra ngoài Internet**.

---

## Tính năng nổi bật

- **Chọn bài tập trực quan:** 10 bài tập kèm sơ đồ nhóm cơ tập trung khi rê chuột và ảnh GIF mô phỏng động tác.
- **Nhận diện khung xương theo thời gian thực:** Hiển thị luồng webcam kèm 33 điểm khớp cơ thể trực tiếp trên web.
- **Đếm rep tự động & sửa lỗi tư thế:** Phân tích góc khớp 2D, độ thẳng thân người và tỷ lệ khoảng cách bằng máy trạng thái (*Finite State Machine*), kèm cảnh báo kịp thời khi động tác chưa chuẩn.
- **Trang tổng kết & theo dõi cá nhân:** Tổng hợp bài tập, số rep/thời gian giữ Plank, công cụ tính chỉ số **BMI** và **điểm danh chuỗi ngày tập** (lưu trong trình duyệt).
- **Kiểm thử tự động:** Gồm **64 unit test (`pytest`)** bao phủ toàn bộ 10 bài tập, tính góc, xử lý landmark, phản hồi, camera và quản lý buổi tập.

---

## Danh sách 10 bài tập hỗ trợ

| # | Bài tập | Mã bài tập |
| :-: | :--- | :--- |
| 1 | Squat | `squat` |
| 2 | Jumping Jack | `jumping_jack` |
| 3 | High Knees | `high_knees` |
| 4 | Push-Up | `push_up` |
| 5 | Plank | `plank` |
| 6 | Standing Side Leg Raises | `standing_side_leg_raises` |
| 7 | Single-Leg Romanian Deadlift | `single_leg_romanian_deadlift` |
| 8 | Skater Squat | `skater_squat` |
| 9 | Leg Raise | `leg_raise` |
| 10 | Reverse Lunge | `reverse_lunge` |

---

## Yêu cầu hệ thống

- Windows 10/11 (hoặc macOS/Linux), **Python 3.10 trở lên** *(đã kiểm thử ổn định trên Python 3.13)*.
- Webcam hoạt động bình thường, không bị ứng dụng khác chiếm quyền (Zoom, Teams, Meet...).
- Trình duyệt Chrome hoặc Edge có kết nối Internet (để tải CSS/font từ CDN).

---

## Cài đặt và chạy

1. **Tải mã nguồn:**
   ```powershell
   git clone https://github.com/tuequanchau/AI-Home-Workout.git
   cd AI-Home-Workout
   ```

2. **Tạo môi trường ảo và cài thư viện** *(chỉ cần làm 1 lần tại thư mục gốc có `requirements.txt`)*:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```
   *(Nếu PowerShell chặn chạy script, chạy `Set-ExecutionPolicy -Scope Process Bypass` rồi kích hoạt lại).*

3. **Chạy ứng dụng** *(luôn chạy từ thư mục gốc)*:
   ```powershell
   python -m uvicorn main:app --port 8000
   ```
   *(Hoặc chạy nhanh bằng `python main.py`. Nếu chỉ muốn xem trước giao diện HTML mà không cần mở camera, chạy: `python -m uvicorn interface.ui_preview:app --port 8001`).*

4. Mở trình duyệt truy cập **http://127.0.0.1:8000**. Nhấn **Ctrl+C** trong PowerShell để dừng server.

---

## Cách sử dụng

**Trang chủ → chọn bài tập → Bắt đầu → Tạm dừng / Tiếp tục → Kết thúc → Trang tổng kết.**

Để AI nhận diện chính xác nhất:
- Đặt camera ngang tầm ngực hoặc hông, cách khoảng **2 mét**, thấy **toàn thân** từ đầu đến chân.
- Chọn nơi đủ ánh sáng, phông nền gọn, mặc trang phục vừa vặn.

---

## Chạy kiểm thử tự động

```powershell
python -m pytest -v
```
Kết quả chuẩn: **`64 passed`** *(không cần webcam khi chạy test)*.

---

## Xử lý lỗi thường gặp

- **`python` không được nhận diện:** Đóng và mở lại PowerShell sau khi cài Python, hoặc dùng `py` thay cho `python`.
- **`No module named 'interface'` / `'camera'`:** Bạn đang đứng sai thư mục. Hãy chạy lệnh tại thư mục gốc (nơi có `main.py` và `requirements.txt`) với `main:app`.
- **Cổng 8000 đang bị chiếm:** Đổi sang `--port 8001` và mở `http://127.0.0.1:8001`.
- **Camera sáng đèn nhưng không có hình:** Kiểm tra `http://127.0.0.1:8000/api/health` để xem `camera_error`, sau đó thử lần lượt đặt biến môi trường `CAMERA_BACKEND=default`, `CAMERA_MJPG=0`, `CAMERA_ID=1`. Kiểm tra Windows: *Settings → Privacy & security → Camera*.
- **Camera không mở được:** Đóng các ứng dụng/tab trình duyệt đang dùng camera.
- **Không đếm rep:** Đứng lùi ra để thấy toàn thân và tăng ánh sáng.

---

## Hạn chế hiện tại & Hướng phát triển

- Hiện chạy cục bộ trên máy cá nhân, mỗi phiên tập hỗ trợ 1 người và 1 camera.
- Độ chính xác góc 2D phụ thuộc góc đặt camera (nhìn ngang hoặc nhìn thẳng tùy bài); có thể nâng cấp sang **tọa độ 3D (world landmarks)** và hiệu chỉnh theo tỷ lệ cơ thể từng người tập.
- Dữ liệu lịch sử buổi tập chưa lưu vào cơ sở dữ liệu dài hạn (mới lưu cục bộ trên trình duyệt).

---

## Nhóm thực hiện

- **Nhóm / Môn học:** *K5DL2 – Nhập môn Kỹ thuật*
- **Ngành / Trường:** Khoa học Dữ liệu – **Trường Đại học Bách Khoa – ĐHQG TP.HCM (HCMUT)**
