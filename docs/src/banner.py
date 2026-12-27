# Writes docs/images/banner-light.svg and banner-dark.svg (1280x320). With --social, writes social-preview.svg
# instead (the picture behind docs/images/social-preview.png; render it to 1280x640 PNG).
# Run: python3 docs/src/banner.py [output directory] [--social]
import os, sys
args = [a for a in sys.argv[1:] if a != '--social']
OUT = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images')
SOCIAL = '--social' in sys.argv
T = {
 'light': dict(bg1='#ffffff', bg2='#eef3fb', dot='#0d1117', dota='0.07', panel='#ffffff', stroke='#c3ccd6', track='#e1e6ec',
               title='#1f2328', sub='#31363d', small='#59636e', name='#1f2328', dim='#59636e', on='#1a7f37', knob='#ffffff'),
 'dark':  dict(bg1='#0d1117', bg2='#161b22', dot='#ffffff', dota='0.06', panel='#161b22', stroke='#30363d', track='#30363d',
               title='#e6edf3', sub='#c9d1d9', small='#8b949e', name='#e6edf3', dim='#8b949e', on='#3fb950', knob='#ffffff'),
}
# the four tools the variable brings back
TOOLS = ['TaskCreate', 'TaskUpdate', 'TaskGet', 'TaskList']
def panel(c, px, py, pw, ph, f):
    """The variable with its switch on, and the four tools it brings back. f scales offsets and font sizes."""
    hy = py + 46 * f
    out = f'''
  <text x="{px+28*f:.0f}" y="{hy+6*f:.0f}" class="mono" font-size="{17*f:.0f}" fill="{c['name']}">CLAUDE_CODE_ENABLE_TODO_TOOLS<tspan fill="{c['on']}" font-weight="700">=1</tspan></text>
  <rect x="{px+pw-28*f-46*f:.0f}" y="{hy-13*f:.0f}" width="{46*f:.0f}" height="{26*f:.0f}" rx="{13*f:.0f}" fill="{c['on']}"/>
  <circle cx="{px+pw-28*f-13*f:.0f}" cy="{hy:.0f}" r="{10*f:.0f}" fill="{c['knob']}"/>
  <line x1="{px+28*f:.0f}" y1="{py+82*f:.0f}" x2="{px+pw-28*f:.0f}" y2="{py+82*f:.0f}" stroke="{c['track']}" stroke-width="2"/>'''
    colx = [px + 28 * f, px + pw / 2 + 4 * f]
    for i, name in enumerate(TOOLS):
        x, y = colx[i % 2], py + (120 + 52 * (i // 2)) * f
        out += f'''
  <circle cx="{x+8*f:.0f}" cy="{y:.0f}" r="{6*f:.0f}" fill="{c['on']}"/>
  <text x="{x+28*f:.0f}" y="{y+7*f:.0f}" class="mono" font-size="{20*f:.0f}" fill="{c['name']}">{name}</text>'''
    return out
def svg(theme, social):
    c = T[theme]
    w, h = (1280, 640) if social else (1280, 320)
    r = 0 if social else 24
    head = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="enable-todo-tools: switches Claude Code's todo tools on for the models that have them left out">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
    <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{c['dot']}" opacity="{c['dota']}"/></pattern>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'''
    title = lambda: f'enable<tspan fill="{c["on"]}">-</tspan>todo<tspan fill="{c["on"]}">-</tspan>tools'
    if social:
        px, py, pw, ph = 190, 56, 900, 244
        body = f'''
  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18" fill="{c['panel']}" stroke="{c['stroke']}" stroke-width="2"/>{panel(c, px, py, pw, ph, 1.15)}
  <text x="640" y="418" text-anchor="middle" class="mono" font-size="84" font-weight="700" fill="{c['title']}" letter-spacing="-2">{title()}</text>
  <text x="640" y="484" text-anchor="middle" class="sans" font-size="36" fill="{c['sub']}">Switches the todo tools on</text>
  <text x="640" y="536" text-anchor="middle" class="sans" font-size="26" fill="{c['small']}">for the models that have them left out · sets one variable at session start</text>'''
    else:
        px, py, pw, ph = 48, 44, 560, 232
        body = f'''
  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="{c['panel']}" stroke="{c['stroke']}" stroke-width="2"/>{panel(c, px, py, pw, ph, 1.0)}
  <text x="656" y="160" class="mono" font-size="56" font-weight="700" fill="{c['title']}" letter-spacing="-2">{title()}</text>
  <text x="660" y="204" class="sans" font-size="26" fill="{c['sub']}">Switches the todo tools on</text>
  <text x="660" y="240" class="sans" font-size="19" fill="{c['small']}">for the models that have them left out</text>'''
    return head + body + '\n</svg>\n'
if SOCIAL:
    open(os.path.join(OUT, 'social-preview.svg'), 'w', encoding='utf-8').write(svg('dark', True))
else:
    for th in T:
        open(os.path.join(OUT, f'banner-{th}.svg'), 'w', encoding='utf-8').write(svg(th, False))
