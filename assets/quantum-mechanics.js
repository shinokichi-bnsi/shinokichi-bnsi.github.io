(() => {
  function enableFigure(id, update) {
    const figure = document.getElementById(id);
    const controls = figure.querySelector('[data-controls]');
    const output = figure.querySelector('output');
    controls.addEventListener('input', event => update(figure, controls, output, event.target));
    update(figure, controls, output);
    controls.hidden = false;
  }

  enableFigure('fig-born', (figure, controls, output) => {
    const horizontal = Number(controls.querySelector('input').value);
    const vertical = 100 - horizontal;
    figure.querySelector('[data-bar="h"]').setAttribute('width', 2.6 * horizontal);
    figure.querySelector('[data-bar="v"]').setAttribute('width', 2.6 * vertical);
    output.value = `|α| = ${Math.sqrt(horizontal / 100).toFixed(3)}、|β| = ${Math.sqrt(vertical / 100).toFixed(3)}。平均 H ${horizontal}回、V ${vertical}回。`;
  });

  enableFigure('fig-phase', (figure, controls, output) => {
    const degrees = Number(controls.querySelector('input').value);
    const angle = degrees * Math.PI / 180;
    const dx = Math.cos(angle);
    const dy = -Math.sin(angle);
    const x = 178 + 70 * dx;
    const y = 101 + 70 * dy;
    const wing = side => `${x - 8 * dx + side * 5 * dy} ${y - 8 * dy - side * 5 * dx}`;
    figure.querySelector('[data-vector]').setAttribute('d',
      `M178 101L${x} ${y}L${wing(1)}M${x} ${y}L${wing(-1)}`);
    const plus = 50 * (1 + dx);
    output.value = `${degrees}°　H 50%、V 50%　／　+ ${plus.toFixed(1)}%、− ${(100 - plus).toFixed(1)}%`;
  });

  enableFigure('fig-area', (figure, controls, output, changed) => {
    const left = controls.querySelector('[name="left"]');
    const right = controls.querySelector('[name="right"]');
    if (left.valueAsNumber > right.valueAsNumber) {
      if (changed === right) left.value = right.value;
      else right.value = left.value;
    }
    const a = left.valueAsNumber;
    const b = right.valueAsNumber;
    const x = q => 45 + 130 * q;
    const point = q => `${x(q)} ${144 - 100 * Math.min(q, 2 - q)}`;
    const peak = a < 1 && b > 1 ? 'L175 44' : '';
    figure.querySelector('[data-area]').setAttribute('d',
      `M${x(a)} 144L${point(a)}${peak}L${point(b)}L${x(b)} 144Z`);
    const cumulative = q => q <= 1 ? q * q / 2 : 1 - (2 - q) ** 2 / 2;
    output.value = `${a.toFixed(2)} ～ ${b.toFixed(2)} m　検出確率 ${(100 * (cumulative(b) - cumulative(a))).toFixed(1)}%`;
  });

  enableFigure('fig-width', (figure, controls, output) => {
    const position = controls.querySelector('input').valueAsNumber;
    const momentum = 1 / (2 * position);
    [position, momentum].forEach((sigma, index) => {
      const points = Array.from({ length: 121 }, (_, i) => {
        const u = -4 + 8 * i / 120;
        const density = Math.exp(-0.5 * (u / sigma) ** 2) / (Math.sqrt(2 * Math.PI) * sigma);
        return `${i ? 'L' : 'M'}${40 + 280 * i / 120} ${120 + 145 * index - 75 * density}`;
      });
      figure.querySelectorAll('[data-gaussian]')[index].setAttribute('d', points.join(' '));
    });
    output.value = `Δq/L = ${position.toFixed(2)}、Δp L/ℏ = ${momentum.toFixed(2)}、積 = 0.50`;
  });

  const levels = document.getElementById('fig-levels');
  const controls = levels.querySelector('[data-controls]');
  const lower = controls.querySelector('[name="lower"]');
  const raise = controls.querySelector('[name="raise"]');
  let level = 0;
  function selectLevel(value) {
    level = value;
    levels.querySelector('[data-level]').setAttribute('transform', `translate(0 ${-28 * level})`);
    levels.querySelector('output').value = `n = ${level}、E/(ℏω) = ${level + 0.5}。` +
      (level === 0 ? '基底状態に a を作用させると零ベクトル。' : '');
    lower.disabled = level === 0;
    raise.disabled = level === 4;
  }
  lower.addEventListener('click', () => selectLevel(level - 1));
  raise.addEventListener('click', () => selectLevel(level + 1));
  controls.hidden = false;
})();
