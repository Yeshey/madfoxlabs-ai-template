#!/usr/bin/env python3
"""
MadFoxLabs Week 2 — The Locked Alien Vault (Planet Zorgon-7)
Checks a 3-part Alien Passport file without storing plaintext secrets,
and updates vault_status.json so vault.html animates live in the browser!
"""

from __future__ import annotations

import datetime
import hashlib
import json
import pathlib
import sys

SALT = "madfox-zorgon-v1:"
EXPECTED_ID_HASH = "9fe10315e3bc94d0dad88cb898b3645faea612c6fcfa5be86fda4022c2fa90f7"
EXPECTED_SEAL_HASH = "796aac9b604c6833bddddb235e9d941ea94517700b2d115d3dd39e70303ad073"
EXPECTED_RIDDLE_HASH = "18d84fdce8efbc7dd532efdab597cfbd7880750c5bb1f300a6b4818ddd09d078"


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


def write_status(here: pathlib.Path, state: str, message: str, checks: dict[str, bool | None]) -> None:
    status_path = here / "vault_status.json"
    attempts = 0
    if status_path.exists():
        try:
            old = json.loads(status_path.read_text(encoding="utf-8"))
            attempts = int(old.get("attempts", 0))
        except Exception:
            attempts = 0
    payload = {
        "state": state,
        "attempts": attempts + 1,
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "message": message,
        "checks": checks,
    }
    status_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def alarm(reasons: list[str]) -> None:
    print("=" * 56)
    print("  *** INTRUDER ALERT! EARTHLING DETECTED! ***")
    print("=" * 56)
    print("  The Zorgon-7 Alien Vault slammed shut!")
    for reason in reasons:
        print(f"  [X] {reason}")
    print("-" * 56)
    print("  Hint: Each lock needs its own Skill inside .agents/skills/<skill-name>/SKILL.md")
    print("  Check vault.html in your browser to see the alarm!")
    print("=" * 56)


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    passport_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here / "alien_passport.txt"

    if not passport_path.exists():
        checks = {"id": False, "seal": False, "riddle": False}
        write_status(here, "alarm", "No Alien Passport found! INTRUDER ALERT! EARTHLING DETECTED!", checks)
        alarm([f"No passport file found at: {passport_path.name}"])
        return 1

    passport_id, seal_block, riddle = parse_passport(passport_path.read_text(encoding="utf-8"))
    id_ok = _digest("id", passport_id) == EXPECTED_ID_HASH
    seal_ok = _digest("seal", seal_block) == EXPECTED_SEAL_HASH
    riddle_ok = _digest("riddle", riddle) == EXPECTED_RIDDLE_HASH
    checks = {"id": id_ok, "seal": seal_ok, "riddle": riddle_ok}

    failures: list[str] = []
    if not id_ok:
        failures.append("Part 1 FAILED: Invalid Alien Passport ID or checksum.")
    if not seal_ok:
        failures.append("Part 2 FAILED: Unknown or malformed ASCII Seal.")
    if not riddle_ok:
        failures.append("Part 3 FAILED: Wrong Base-MadFox riddle token.")

    if failures:
        write_status(
            here,
            "alarm",
            f"INTRUDER ALERT! EARTHLING DETECTED! ({len(failures)}/3 locks failed)",
            checks,
        )
        alarm(failures)
        return 1

    write_status(
        here,
        "unlocked",
        "All 3 Zorgon-7 locks verified! Welcome, Certified Alien Diplomat!",
        checks,
    )
    print("=" * 56)
    print("  * * *  ALIEN VAULT UNLOCKED! WELCOME, DIPLOMAT!  * * *")
    print("=" * 56)
    print("  [OK] Part 1: Alien Passport ID & checksum verified!")
    print("  [OK] Part 2: Zorgon-7 ASCII Seal verified!")
    print("  [OK] Part 3: Base-MadFox riddle token verified!")
    print("-" * 56)
    print("  Watch vault.html in your browser for the confetti prize!")
    print("=" * 56)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
