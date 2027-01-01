#!/usr/bin/env python3
"""
MadFoxLabs Week 2 — The Locked Alien Vault (Planet Zorgon-7)
Checks a 3-part Alien Passport file without storing plaintext secrets.
"""

from __future__ import annotations

import hashlib
import pathlib
import sys

SALT = "madfox-zorgon-v1:"
EXPECTED_ID_HASH = "9fe10315e3bc94d0dad88cb898b3645faea612c6fcfa5be86fda4022c2fa90f7"
EXPECTED_SEAL_HASH = "796aac9b604c6833bddddb235e9d941ea94517700b2d115d3dd39e70303ad073"
EXPECTED_RIDDLE_HASH = "18d84fdce8efbc7dd532efdab597cfbd7880750c5bb1f300a6b4818ddd09d078"

TROPHY_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Alien Vault Unlocked!</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      background: radial-gradient(circle at top, #1f2a48, #0b1020);
      color: #f8fafc;
      font-family: system-ui, -apple-system, sans-serif;
      text-align: center;
      padding: 20px;
    }
    canvas#confetti {
      position: fixed;
      inset: 0;
      pointer-events: none;
    }
    .card {
      position: relative;
      z-index: 2;
      max-width: 560px;
      width: 100%;
      padding: 24px 28px;
      border-radius: 18px;
      background: rgba(15, 23, 42, 0.88);
      border: 3px solid #ff7a2f;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
    }
    h1 { margin: 0 0 6px; color: #4ade80; font-size: 30px; }
    .sub { margin: 0 0 14px; color: #cbd5e1; font-size: 16px; }
    .trophy { font-size: 56px; margin: 4px 0 8px; }
    #arena {
      position: relative;
      width: 100%;
      height: 220px;
      border-radius: 12px;
      background: #0f172a;
      border: 2px dashed #38bdf8;
      overflow: hidden;
      margin-top: 10px;
    }
    #star {
      position: absolute;
      font-size: 34px;
      background: none;
      border: none;
      cursor: pointer;
      transition: transform 0.1s ease;
    }
    #star:hover { transform: scale(1.2); }
    .hud { font-weight: 700; color: #fbbf24; margin-top: 8px; }
  </style>
</head>
<body>
  <canvas id="confetti"></canvas>
  <div class="card">
    <div class="trophy">&#x1F3C6;&#x1F6F8;</div>
    <h1>VAULT UNLOCKED!</h1>
    <p class="sub">Greetings, Certified Alien Diplomat! Your <strong>Skill</strong> cracked the 3-part Zorgon-7 handshake.</p>
    <div class="hud">Bonus Mini-Game &mdash; Catch the Alien Star! Score: <span id="score">0</span></div>
    <div id="arena">
      <button id="star" type="button" aria-label="Catch star">&#x2B50;</button>
    </div>
  </div>

  <script>
    // Confetti!
    const c = document.getElementById("confetti");
    const ctx = c.getContext("2d");
    const colors = ["#ff7a2f", "#4ade80", "#38bdf8", "#facc15", "#f472b6"];
    let pieces = [];
    function resize() { c.width = innerWidth; c.height = innerHeight; }
    addEventListener("resize", resize);
    resize();
    for (let i = 0; i < 120; i++) {
      pieces.push({
        x: Math.random() * c.width,
        y: Math.random() * c.height - c.height,
        w: 6 + Math.random() * 8,
        h: 6 + Math.random() * 8,
        vy: 1.8 + Math.random() * 3.2,
        vx: (Math.random() - 0.5) * 2,
        color: colors[i % colors.length],
        rot: Math.random() * Math.PI * 2
      });
    }
    function tick() {
      ctx.clearRect(0, 0, c.width, c.height);
      for (const p of pieces) {
        p.x += p.vx; p.y += p.vy; p.rot += 0.05;
        if (p.y > c.height + 20) { p.y = -20; p.x = Math.random() * c.width; }
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        ctx.restore();
      }
      requestAnimationFrame(tick);
    }
    tick();

    // Mini-game
    const arena = document.getElementById("arena");
    const star = document.getElementById("star");
    const scoreEl = document.getElementById("score");
    let score = 0;
    function moveStar() {
      const maxX = Math.max(10, arena.clientWidth - 52);
      const maxY = Math.max(10, arena.clientHeight - 52);
      star.style.left = Math.floor(Math.random() * maxX) + "px";
      star.style.top = Math.floor(Math.random() * maxY) + "px";
    }
    star.addEventListener("click", () => {
      score += 1;
      scoreEl.textContent = score;
      moveStar();
    });
    moveStar();
    setInterval(moveStar, 1400);
  </script>
</body>
</html>
"""


def _digest(kind: str, value: str) -> str:
    return hashlib.sha256(f"{SALT}{kind}:{value}".encode("utf-8")).hexdigest()


def parse_passport(text: str) -> tuple[str, str, str]:
    lines = text.replace("\r\n", "\n").splitlines()
    passport_id = ""
    riddle = ""
    seal_lines: list[str] = []
    in_seal = False

    for line in lines:
        if line.startswith("PASSPORT-ID:"):
            in_seal = False
            passport_id = line.split(":", 1)[1].strip()
        elif line.strip() == "SEAL:":
            in_seal = True
            seal_lines = []
        elif line.startswith("RIDDLE:"):
            in_seal = False
            riddle = line.split(":", 1)[1].strip()
        elif in_seal:
            seal_lines.append(line.rstrip())

    while seal_lines and seal_lines[-1] == "":
        seal_lines.pop()

    return passport_id, "\n".join(seal_lines), riddle


def alarm(reasons: list[str]) -> None:
    print("=" * 56)
    print("  *** INTRUDER ALERT! EARTHLING DETECTED! ***")
    print("=" * 56)
    print("  The Zorgon-7 Alien Vault slammed shut!")
    for reason in reasons:
        print(f"  [X] {reason}")
    print("-" * 56)
    print("  Hint: You need the 'alien-diplomat' Skill (Field Manual).")
    print("=" * 56)


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    passport_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here / "alien_passport.txt"

    if not passport_path.exists():
        alarm([f"No passport file found at: {passport_path.name}"])
        return 1

    passport_id, seal_block, riddle = parse_passport(passport_path.read_text(encoding="utf-8"))
    failures: list[str] = []

    if _digest("id", passport_id) != EXPECTED_ID_HASH:
        failures.append("Part 1 FAILED: Invalid Alien Passport ID or checksum.")
    if _digest("seal", seal_block) != EXPECTED_SEAL_HASH:
        failures.append("Part 2 FAILED: Unknown or malformed ASCII Seal.")
    if _digest("riddle", riddle) != EXPECTED_RIDDLE_HASH:
        failures.append("Part 3 FAILED: Wrong Base-MadFox riddle token.")

    if failures:
        alarm(failures)
        return 1

    trophy_path = here / "vault_unlocked.html"
    trophy_path.write_text(TROPHY_HTML, encoding="utf-8")

    print("=" * 56)
    print("  * * *  ALIEN VAULT UNLOCKED! WELCOME, DIPLOMAT!  * * *")
    print("=" * 56)
    print("  [OK] Part 1: Alien Passport ID & checksum verified!")
    print("  [OK] Part 2: Zorgon-7 ASCII Seal verified!")
    print("  [OK] Part 3: Base-MadFox riddle token verified!")
    print("-" * 56)
    print(f"  Prize ready! Open: {trophy_path.name}")
    print("=" * 56)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
