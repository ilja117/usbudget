// калькулятор втрат від колій
const EN = document.documentElement.lang === 'en';
const fmt = n => EN ? Math.round(n).toLocaleString('en-US') : Math.round(n).toLocaleString('uk-UA').replace(/,/g, ' ');
const uah = n => EN ? 'UAH ' + fmt(n) : fmt(n) + ' грн';
const area = document.getElementById('area'), crops = document.querySelectorAll('.crops button');
let crop = crops[0];
function calc(){
  const ha = +area.value, loss = +crop.dataset.loss;
  document.getElementById('area-out').textContent = fmt(ha) + ' ' + (EN ? 'ha' : 'га');
  document.getElementById('r-money').textContent = uah(ha * loss);
  document.getElementById('r-info').textContent = crop.dataset.info + ' ≈ ' + uah(loss) + (EN ? '/ha' : '/га');
  document.getElementById('r-water').innerHTML = fmt(ha * 6 / 1000) + ' м³ <span style="font-size:.5em;color:#a9b6a4">' + (EN ? 'instead of ' : 'замість ') + fmt(ha * 150 / 1000) + ' м³</span>';
}
crops.forEach(b => b.addEventListener('click', () => {
  crops.forEach(x => x.setAttribute('aria-pressed', 'false'));
  b.setAttribute('aria-pressed', 'true'); crop = b; calc();
}));
area.addEventListener('input', calc); calc();
