(() => {
  function connect(figureId, draw) {
    const figure = document.getElementById(figureId);
    const input = figure.querySelector('input');
    const output = figure.querySelector('output');
    function update() {
      output.value = draw(Number(input.value));
    }
    input.addEventListener('input', update);
    update();
    figure.querySelector('.diagram-control').hidden = false;
  }

  function setPath(id, path) {
    document.getElementById(id).setAttribute('d', path);
  }

  function fixed(value) {
    return (Math.abs(value) < 0.005 ? 0 : value).toFixed(2);
  }

  connect('fig-map', second => {
    const firstResult = 2 - second;
    const secondResult = -1 + 2 * second;
    setPath('map-source', `M135 92l24 ${-24 * second}`);
    setPath('map-result', `M135 92l${24 * firstResult} ${-24 * secondResult}`);
    return `v = (1, ${second})　Bv = (${firstResult}, ${secondResult})`;
  });

  connect('fig-projection', degrees => {
    const radians = degrees * Math.PI / 180;
    const component = 2 * Math.cos(radians);
    const x = 156 + 40 * component;
    const y = 113 - 80 * Math.sin(radians);
    setPath('project-vector', `M156 113L${x} ${y}`);
    setPath('project-drop', `M${x} ${y}V113`);
    setPath('project-shadow', `M156 113H${x}`);
    return `角度 ${degrees}°　符号付きの成分 ${fixed(component)}`;
  });

  connect('fig-phase', degrees => {
    const radians = degrees * Math.PI / 180;
    const real = Math.cos(radians);
    const imaginary = Math.sin(radians);
    const x = 150 + 55 * real;
    const y = 83 - 55 * imaginary;
    setPath('phase-radius', `M150 83L${x} ${y}`);
    setPath('phase-ahead', `M150 83L${150 - 55 * imaginary} ${83 - 55 * real}`);
    setPath('phase-drop', `M${x} ${y}V83`);
    document.getElementById('phase-real').setAttribute('cx', x);
    return `位相 ${degrees}°　実部 ${fixed(real)}　虚部 ${fixed(imaginary)}　先行する振動の実部 ${fixed(-imaginary)}`;
  });
})();
