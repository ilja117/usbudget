// ===== Spray Craft — спільний скрипт для всіх сторінок =====
// Куди надсилати заявки й замовлення (POST JSON). Вкажіть свій серверний endpoint.
// НЕ кладіть токени Telegram-ботів у браузерний код: їх видно всім.
window.SC = { FORM_ENDPOINT: "", EMAIL: "spraycraft6@gmail.com" };
SC.en = document.documentElement.lang === "en";
SC.t = (ua, en) => SC.en ? en : ua;
SC.money = n => SC.en ? "UAH " + Number(n || 0).toLocaleString("en-US") : Number(n || 0).toLocaleString("uk-UA").replace(/,/g, " ") + " грн";

SC.send = async function (subject, data) {
  if (SC.FORM_ENDPOINT) {
    try {
      await fetch(SC.FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ subject, ...data }) });
      return true;
    } catch (e) { console.error(e); }
  }
  const body = Object.entries(data).map(([k, v]) => k + ": " + v).join("\n");
  location.href = "mailto:" + SC.EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  return true;
};

// кошик (сумісний з localStorage "cart" старого сайту)
SC.getCart = () => { try { return JSON.parse(localStorage.getItem("cart")) || []; } catch { return []; } };
SC.setCart = cart => { localStorage.setItem("cart", JSON.stringify(cart)); SC.updateCount(); };
SC.updateCount = () => {
  const n = SC.getCart().reduce((s, p) => s + (p.product_count_to_buy || 1), 0);
  document.querySelectorAll(".cart-count").forEach(el => { el.textContent = n; el.hidden = !n; });
};
SC.updateCount();
SC.toast = msg => {
  let t = document.querySelector(".toast");
  if (!t) { t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); document.body.append(t); }
  t.textContent = msg; t.classList.add("show");
  clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove("show"), 1800);
};

// шапка + мобільне меню
const top_ = document.querySelector(".top");
addEventListener("scroll", () => top_.classList.toggle("scrolled", scrollY > 8), { passive: true });
const burger = document.querySelector(".burger");
burger.addEventListener("click", () => burger.setAttribute("aria-expanded", document.body.classList.toggle("menu-open")));
document.querySelectorAll(".nav a").forEach(a => a.addEventListener("click", () => {
  document.body.classList.remove("menu-open"); burger.setAttribute("aria-expanded", false);
}));

// поява блоків при прокручуванні
SC.reveal = root => {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .12 });
  (root || document).querySelectorAll(".rv:not(.in)").forEach((el, i) => { el.style.transitionDelay = (i % 3) * 70 + "ms"; io.observe(el); });
};
SC.reveal();

// діалоги
document.querySelectorAll("[data-dlg]").forEach(b => b.addEventListener("click", () => document.getElementById(b.dataset.dlg).showModal()));
document.querySelectorAll("dialog").forEach(d => d.addEventListener("click", e => {
  if (e.target === d || e.target.closest(".dlg-close,[data-close]")) d.close();
}));

// вибір послуги перед заявкою
document.querySelectorAll("[data-service]").forEach(a => a.addEventListener("click", () => {
  document.querySelectorAll(".lf [name=service]").forEach(i => i.value = a.dataset.service);
}));

// форми заявки
document.querySelectorAll("form.lf").forEach(f => f.addEventListener("submit", async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(f));
  await SC.send((SC.en ? "[EN] " : "") + "Заявка з сайту" + (d.service ? ": " + d.service : ""), { "Ім’я": d.name, "Телефон": d.phone, "Послуга": d.service || "—", "Сторінка": document.title });
  f.closest(".lead").classList.add("sent");
}));
