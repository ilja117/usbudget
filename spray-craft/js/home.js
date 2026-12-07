// калькулятор втрат від колій
const fmt = n => Math.round(n).toLocaleString('uk-UA').replace(/,/g, ' ');
const area = document.getElementById('area'), crops = document.querySelectorAll('.crops button');
let crop = crops[0];
function calc(){
  const ha = +area.value, loss = +crop.dataset.loss;
  document.getElementById('area-out').textContent = fmt(ha) + ' га';
  document.getElementById('r-money').textContent = fmt(ha * loss) + ' грн';
  document.getElementById('r-info').textContent = crop.dataset.info + ' ≈ ' + fmt(loss) + ' грн/га';
  document.getElementById('r-water').innerHTML = fmt(ha * 6 / 1000) + ' м³ <span style="font-size:.5em;color:#a9b6a4">замість ' + fmt(ha * 150 / 1000) + ' м³</span>';
}
crops.forEach(b => b.addEventListener('click', () => {
  crops.forEach(x => x.setAttribute('aria-pressed', 'false'));
  b.setAttribute('aria-pressed', 'true'); crop = b; calc();
}));
area.addEventListener('input', calc); calc();
