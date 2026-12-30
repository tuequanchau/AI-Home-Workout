"""Điểm vào của web Smurf Fitness.

Chạy (từ thư mục gốc dự án, nơi có main.py):
    python -m uvicorn main:app --reload      # reload có thể làm webcam mở lại; nếu lỗi dùng lệnh dưới
    python main.py                           # không reload, ổn định hơn khi dùng webcam

Mở: http://127.0.0.1:8000        Kiểm tra nhanh: http://127.0.0.1:8000/api/health
Đổi camera: đặt biến môi trường CAMERA_ID=1 trước khi chạy.
"""
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from core.workout_manager import EXERCISES, WorkoutManager
from interface.home import get_home_html
from interface.summary import get_summary_html
from interface.workout import get_workout_html
from interface.competition import get_competition_html

BASE_DIR = Path(__file__).resolve().parent
# Các trang gọi /static/Squats.gif, /static/muscle-squat.png... nên trỏ /static vào thư mục chứa ảnh
STATIC_DIR = BASE_DIR / "interface" / "static"

manager = WorkoutManager()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    manager.warmup()          # nạp OpenCV + MediaPipe + model ở luồng nền, server vẫn lên ngay
    yield
    manager.shutdown()          # nhả webcam khi tắt server


app = FastAPI(title="Smurf Fitness", description="Trợ lý tập luyện AI", lifespan=lifespan)

if STATIC_DIR.is_dir():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# ------------------------------------------------------------------
# JavaScript nối trang /workout với backend. Được chèn vào cuối trang,
# không cần sửa file interface/workout.py.
# ------------------------------------------------------------------
WORKOUT_LIVE_JS = """
<script data-purpose="live-backend">
(() => {
  const exercise = sessionStorage.getItem('smurfExercise') || 'squat';
  const area = document.querySelector('[data-purpose="pose-skeleton-visualization"]');
  const repsEl = document.getElementById('workout-reps');
  const fbEl = document.getElementById('exercise-feedback');
  const fbTitle = document.getElementById('exercise-feedback-title');

  // Thay khung xương mô phỏng bằng video camera thật (có vẽ khung xương)
  if (area) {
    area.style.minHeight = '0';
    area.style.position = 'relative';
    area.innerHTML =
      '<div id="cam-loading" style="position:absolute;inset:0;display:flex;align-items:center;' +
      'justify-content:center;text-align:center;padding:1rem;color:#a1a1aa;font-size:1rem">' +
      'Đang khởi động camera...</div>' +
      '<img id="live-feed" alt="" src="/api/video_feed?t=' + Date.now() +
      '" style="width:100%;height:100%;object-fit:contain;border-radius:1rem">';
  }

  const post = (url, body) => fetch(url, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: body ? JSON.stringify(body) : undefined
  }).then(async (response) => {
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.detail || `Yêu cầu thất bại (${response.status})`);
    return data;
  });

  // Capture phase: chạy trước các handler cũ (handler cũ chuyển trang ngay khi bấm Kết thúc)
  document.addEventListener('click', (e) => {
    const el = e.target.closest('button, a');
    if (!el) return;
    const label = el.getAttribute('aria-label');
    if (el.id === 'start-workout-button') post('/api/session/start', {exercise}).catch((error) => show('Không thể bắt đầu buổi tập', error.message, '#f97316'));
    else if (label === 'Tạm dừng buổi tập') post('/api/session/pause').catch((error) => show('Lỗi điều khiển buổi tập', error.message, '#f97316'));
    else if (label === 'Tiếp tục buổi tập') post('/api/session/resume').catch((error) => show('Lỗi điều khiển buổi tập', error.message, '#f97316'));
    else if (label === 'Kết thúc buổi tập') navigator.sendBeacon('/api/session/stop');
  }, true);

  const show = (title, text, color) => {
    if (fbTitle) { fbTitle.textContent = title; fbTitle.style.color = color || ''; }
    if (fbEl) fbEl.textContent = text;
  };

  const poll = async () => {
    try {
      const response = await fetch('/api/state', {cache: 'no-store'});
      if (!response.ok) throw new Error(`API trạng thái trả về ${response.status}`);
      const s = await response.json();
      const loading = document.getElementById('cam-loading');
      if (loading) {
        if (s.camera_error) loading.textContent = 'Lỗi camera: ' + s.camera_error;
        else if (s.camera === 'running' && s.fps > 0) loading.remove();
      }
      if (s.camera_error) { show('Lỗi camera', s.camera_error); return; }
      if (!s.session_active) return;
      if (repsEl) repsEl.textContent = s.reps;
      if (s.warning) show('Cần cải thiện', s.warning, '#f97316');   // lý do lần tập chưa được tính
      else show(s.valid ? 'Hướng dẫn' : 'Chưa nhận diện được', s.feedback, '');
    } catch (error) { show('Mất kết nối với hệ thống tập luyện', error.message || 'Không tải được trạng thái buổi tập.', '#f97316'); }
  };
  setInterval(poll, 300);
  poll();
})();
</script>
"""


HOME_WARMUP_JS = """
<script data-purpose="camera-warmup">
(() => {
  // Chỉ bắt đầu mở webcam khi người dùng BẤM vào nút chọn bài (không mở khi chỉ trỏ chuột)
  let last = 0;
  const warm = () => {
    const t = Date.now();
    if (t - last < 5000) return;
    last = t;
    fetch('/api/camera/warmup', {method: 'POST', keepalive: true}).catch(() => {});
  };
  document.querySelectorAll('a[href="/workout"]').forEach((a) => {
    a.addEventListener('click', warm, {passive: true});
  });
})();
</script>
"""


def _inject(html: str, snippet: str) -> str:
    return html.replace("</body>", snippet + "</body>", 1) if "</body>" in html else html + snippet


# ============================== Trang web ==============================
@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    manager.reset_competition()
    return HTMLResponse(_inject(get_home_html(), HOME_WARMUP_JS))


@app.get("/workout", response_class=HTMLResponse)
def workout() -> HTMLResponse:
    return HTMLResponse(_inject(get_workout_html(), WORKOUT_LIVE_JS))


@app.get("/competition", response_class=HTMLResponse)
def competition() -> HTMLResponse:
    manager.reset_competition()
    return HTMLResponse(get_competition_html())


@app.get("/summary", response_class=HTMLResponse)
def summary() -> HTMLResponse:
    return HTMLResponse(get_summary_html())


# ================================ API ================================
class StartRequest(BaseModel):
    exercise: str = "squat"


@app.post("/api/competition/start")
def api_competition_start(req: StartRequest):
    try:
        return manager.start_competition(req.exercise)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/competition/state")
def api_competition_state():
    return manager.get_competition_state()


@app.post("/api/competition/stop")
def api_competition_stop():
    return manager.stop_competition()


@app.get("/api/health")
def api_health():
    """Camera đang chạy không, bài nào dùng code của nhóm, bài nào dùng bộ đếm tạm (và lỗi import)."""
    return manager.get_health()


@app.get("/api/exercises")
def api_exercises():
    return EXERCISES


@app.post("/api/camera/warmup")
def api_camera_warmup():
    """Mở camera sớm (trang chủ gọi khi người dùng trỏ vào nút chọn bài). Trả về ngay, không chờ camera."""
    manager.touch()
    manager.ensure_camera()
    return {"camera": manager.get_status()["camera"]}


@app.get("/api/state")
@app.get("/api/status")
def api_state():
    return manager.get_status()


@app.post("/api/session/start")
def api_start(req: StartRequest):
    try:
        return manager.start_session(req.exercise)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/session/pause")
def api_pause():
    return manager.pause_session()


@app.post("/api/session/resume")
def api_resume():
    return manager.resume_session()


@app.post("/api/session/stop")
def api_stop():
    return manager.stop_session() or {}


@app.get("/api/summary")
def api_summary():
    return manager.get_last_summary() or {}


@app.get("/api/video_feed")
def api_video_feed():
    return StreamingResponse(
        manager.mjpeg_stream(),
        media_type="multipart/x-mixed-replace; boundary=frame",
        headers={"Cache-Control": "no-store"},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)
