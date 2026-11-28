"""二重スリットの模式分布から一電子ずつスクリーン上の点を描く。"""
import math
from pathlib import Path
from random import Random

random = Random(43)
points = []
while len(points) < 630:
    x = random.uniform(-1, 1)
    density = math.exp(-2 * x**2) * math.cos(1.5 * math.pi * x)**2
    if random.random() < density:
        points.append((178 + 166 * x, 33 * random.random()))

svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 153">']
for top, count in [(30, 12), (95, 630)]:
    svg.append(f'<text x="12" y="{top-7}" font-size="14">{count} 個の検出点</text>')
    svg.append(f'<rect x="12" y="{top}" width="332" height="37" fill="#eaf1f4"/>')
    for x, y in points[:count]:
        svg.append(f'<circle cx="{x:.1f}" cy="{top+2+y:.1f}" r="1.1" fill="#216b83"/>')
svg.append('<text x="65" y="151" font-size="14">スクリーン上の横位置 →（模式図）</text></svg>')
Path(__file__).with_suffix('.svg').write_text('\n'.join(svg) + '\n', encoding='utf-8')
