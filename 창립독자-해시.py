#!/usr/bin/env python3
"""창립 독자 해시 체인 장부 도구.

각 기록의 해시 = SHA-256("번호|닉네임|플랫폼|날짜|소개자|이전해시") (제네시스 제외)
중간 기록을 바꾸면 그 기록과 이후 모든 기록의 해시가 깨져 위조가 드러난다.

사용법:
  python3 창립독자-해시.py init                  # 제네시스 블록 3개(한국/일본/영어권) 생성·기록
  python3 창립독자-해시.py add 한국 닉네임 플랫폼 2026-12-23 [소개자닉네임]   # 소개자 없으면 준니파파 아래
  python3 창립독자-해시.py add 일본 닉네임 카쿠요무 2026-12-23
  python3 창립독자-해시.py add 영어 닉네임 로열로드 2026-12-23
  python3 창립독자-해시.py verify                # 전체 체인 검증
  python3 창립독자-해시.py latest [한국|일본|영어]  # 최신 해시 앞 8자리 (작가의 말 공개용)

장부 파일: 같은 폴더의 창립독자-장부.md
표준 라이브러리만 사용한다.
"""

import hashlib
import re
import sys
from pathlib import Path

LEDGER = Path(__file__).with_name("창립독자-장부.md")
TITLE = "내 소설을 읽은 초지능이 신이 되라고 했다"
START_DATE = "2026-12-20"
ZERO_HASH = "0" * 64

# 섹션 이름 -> (장부 제목 줄 접두사, 제네시스 닉네임 칸)
SECTIONS = {
    "한국": "## 한국",
    "일본": "## 일본",
    "영어": "## 영어권",
}


def record_hash(number: int, nickname: str, platform: str, date: str, prev_hash: str, introducer: str = "") -> str:
    canonical = f"{number}|{nickname}|{platform}|{date}|{prev_hash}" if number == 0 else f"{number}|{nickname}|{platform}|{date}|{introducer}|{prev_hash}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def genesis_hash(section: str) -> str:
    # 제네시스 블록: 0번, 닉네임 칸에 소설 제목+언어권, 플랫폼 칸에 GENESIS, 날짜는 연재 시작일
    return record_hash(0, f"{TITLE} ({section})", "GENESIS", START_DATE, ZERO_HASH)


def split_sections(text: str):
    """장부 텍스트를 (머리말, {섹션: 본문}) 로 나눈다. 섹션 순서는 파일 순서 유지."""
    parts = re.split(r"(?m)^(## .+)$", text)
    head = parts[0]
    sections = {}
    order = []
    for i in range(1, len(parts), 2):
        heading = parts[i].strip()
        body = parts[i + 1] if i + 1 < len(parts) else ""
        for name, prefix in SECTIONS.items():
            if heading.startswith(prefix):
                sections[name] = (heading, body)
                order.append(name)
    return head, sections, order


def parse_rows(body: str):
    """표 행을 dict 목록으로 파싱한다. 열: 번호|닉네임|플랫폼|날짜|해시|비고"""
    rows = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5 or not cells[0].isdigit():
            continue
        rows.append(
            {
                "number": int(cells[0]),
                "nickname": cells[1],
                "platform": cells[2],
                "date": cells[3],
                "hash": cells[4],
                "note": cells[5] if len(cells) > 5 else "",
            }
        )
    return rows


def render_section(heading: str, rows) -> str:
    lines = [
        heading,
        "",
        "| 번호 | 닉네임 | 플랫폼 | 날짜 | 해시 (SHA-256) | 비고 |",
        "|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['number']} | {r['nickname']} | {r['platform']} | {r['date']} | {r['hash']} | {r['note']} |"
        )
    lines.append("")
    return "\n".join(lines)


def load():
    text = LEDGER.read_text(encoding="utf-8")
    head, sections, order = split_sections(text)
    data = {}
    for name in order:
        heading, body = sections[name]
        data[name] = {"heading": heading, "rows": parse_rows(body)}
    return head, data, order


def save(head, data, order):
    out = [head.rstrip(), ""]
    for name in order:
        out.append(render_section(data[name]["heading"], data[name]["rows"]))
    LEDGER.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def genesis_row(section: str):
    return {
        "number": 0,
        "nickname": f"{TITLE} ({section})",
        "platform": "GENESIS",
        "date": START_DATE,
        "hash": genesis_hash(section),
        "note": "제네시스 블록",
    }


def cmd_init():
    head, data, order = load()
    for name in order:
        if not data[name]["rows"]:
            data[name]["rows"] = [genesis_row(name)]
            print(f"{name} 제네시스 해시: {genesis_hash(name)}")
        else:
            print(f"{name}: 이미 기록 {len(data[name]['rows'])}건, 건너뜀")
    save(head, data, order)


def cmd_add(section: str, nickname: str, platform: str, date: str, introducer: str = "준니파파"):
    if section not in SECTIONS:
        sys.exit(f"섹션은 한국/일본/영어 중 하나여야 합니다: {section}")
    if "|" in nickname or "|" in platform:
        sys.exit("닉네임·플랫폼에 | 문자는 쓸 수 없습니다.")
    head, data, order = load()
    rows = data[section]["rows"]
    if not rows:
        rows.append(genesis_row(section))
    if any(r["nickname"] == nickname for r in rows[1:]):
        sys.exit(f"이미 기록된 닉네임입니다: {nickname}")
    prev = rows[-1]
    number = prev["number"] + 1
    h = record_hash(number, nickname, platform, date, prev["hash"], introducer)
    rows.append(
        {"number": number, "nickname": nickname, "platform": platform,
         "date": date, "hash": h, "note": f"소개:{introducer}"}
    )
    save(head, data, order)
    print(f"{section} 창립 독자 {number}번 {nickname} 기록 완료")
    print(f"해시: {h}")
    print(f"작가의 말 공개용 앞 8자리: {h[:8]}")


def cmd_verify():
    _, data, order = load()
    ok = True
    for name in order:
        rows = data[name]["rows"]
        prev_hash = ZERO_HASH
        for idx, r in enumerate(rows):
            intro = r["note"][3:] if r["note"].startswith("소개:") else ""
            expected = record_hash(r["number"], r["nickname"], r["platform"], r["date"], prev_hash, intro)
            if r["number"] != idx:
                print(f"[{name}] 번호 불일치: {idx}번째 행 번호가 {r['number']}")
                ok = False
            if expected != r["hash"]:
                print(f"[{name}] {r['number']}번 해시 불일치 — 기록이 바뀌었거나 위조됐습니다.")
                print(f"  장부: {r['hash']}")
                print(f"  계산: {expected}")
                ok = False
            prev_hash = r["hash"]
        print(f"[{name}] 기록 {len(rows)}건, 최신 해시 {rows[-1]['hash'][:8] if rows else '-'}")
    print("검증 통과: 체인 무결" if ok else "검증 실패: 위 항목 확인 필요")
    sys.exit(0 if ok else 1)


def cmd_latest(section: str = "한국"):
    _, data, _ = load()
    rows = data[section]["rows"]
    if not rows:
        sys.exit(f"{section} 체인에 기록이 없습니다. init 먼저 실행하세요.")
    print(rows[-1]["hash"][:8])


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    cmd = args[0]
    if cmd == "init":
        cmd_init()
    elif cmd == "add" and len(args) in (5, 6):
        cmd_add(*args[1:])
    elif cmd == "verify":
        cmd_verify()
    elif cmd == "latest":
        cmd_latest(args[1] if len(args) > 1 else "한국")
    else:
        print(__doc__)
        sys.exit(1)
