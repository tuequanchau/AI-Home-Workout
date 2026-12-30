# Smurf Fitness – Trợ lý tập luyện tại nhà bằng AI

Ứng dụng web giúp bạn tập thể dục tại nhà chỉ với **webcam**. Chương trình nhận diện 33 điểm khớp trên cơ thể (MediaPipe), tự **đếm số lần tập (rep)**, đưa ra **phản hồi tư thế bằng tiếng Việt** theo thời gian thực và tổng kết sau mỗi buổi tập.

> **Lưu ý:** ứng dụng chạy ngay trên máy của bạn (`localhost`) và đọc webcam của chính máy đó. Đây chưa phải website công khai trên Internet. Video không được lưu lại.

## Tính năng

- Chọn bài tập, bấm **Bắt đầu / Tạm dừng / Kết thúc** ngay trên web.
- Xem hình webcam kèm **khung xương** vẽ trực tiếp.
- **Đếm rep tự động** và nhận xét động tác theo từng giai đoạn.
- Trang **tổng kết**: bài tập, số rep, thời gian tập.
- Lưu lịch sử các phiên tập hoàn thành trong trình duyệt và xem từ biểu tượng chuông trên trang chủ.
- Trang **thi đấu 30 giây**: chia camera thành hai nửa, nhận diện và đếm rep riêng cho từng người.
- Trang chủ có hồ sơ cá nhân (BMI) và điểm danh, lưu trong trình duyệt.

## Bài tập hỗ trợ

| Bài tập | Mã |
|---|---|---|
| Squat | `squat` | 
| Jumping Jack | `jumping_jack` | 
| Plank | `plank` | 
| High Knees | `high_knees` | 
| Push up |`push_up`|
|reverse lunge|`reverse_lunge`|
|standing side leg raises|`standing_side_leg_raises`|
|skater squat|`skater_squat`|
|single leg romanian deadlift|`single_leg_romanian_deadlift`|


## Yêu cầu

- Windows (các hướng dẫn bên dưới viết cho PowerShell), Python **3.13 trở lên**.
- Webcam hoạt động, chưa bị ứng dụng khác chiếm (Zoom, Teams, Meet...).
- Trình duyệt Chrome hoặc Edge.
- Kết nối Internet

## Cài đặt và chạy

1. **Tải mã nguồn:** `git clone <địa chỉ kho GitHub>` hoặc bấm **Code → Download ZIP** rồi giải nén.
2. **Mở PowerShell tại thư mục gốc dự án** (thư mục có `requirements.txt`): trong File Explorer, gõ `powershell` vào thanh địa chỉ rồi nhấn Enter.
3. **Tạo môi trường ảo và cài thư viện** (chỉ làm một lần):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   Nếu PowerShell chặn việc chạy script, chạy `Set-ExecutionPolicy -Scope Process Bypass` rồi kích hoạt lại. Nếu `requirements.txt` thiếu thư viện, cài thủ công:
   `python -m pip install fastapi "uvicorn[standard]" opencv-python mediapipe numpy`

4. **Chạy ứng dụng** (luôn chạy từ thư mục gốc):

   ```powershell
   python -m uvicorn interface.main:app --port 8000
   ```

5. Chờ vài giây cho camera khởi động, rồi mở **http://127.0.0.1:8000** bằng Chrome hoặc Edge.
6. Muốn dừng, quay lại cửa sổ PowerShell và nhấn **Ctrl+C**.

## Cách sử dụng

**Trang chủ → chọn bài tập → Bắt đầu → Kết thúc → Trang tổng kết → Về trang chủ.**

Để nhận diện tốt:

- Đặt camera ngang tầm ngực hoặc hông, cách bạn khoảng 2 mét, **thấy toàn thân** từ đầu đến chân.
- Ánh sáng đủ, nền không quá rối, mặc trang phục không quá rộng.

## Chạy kiểm thử

```powershell
python -m pip install pytest
python -m pytest
```

## Xử lý lỗi thường gặp

- **`python` không được nhận diện:** đóng và mở lại PowerShell sau khi cài Python, hoặc thử `py` thay cho `python`.
- **`No module named 'interface'` / `'camera'`:** bạn đang đứng sai thư mục. Hãy chạy lệnh từ thư mục gốc (có `requirements.txt`) và dùng `interface.main:app`.
- **Cổng 8000 đang bị dùng:** thêm `--port 8001` và mở `http://127.0.0.1:8001`.
- **Camera sáng đèn nhưng không có hình:** mở `http://127.0.0.1:8000/api/health` để xem `camera` và `camera_error`. Sau đó thử lần lượt `CAMERA_BACKEND=default`, `CAMERA_MJPG=0`, `CAMERA_ID=1`. Kiểm tra Windows: Settings → Privacy & security → Camera, bật quyền cho ứng dụng desktop.
- **Camera không mở được:** đóng Zoom/Teams/Meet hoặc tab trình duyệt đang dùng camera.
- **Không đếm rep:** đứng lùi ra để thấy toàn thân, tăng ánh sáng. Xem `/api/health`: nếu bài hiện `fallback` kèm `import_errors` nghĩa là code trong `analysis/` đang bị lỗi import.
- **Giao diện thiếu màu sắc, font:** kiểm tra kết nối Internet vì giao diện tải CSS và font từ CDN.
- **Terminal bị spam lỗi, không dừng được:** nhấn `Ctrl+C` hai lần, nếu vẫn không được thì đóng terminal trong VS Code bằng biểu tượng thùng rác.

## Hạn chế hiện tại

- Chỉ chạy trên máy cá nhân, mỗi lần một người tập và một camera.
- Góc camera ảnh hưởng lớn đến độ chính xác, ngưỡng góc cần được hiệu chỉnh thêm với nhiều người tập.
- Plank và High Knees mới dùng bộ đếm tạm.
- Kết quả buổi tập chưa được lưu thành lịch sử dài hạn.

## Nhóm thực hiện

- Tên nhóm / môn học: *K5DL2/ Nhập môn kỹ thuật*
