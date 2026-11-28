"""実の位相を選んだ n=0,1 の無次元波動関数と密度を描く。"""
import math
from pathlib import Path


def amplitude(n, u):
    ground = math.pi**(-0.25) * math.exp(-u*u / 2)
    return ground if n == 0 else math.sqrt(2) * u * ground


def label(x, y, text):
    return f'<text x="{x}" y="{y}" font-size="14" fill="#203c4a">{text}</text>'


svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 303">']
for density, baseline, caption in [(False, 99, '波動関数 √ℓ ψ'), (True, 248, '確率密度 ℓ |ψ|²')]:
    svg.append(label(8, baseline - 78, caption + '（無次元）'))
    svg.append(f'<path d="M40 {baseline}h280 M40 {baseline+49}v-110" fill="none" stroke="#647986"/>')
    for tick in ((0, 0.5) if density else (-0.5, 0, 0.5)):
        y = baseline - 75 * tick
        svg.extend([label(5, y+5, tick), f'<path d="M36 {y}h8" stroke="#647986"/>'])
    for n, color, dash in [(0, '#216b83', 'none'), (1, '#a74732', '6 3')]:
        points = []
        for i in range(121):
            u = -3 + i / 20
            value = amplitude(n, u)
            if density:
                value = value**2
            points.append(f'{40+280*i/120:.2f},{baseline-75*value:.2f}')
        svg.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{color}" '
                   f'stroke-width="2" stroke-dasharray="{dash}"/>')
    for x, tick in [(37, '−3'), (176, '0'), (318, '3')]:
        svg.append(label(x, baseline+20, tick))
    svg.append(label(288, baseline+42, 'q/ℓ'))
svg.append('</svg>')
Path(__file__).with_suffix('.svg').write_text('\n'.join(svg) + '\n', encoding='utf-8')
