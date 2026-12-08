import base64, sys, pathlib

OUT = pathlib.Path(sys.argv[1])
SANS = "Pretendard, 'Apple SD Gothic Neo', 'Noto Sans KR', 'Malgun Gothic', -apple-system, 'Segoe UI', sans-serif"
SERIF = "'Noto Serif', Georgia, 'Times New Roman', serif"

THEMES = {
    "light": dict(bg="#ffffff", card="#f5f5f7", line="#e7e7ea", ink="#111113", soft="#5e5e66",
                  faint="#8b8b94", blue="#1f57ea", bluetint="#e9effd", red="#e5484d", redtint="#fdecec",
                  paper="#ffffff", bar="#e7e7ea", mark="aponos-wordmark-ink.png"),
    "dark": dict(bg="#0d1117", card="#16181d", line="#2a2d34", ink="#f5f5f7", soft="#a1a1aa",
                 faint="#71717a", blue="#5b8cff", bluetint="#1a2647", red="#ff6369", redtint="#3a1d20",
                 paper="#0f1115", bar="#2a2d34", mark="aponos-wordmark-white.png"),
}


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')


def text(x, y, s, size, fill, weight=400, family=SANS, anchor="start", italic=False, ls=0, extra=""):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}"{st} {extra}>{s}</text>')


def hero(t):
    w, h = 1200, 460
    png = base64.b64encode((OUT / t["mark"]).read_bytes()).decode()
    mw = 560; mh = round(mw * 262 / 1976)
    b = [f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="28" fill="{t["card"]}" stroke="{t["line"]}"/>']
    # fine dot grid, fading in from the right
    b.append(f'<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse">'
             f'<circle cx="2" cy="2" r="1.2" fill="{t["line"]}"/></pattern>'
             f'<linearGradient id="f" x1="0" x2="1"><stop offset="0.35" stop-color="#fff" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
             f'<mask id="m"><rect width="{w}" height="{h}" fill="url(#f)"/></mask>'
             f'<clipPath id="c"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="28"/></clipPath></defs>')
    b.append(f'<rect width="{w}" height="{h}" fill="url(#g)" mask="url(#m)" clip-path="url(#c)"/>')
    # top label
    b.append(f'<circle cx="64" cy="70" r="5" fill="{t["blue"]}"/>')
    b.append(text(80, 76, "ἄπονος — 수고롭지 않은", 18, t["soft"], 500))
    b.append(text(w - 64, 76, "aponos.kr", 17, t["faint"], 500, anchor="end"))
    # wordmark
    b.append(f'<image x="64" y="150" width="{mw}" height="{mh}" href="data:image/png;base64,{png}"/>')
    # serif tagline
    b.append(text(64, 300, "Effortless Work", 58, t["ink"], 300, SERIF, italic=True, ls=-0.5))
    # korean line with animated strike over 수고
    b.append(text(w - 64, 330, "ἄπονος", 132, t["line"], 300, SERIF, anchor="end", italic=True))
    b.append(text(66, 360, "일의 수고를 덜어 주는 소프트웨어를 만듭니다.", 26, t["soft"], 500))
    # bottom meta
    b.append(f'<line x1="64" y1="398" x2="{w-64}" y2="398" stroke="{t["line"]}"/>')
    b.append(text(64, 428, "Software company · Seoul, Korea", 17, t["faint"], 500))
    b.append(text(w - 64, 428, "기술로, 모두에게 더 편한 세상을.", 17, t["faint"], 500, anchor="end"))
    return svg(w, h, "".join(b), "APONOS — Effortless Work. 일의 수고를 덜어 주는 소프트웨어를 만듭니다.")


def section_title(b, t, x, y, kicker, title):
    b.append(text(x, y, kicker, 14, t["blue"], 700, ls=1.6))
    b.append(text(x, y + 40, title, 30, t["ink"], 700, ls=-0.6))


def efforts(t):
    w, h = 1200, 410
    b = []
    section_title(b, t, 0, 28, "PROBLEM", "우리가 덜어 내려는 수고")
    cards = [
        ("01", "찾는", ["필요한 문서와 정보가 어디 있는지", "찾느라 쓰는 시간"]),
        ("02", "다시 확인하는", ["무엇이 바뀌었는지, 누가 봤는지", "처음부터 다시 살피는 일"]),
        ("03", "되묻는", ["같은 질문을 주고받고,", "답을 기다리며 멈춰 있는 시간"]),
    ]
    cw, gap, top = 384, 24, 110
    for i, (n, word, lines) in enumerate(cards):
        x = i * (cw + gap)
        b.append(f'<rect x="{x+0.5}" y="{top+0.5}" width="{cw-1}" height="{h-top-1}" rx="20" fill="{t["card"]}" stroke="{t["line"]}"/>')
        b.append(text(x + 32, top + 52, n, 15, t["faint"], 600, ls=1))
        # title: "<word> 수고" with strike on 수고
        b.append(text(x + 32, top + 108, word, 32, t["ink"], 700, ls=-0.8))
        b.append(text(x + 32, top + 152, "수고", 32, t["faint"], 700, ls=-0.8))
        d = 0.5 + i * 0.35
        b.append(f'<line x1="{x+28}" y1="{top+141}" x2="{x+100}" y2="{top+141}" stroke="{t["blue"]}" stroke-width="4" '
                 f'stroke-linecap="round" stroke-dasharray="72" stroke-dashoffset="0">'
                 f'<animate attributeName="stroke-dashoffset" values="72;72;0" keyTimes="0;{d/(d+0.6):.3f};1" '
                 f'dur="{d+0.6:.2f}s" fill="freeze"/></line>')
        for j, ln in enumerate(lines):
            b.append(text(x + 32, top + 214 + j * 28, ln, 18, t["soft"], 400))
    return svg(w, h, "".join(b), "우리가 덜어 내려는 수고: 찾는 수고, 다시 확인하는 수고, 되묻는 수고")


def orgdocs(t):
    w, h = 1200, 560
    b = [f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="28" fill="{t["card"]}" stroke="{t["line"]}"/>']
    # left copy
    b.append(text(56, 76, "PRODUCT", 14, t["blue"], 700, ls=1.6))
    b.append(f'<text x="56" y="136" font-family="{SANS}" font-size="44" fill="{t["ink"]}" letter-spacing="-1">'
             f'<tspan font-weight="800">Org</tspan><tspan font-weight="400">Docs</tspan></text>')
    b.append(text(56, 186, "규정이 바뀌면,", 26, t["ink"], 700, ls=-0.5))
    b.append(text(56, 222, "바뀐 조항만 다시 읽으세요.", 26, t["ink"], 700, ls=-0.5))
    feats = [("관리자", "누가 읽었는지 보고, 안 읽은 사람에게만"),
             ("문서 담당자", "두 판을 비교하고, 바뀐 이유까지 함께"),
             ("팀", "대화에서 정한 것을 결정으로 남기고 일에 연결")]
    for i, (k, v) in enumerate(feats):
        y = 290 + i * 64
        b.append(f'<circle cx="62" cy="{y-6}" r="5" fill="{t["blue"]}"/>')
        b.append(text(80, y, k, 19, t["ink"], 700))
        b.append(text(80, y + 27, v, 18, t["soft"], 400))
    b.append(text(56, 512, "docs.aponos.kr  →", 18, t["blue"], 600))

    # right: document mock
    dx, dy, dw, dh = 600, 48, 552, 464
    b.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="18" fill="{t["paper"]}" stroke="{t["line"]}"/>')
    b.append(text(dx + 32, dy + 46, "취업규칙", 18, t["ink"], 700))
    b.append(text(dx + 118, dy + 46, "v12 → v13", 14, t["faint"], 500))
    b.append(f'<rect x="{dx+dw-128}" y="{dy+26}" width="96" height="28" rx="14" fill="{t["bluetint"]}"/>')
    b.append(text(dx + dw - 80, dy + 45, "바뀐 조항 2", 13, t["blue"], 700, anchor="middle"))
    b.append(f'<line x1="{dx}" y1="{dy+74}" x2="{dx+dw}" y2="{dy+74}" stroke="{t["line"]}"/>')

    def bars(y, widths):
        for k, bw in enumerate(widths):
            b.append(f'<rect x="{dx+32}" y="{y+k*20}" width="{bw}" height="8" rx="4" fill="{t["bar"]}"/>')

    b.append(text(dx + 32, dy + 112, "제3조  근무시간", 15, t["faint"], 600))
    bars(dy + 126, [420, 360])
    # changed clause
    cy = dy + 186
    b.append(f'<rect x="{dx+20}" y="{cy-8}" width="{dw-40}" height="132" rx="12" fill="{t["bluetint"]}" opacity="0.55"/>')
    b.append(f'<rect x="{dx+20}" y="{cy-8}" width="4" height="132" rx="2" fill="{t["blue"]}"/>')
    b.append(text(dx + 40, cy + 18, "제4조  연차휴가", 15, t["ink"], 700))
    b.append(text(dx + dw - 40, cy + 18, "바뀜", 13, t["blue"], 700, anchor="end"))
    b.append(f'<rect x="{dx+40}" y="{cy+38}" width="{dw-80}" height="30" rx="6" fill="{t["redtint"]}"/>')
    b.append(text(dx + 54, cy + 58, "−  입사 1년 후부터 연차를 쓸 수 있다.", 15, t["red"], 500,
                  extra='text-decoration="line-through"'))
    b.append(f'<rect x="{dx+40}" y="{cy+76}" width="{dw-80}" height="30" rx="6" fill="{t["paper"]}" opacity="0.9"/>')
    b.append(text(dx + 54, cy + 96, "+  입사 첫 달부터 매달 하루씩 쓸 수 있다.", 15, t["blue"], 600))
    b.append(text(dx + 32, cy + 160, "제5조  휴게", 15, t["faint"], 600))
    bars(cy + 174, [380])
    # receipts footer
    fy = dy + dh - 56
    b.append(f'<line x1="{dx}" y1="{fy-16}" x2="{dx+dw}" y2="{fy-16}" stroke="{t["line"]}"/>')
    b.append(text(dx + 32, fy + 14, "7명 중 4명 확인", 14, t["soft"], 600))
    bx, bw = dx + 170, dw - 202
    b.append(f'<rect x="{bx}" y="{fy+4}" width="{bw}" height="10" rx="5" fill="{t["bar"]}"/>')
    b.append(f'<rect x="{bx}" y="{fy+4}" width="{round(bw*4/7)}" height="10" rx="5" fill="{t["blue"]}">'
             f'<animate attributeName="width" values="0;0;{round(bw*4/7)}" keyTimes="0;0.35;1" dur="1.7s" fill="freeze"/></rect>')
    return svg(w, h, "".join(b), "OrgDocs — 규정이 바뀌면, 바뀐 조항만 다시 읽으세요.")


def principles(t):
    w, h = 1200, 300
    b = []
    section_title(b, t, 0, 28, "PRINCIPLES", "이렇게 일합니다")
    items = [("01", "Easy from Day One", "배우지 않아도 쓸 수 있게"),
             ("02", "Only What Matters", "필요한 만큼만"),
             ("03", "Worthy of Trust", "믿고 맡길 수 있게")]
    cw, gap, top = 384, 24, 110
    for i, (n, en, ko) in enumerate(items):
        x = i * (cw + gap)
        b.append(f'<line x1="{x}" y1="{top}" x2="{x+cw}" y2="{top}" stroke="{t["ink"]}" stroke-width="2"/>')
        b.append(text(x, top + 40, n, 15, t["blue"], 700, ls=1))
        b.append(text(x, top + 96, en, 30, t["ink"], 300, SERIF, italic=True, ls=-0.3))
        b.append(text(x, top + 140, ko, 19, t["soft"], 600))
    return svg(w, h, "".join(b), "원칙: 배우지 않아도 쓸 수 있게, 필요한 만큼만, 믿고 맡길 수 있게")


for name, fn in [("hero", hero), ("efforts", efforts), ("orgdocs", orgdocs), ("principles", principles)]:
    for th, t in THEMES.items():
        (OUT / f"{name}-{th}.svg").write_text(fn(t), encoding="utf-8")
print("ok")
