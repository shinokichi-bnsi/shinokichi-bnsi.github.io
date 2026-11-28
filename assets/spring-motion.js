const phaseSlider = document.getElementById('phase');
const marker = document.getElementById('dot');
const phaseOutput = document.getElementById('phaseout');
const graphX = phase => 45 + 565 * phase;
const graphY = phase => 100 - 70 * Math.cos(2 * Math.PI * phase);

function updateMarker() {
  const phase = Number(phaseSlider.value) / 100;
  const angle = 2 * Math.PI * phase;
  marker.setAttribute('cx', graphX(phase));
  marker.setAttribute('cy', graphY(phase));
  // Round before formatting so zero crossings display 0.00 rather than -0.00.
  const displacement = Math.round(100 * Math.cos(angle)) / 100;
  const velocity = Math.round(-100 * Math.sin(angle)) / 100;
  phaseOutput.textContent = '周期の ' + phaseSlider.value + '%：変位 / 振幅 = '
    + displacement.toFixed(2) + '、速度 / 最大速さ = ' + velocity.toFixed(2);
}

phaseSlider.disabled = false;
phaseSlider.addEventListener('input', updateMarker);
updateMarker();
