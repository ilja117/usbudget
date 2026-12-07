// Магазин: товари з бази Appwrite (та сама база, що й на старому сайті)
const AW = { endpoint: "https://fra.cloud.appwrite.io/v1", project: "680e20d30008c65bc1d1", db: "680e235f00009982dde6", products: "680e26a100097b97eebd" };
const grid = document.getElementById("products"), filters = document.getElementById("filters"), q = document.getElementById("q");
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const money = SC.money;
let all = [], tag = "";

const CAT_EN = { "Акумулятори": "Batteries", "Пропелери": "Propellers", "Обприскування": "Spraying", "Запчастини": "Spare parts" };
function model(p) { if (p.category) return p.category; const w = String(p.product_name).split(" "); return (w[0] + " " + (w[1] || "")).trim(); }
const nameOf = p => SC.en && p.product_name_en ? p.product_name_en : p.product_name;

function render() {
  const term = q.value.trim().toLowerCase();
  const list = all.filter(p => (!tag || model(p) === tag) &&
    (!term || (nameOf(p) + " " + p.artical).toLowerCase().includes(term)));
  const inCart = new Set(SC.getCart().map(p => p.$id));
  grid.innerHTML = list.length ? list.map(p => `
    <article class="pcard rv">${p.demo ? `<span class="tpl">${SC.t("Тест", "Demo")}</span>` : ""}
      <div class="pimg"><img src="${esc(p.url)}" alt="${esc(p.img_alt || nameOf(p))}" loading="lazy"></div>
      <div class="pbody">
        <span class="sku">${SC.t("Арт.", "SKU")} ${esc(p.artical)}</span>
        <h3>${esc(nameOf(p))}</h3>
        <div class="pfoot"><b>${money(p.price)}</b>
          <button class="add${inCart.has(p.$id) ? " in" : ""}" data-id="${esc(p.$id)}" aria-label="${SC.t("Додати в кошик", "Add to cart")}">${inCart.has(p.$id) ? SC.t("У кошику", "In cart") : SC.t("Купити", "Buy")}</button></div>
      </div>
    </article>`).join("") : `<p class="muted">${SC.t("За вашим запитом нічого не знайдено.", "Nothing matches your search.")}</p>`;
  SC.reveal(grid);
}

grid.addEventListener("click", e => {
  const b = e.target.closest(".add"); if (!b) return;
  const p = all.find(x => x.$id === b.dataset.id); const cart = SC.getCart();
  const ex = cart.find(x => x.$id === p.$id);
  if (ex) ex.product_count_to_buy = (ex.product_count_to_buy || 1) + 1;
  else cart.push({ $id: p.$id, product_name: nameOf(p), artical: p.artical, price: p.price, url: p.url, product_count_to_buy: 1 });
  SC.setCart(cart); b.classList.add("in"); b.textContent = SC.t("У кошику", "In cart"); SC.toast(SC.t("Додано до кошика", "Added to cart"));
});
filters.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  filters.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", x === b)); tag = b.dataset.f; render();
});
q.addEventListener("input", render);

function start(products, demo) {
  all = products;
  document.getElementById("demo-note").hidden = !demo;
  [...new Set(all.map(model).filter(t => !t.includes(",")))].forEach(t => {
    const b = document.createElement("button"); b.textContent = SC.en && CAT_EN[t] ? CAT_EN[t] : t; b.dataset.f = t; b.setAttribute("aria-pressed", "false"); filters.append(b);
  });
  render();
}

(async () => {
  if (new URLSearchParams(location.search).has("demo")) return start(window.DEMO_PRODUCTS, true);
  try {
    const client = new Appwrite.Client().setEndpoint(AW.endpoint).setProject(AW.project);
    const res = await new Appwrite.Databases(client).listDocuments(AW.db, AW.products, [Appwrite.Query.limit(100)]);
    if (!res.documents || !res.documents.length) throw new Error("empty catalog");
    start(res.documents, false);
  } catch (err) {
    console.warn("Каталог недоступний, показуємо тестові товари:", err);
    start(window.DEMO_PRODUCTS, true);
  }
})();
