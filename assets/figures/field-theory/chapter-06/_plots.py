"""Regenerate the two dimensionless plots with Python 3 (no dependencies)."""
from math import sqrt
from pathlib import Path


def plot(name, title, xmax, ymax, xticks, yticks, xlabel, ylabel, curves, marks):
    def position(x, y):
        return 44 + 224*x/xmax, 195 - 145*y/ymax

    def label(x, y, value, anchor="middle"):
        return f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}">{value}</text>'

    items = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 244">',
             f'<title>{title}</title>',
             '<style>svg{background:white;color:#233344}text{font:13px system-ui,sans-serif;fill:currentColor}'
             '@media(prefers-color-scheme:dark){svg{background:#17252c;color:#edf5f7}}</style>',
             '<path d="M44 43V195H276" stroke="currentColor" fill="none"/>',
             label(44, 28, ylabel), label(262, 234, xlabel)]
    for x in xticks:
        px, _ = position(x, 0)
        items.extend([f'<path d="M{px} 195v4" stroke="currentColor"/>', label(px, 217, x)])
    for y in yticks:
        _, py = position(0, y)
        items.extend([f'<path d="M40 {py}h4" stroke="currentColor"/>', label(34, py+4, y, "end")])
    for function, end, dashed in curves:
        points = []
        for i in range(241):
            x = end*i/240
            px, py = position(x, function(x))
            points.append(f"{px:.2f},{py:.2f}")
        pattern = ' stroke-dasharray="5 4"' if dashed else ""
        items.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="currentColor" stroke-width="2"{pattern}/>')
    for x, y, caption, dx, dy in marks:
        px, py = position(x, y)
        items.extend([f'<circle cx="{px}" cy="{py}" r="3" fill="currentColor"/>',
                      label(px+dx, py+dy, caption)])
    items.append('</svg>')
    Path(__file__).with_name(name + '.svg').write_text('\n'.join(items) + '\n')


if __name__ == "__main__":
    plot("lorentz-factor", "系の相対速度と時計の倍率", 1, 5, [0, 0.2, 0.4, 0.6, 0.8, 1], [1, 2, 3, 4, 5],
         "v/c", "γ", [(lambda x: 1/sqrt(1-x*x), sqrt(24/25), False)],
         [(0.6, 1.25, "1.25", -9, -12), (0.8, 5/3, "5/3", -2, -12)])
    plot("energy-momentum", "運動量と全エネルギー", 2, 2.5, [0, 0.5, 1, 1.5, 2], [0, 1, 2],
         "|p|c/ε", "E/ε", [(lambda x: sqrt(1+x*x), 2, False), (lambda x: x, 2, True)],
         [(0, 1, "mc² = ε", 43, -12), (1, 1, "m = 0", 18, 20)])
