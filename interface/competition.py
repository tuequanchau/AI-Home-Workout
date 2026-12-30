from __future__ import annotations


def get_competition_html() -> str:
    return r"""<!DOCTYPE html><html lang="vi" class="dark h-full"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thi đấu | Smurf Fitness</title><script src="https://cdn.tailwindcss.com?plugins=forms"></script>
<style>body{font-family:Inter,system-ui,sans-serif;background:#07080b;color:#f4f4f5}.glass{background:rgba(24,25,31,.88);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(16px)}select{color-scheme:dark}.match-feed{width:min(100%,calc(80vh * 4 / 3));aspect-ratio:4/3;margin-inline:auto}</style>
</head><body class="min-h-full">
<header class="border-b border-white/10 px-5 py-3 flex items-center justify-between"><a href="/" class="font-extrabold tracking-wide">SMURF FITNESS</a><a href="/" class="text-sm text-zinc-400 hover:text-white">Trang chủ</a></header>
<main class="max-w-[1600px] mx-auto px-3 md:px-6 py-3 md:py-4">
<section id="match-view" class="glass rounded-3xl p-2 md:p-4 shadow-2xl">
<div class="grid grid-cols-1 md:grid-cols-[minmax(100px,.4fr)_minmax(0,3.2fr)_minmax(100px,.4fr)] items-stretch gap-2 md:gap-3">
<div class="rounded-2xl border border-cyan-400/30 bg-cyan-400/[.07] p-2 md:p-1.5 flex flex-col items-center justify-center text-center"><p class="text-xs md:text-sm text-cyan-300 font-bold">PLAYER 1</p><p id="score-1" class="text-3xl md:text-4xl font-black mt-1">0</p><p class="text-[10px] text-zinc-400">rep</p></div>
<div class="match-feed relative max-h-[80vh] min-h-[320px] bg-black rounded-2xl overflow-hidden">
<img id="competition-feed" src="/api/video_feed" alt="Hình ảnh camera thi đấu" class="absolute inset-0 w-full h-full object-contain">
<div id="cam-message" class="absolute inset-0 flex items-center justify-center text-center p-6 bg-black/65 text-zinc-200">Đang kết nối camera…</div>
</div>
<div class="rounded-2xl border border-lime-400/30 bg-lime-400/[.07] p-2 md:p-1.5 flex flex-col items-center justify-center text-center"><p class="text-xs md:text-sm text-lime-300 font-bold">PLAYER 2</p><p id="score-2" class="text-3xl md:text-4xl font-black mt-1">0</p><p class="text-[10px] text-zinc-400">rep</p></div>
</div>
<div class="flex flex-col sm:flex-row items-center justify-between gap-3 mt-3 px-1">
<label class="flex items-center gap-3 text-sm text-zinc-300">Động tác
<select id="exercise-select" class="rounded-xl bg-zinc-900 border-white/15 px-3 py-2"><option value="squat">Squat</option><option value="jumping_jack">Jumping Jack</option><option value="high_knees">High Knees</option><option value="push_up">Push up</option><option value="stand_side_leg_raises">Stand Side Leg Raises</option><option value="single_leg_romanian_deadlift">Single-Leg Romanian Deadlift</option><option value="skater_squat">Skater Squat</option><option value="leg_raise">Leg raise</option><option value="reverse_lunge">Reverse lunge</option></select></label>
<div id="timer" class="font-mono text-3xl font-black tabular-nums">00:30</div>
<button id="start-button" disabled class="rounded-full bg-lime-400 px-8 py-3 font-bold text-black disabled:opacity-40">Bắt đầu thi đấu</button>
</div>
<p id="status" class="text-center text-xs text-zinc-500 mt-2" aria-live="polite"></p>
</section>
<section id="result-view" class="hidden glass max-w-3xl mx-auto rounded-3xl p-7 md:p-12 text-center shadow-2xl">
<div class="mx-auto mb-5 h-16 w-16 rounded-full border border-lime-400/40 bg-lime-400/10 flex items-center justify-center text-3xl text-lime-300">✓</div>
<p class="text-xs tracking-[.24em] text-lime-300 font-bold">TRẬN ĐẤU ĐÃ KẾT THÚC</p>
<h1 class="text-3xl md:text-4xl font-black mt-3">Kết quả thi đấu</h1>
<p id="result-exercise" class="text-zinc-400 mt-2"></p>
<p id="winner-message" class="text-xl md:text-2xl font-bold mt-5"></p>
<div class="grid grid-cols-2 gap-3 md:gap-5 mt-6">
<div class="rounded-2xl border border-cyan-400/30 bg-cyan-400/[.07] p-5"><p class="text-sm text-cyan-300 font-bold">PLAYER 1</p><p id="result-score-1" class="text-5xl font-black mt-2">0</p><p class="text-xs text-zinc-400 mt-1">rep trong 30 giây</p></div>
<div class="rounded-2xl border border-lime-400/30 bg-lime-400/[.07] p-5"><p class="text-sm text-lime-300 font-bold">PLAYER 2</p><p id="result-score-2" class="text-5xl font-black mt-2">0</p><p class="text-xs text-zinc-400 mt-1">rep trong 30 giây</p></div>
</div>
<div class="flex flex-col sm:flex-row justify-center gap-3 mt-8"><button id="replay-button" class="rounded-full bg-lime-400 px-8 py-3 font-bold text-black">Đấu lại</button><a href="/" class="rounded-full border border-white/15 bg-white/5 px-8 py-3 font-semibold text-white">Về trang chủ</a></div>
</section>
</main>
<script>
(() => {
 const $=id=>document.getElementById(id), button=$('start-button'), message=$('cam-message');
 let running=false, busy=false;
 const showResult=s=>{
   $('match-view').classList.add('hidden');$('result-view').classList.remove('hidden');
   $('result-score-1').textContent=s.players?.[0]??0;$('result-score-2').textContent=s.players?.[1]??0;
   $('result-exercise').textContent=$('exercise-select').selectedOptions[0]?.textContent||'';
   $('winner-message').textContent=s.winner==='draw'?'Hai người chơi hòa nhau!':`Người chơi ${s.winner} chiến thắng!`;
 };
 const start=async()=>{if(busy)return;busy=true;$('result-view').classList.add('hidden');$('match-view').classList.remove('hidden');button.disabled=true;$('status').textContent='Đang chuẩn bị trận đấu…';try{const r=await fetch('/api/competition/start',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({exercise:$('exercise-select').value})});if(!r.ok)throw Error((await r.json()).detail||'Không thể bắt đầu');const s=await r.json();running=s.active;button.textContent='Đang thi đấu';}catch(e){$('status').textContent=e.message;button.disabled=false;}finally{busy=false;}};
 button.addEventListener('click',start);$('replay-button').addEventListener('click',start);
 const poll=async()=>{try{const s=await(await fetch('/api/competition/state',{cache:'no-store'})).json();
   if(s.camera_error){message.textContent='Lỗi camera: '+s.camera_error;message.style.display='flex';button.disabled=true;return}
   if(s.camera==='running'&&s.fps>0){message.style.display='none';if(!running)button.disabled=false;}
   $('score-1').textContent=s.players?.[0]??0;$('score-2').textContent=s.players?.[1]??0;
   if(s.active){running=true;button.disabled=true;button.textContent='Đang thi đấu';$('timer').textContent='00:'+String(s.seconds_left).padStart(2,'0');$('status').textContent='';}
   else if(s.finished){running=false;$('timer').textContent='00:00';showResult(s);}
   else {$('timer').textContent='00:30';}
 }catch(_){}}
 setInterval(poll,200);poll();
})();
</script></body></html>"""
