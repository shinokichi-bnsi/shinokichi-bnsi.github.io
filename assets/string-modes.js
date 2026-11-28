(() => {
  const coefficient = document.getElementById('mode-weight');
  const controls = document.getElementById('mode-control');
  const output = controls.querySelector('output');
  function updateShape() {
    const weight = Number(coefficient.value);
    for (const component of ['second', 'sum']) {
      const points = [];
      for (let i = 0; i <= 80; i++) {
        const position = i / 80;
        const second = weight * Math.sin(2 * Math.PI * position);
        const displacement = component === 'sum' ? Math.sin(Math.PI * position) + second : second;
        const baseline = component === 'sum' ? 247 : 151;
        points.push((34 + 248 * position).toFixed(1) + ',' + (baseline - 22 * displacement).toFixed(2));
      }
      document.getElementById('mode-' + component).setAttribute('d', 'M' + points.join(' L'));
    }
    output.value = coefficient.value;
  }
  coefficient.addEventListener('input', updateShape);
  updateShape();
  controls.hidden = false;
})();
