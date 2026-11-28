const phaseSlider = document.getElementById('phase');
const marker = document.getElementById('dot');
const phaseOutput = document.getElementById('phaseout');
const graphX = phase => 45 + 565 * phase;
const graphY = phase => 100 - 70 * Math.cos(2 * Math.PI * phase);

const points = Array.from({ length: 101 }, (_, index) => {
  const phase = index / 100;
  return (index === 0 ? 'M' : 'L') + graphX(phase) + ' ' + graphY(phase);
});
document.getElementById('wave').setAttribute('d', points.join(' '));

function updateMarker() {
  const phase = Number(phaseSlider.value) / 100;
  const angle = 2 * Math.PI * phase;
  marker.setAttribute('cx', graphX(phase));
  marker.setAttribute('cy', graphY(phase));
  phaseOutput.textContent = '周期の ' + phaseSlider.value + '%：変位 / 振幅 = '
    + Math.cos(angle).toFixed(2) + '、速度 / 最大速さ = ' + (-Math.sin(angle)).toFixed(2);
}

phaseSlider.addEventListener('input', updateMarker);
updateMarker();
