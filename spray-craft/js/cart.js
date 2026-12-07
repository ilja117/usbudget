// Кошик і оформлення замовлення
// Ключ API Нової пошти для підказок міст і відділень (необов'язково).
// Без ключа поля «Місто» і «Відділення» працюють як звичайні текстові.
const NP_API_KEY = "";

const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const money = SC.money;
const list = document.getElementById("cart-list"), empty = document.getElementById("cart-empty"), form = document.getElementById("order");

function render() {
  const cart = SC.getCart();
  empty.hidden = cart.length > 0; form.hidden = !cart.length;
  document.getElementById("clear").hidden = !cart.length;
  list.innerHTML = cart.map((p, i) => `
    <div class="ci">
      <img src="${esc(p.url)}" alt="">
      <div class="ci-info"><b>${esc(p.product_name)}</b><span>${SC.t("Арт.", "SKU")} ${esc(p.artical)} · ${money(p.price)}</span></div>
      <div class="qty" aria-label="${SC.t("Кількість", "Quantity")}"><button data-i="${i}" data-d="-1" aria-label="${SC.t("Менше", "Less")}">−</button><span>${p.product_count_to_buy || 1}</span><button data-i="${i}" data-d="1" aria-label="${SC.t("Більше", "More")}">+</button></div>
      <b class="ci-sum">${money(p.price * (p.product_count_to_buy || 1))}</b>
      <button class="ci-x" data-x="${i}" aria-label="${SC.t("Видалити", "Remove")}">×</button>
    </div>`).join("");
  document.getElementById("total").textContent = money(cart.reduce((s, p) => s + p.price * (p.product_count_to_buy || 1), 0));
}
list.addEventListener("click", e => {
  const cart = SC.getCart(), b = e.target.closest("button"); if (!b) return;
  if (b.dataset.x) cart.splice(+b.dataset.x, 1);
  else { const p = cart[+b.dataset.i]; p.product_count_to_buy = Math.max(1, (p.product_count_to_buy || 1) + +b.dataset.d); }
  SC.setCart(cart); render();
});
document.getElementById("clear").addEventListener("click", () => { SC.setCart([]); render(); });

// підказки Нової пошти
async function np(calledMethod, methodProperties) {
  const r = await fetch("https://api.novaposhta.ua/v2.0/json/", { method: "POST", body: JSON.stringify({ apiKey: NP_API_KEY, modelName: "AddressGeneral", calledMethod, methodProperties }) });
  return (await r.json()).data;
}
if (NP_API_KEY) {
  let cities = [], t;
  const city = document.getElementById("city"), branch = document.getElementById("branch");
  city.addEventListener("input", () => {
    clearTimeout(t); t = setTimeout(async () => {
      if (city.value.length < 2) return;
      cities = (await np("searchSettlements", { CityName: city.value, Limit: "20", Page: "1" }))[0]?.Addresses || [];
      document.getElementById("city-list").innerHTML = cities.map(c => `<option value="${esc(c.Present)}">`).join("");
    }, 300);
  });
  city.addEventListener("change", async () => {
    const c = cities.find(x => x.Present === city.value); if (!c) return;
    const ws = await np("getWarehouses", { CityRef: c.DeliveryCity, Page: "1", Limit: "500", Language: SC.en ? "EN" : "UA" });
    document.getElementById("branch-list").innerHTML = ws.map(w => `<option value="${esc(w.Description)}">`).join("");
    branch.focus();
  });
}

form.addEventListener("submit", async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(form)), cart = SC.getCart();
  const items = cart.map(p => `${p.product_name} (арт. ${p.artical}) × ${p.product_count_to_buy || 1} = ${p.price * (p.product_count_to_buy || 1)} грн`).join("\n");
  await SC.send((SC.en ? "[EN] " : "") + "Замовлення з магазину", {
    "ПІБ": d.name, "Телефон": d.phone, "Email": d.email || "—", "Місто": d.city, "Відділення": d.branch,
    "Оплата": d.payment, "Коментар": d.comment || "—", "Товари": "\n" + items, "Разом": document.getElementById("total").textContent
  });
  SC.setCart([]); form.hidden = true; list.innerHTML = ""; document.querySelector(".cart-head").hidden = true;
  document.getElementById("order-ok").hidden = false;
});
render();
