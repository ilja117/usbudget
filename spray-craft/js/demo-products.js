// Тестові товари для презентації магазину.
// Показуються, коли база Appwrite недоступна або порожня, а також за адресою catalog.html?demo.
// Назви й ціни — шаблонні: замініть реальними товарами в базі.
(() => {
  const C = { ink: "#16291b", body: "#2b3a2f", grey: "#9aa59a", light: "#e7ebe3", lime: "#99c455", leaf: "#3f6e1c" };
  const shadow = `<ellipse cx="200" cy="330" rx="130" ry="14" fill="#000" opacity=".08"/>`;
  const wrap = inner => "data:image/svg+xml;charset=utf-8," + encodeURIComponent(
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><rect width="400" height="400" fill="#fff"/>${shadow}${inner}</svg>`);

  const IMG = {
    battery: wrap(`<rect x="90" y="110" width="220" height="210" rx="22" fill="${C.body}"/>
      <rect x="90" y="110" width="220" height="44" rx="22" fill="${C.ink}"/><rect x="150" y="80" width="100" height="40" rx="14" fill="none" stroke="${C.ink}" stroke-width="14"/>
      <rect x="112" y="180" width="176" height="10" rx="5" fill="${C.lime}"/>
      ${[0, 1, 2, 3].map(i => `<rect x="${130 + i * 38}" y="270" width="26" height="12" rx="4" fill="${i < 3 ? C.lime : C.grey}"/>`).join("")}
      <text x="200" y="240" text-anchor="middle" font-family="Arial" font-weight="700" font-size="26" fill="#fff">30 Ah</text>`),
    prop: wrap(`<g transform="rotate(-18 200 200)"><path d="M200 196 C150 186 70 186 30 200 C70 214 150 214 200 204z" fill="${C.ink}"/>
      <path d="M200 196 C250 186 330 186 370 200 C330 214 250 214 200 204z" fill="${C.ink}"/>
      <path d="M40 200 C60 196 80 195 100 196" stroke="${C.lime}" stroke-width="5" fill="none"/><path d="M360 200 C340 204 320 205 300 204" stroke="${C.lime}" stroke-width="5" fill="none"/>
      <circle cx="200" cy="200" r="24" fill="${C.body}"/><circle cx="200" cy="200" r="8" fill="${C.grey}"/></g>`),
    nozzle: wrap(`<rect x="170" y="70" width="60" height="110" rx="12" fill="${C.body}"/><rect x="182" y="90" width="36" height="8" rx="4" fill="${C.lime}"/>
      <path d="M150 180 H250 L232 230 H168z" fill="${C.ink}"/><ellipse cx="200" cy="240" rx="110" ry="22" fill="${C.grey}"/><ellipse cx="200" cy="236" rx="110" ry="22" fill="${C.light}" stroke="${C.body}" stroke-width="4"/>
      ${[-80, -40, 0, 40, 80].map(x => `<circle cx="${200 + x}" cy="${290 + Math.abs(x) / 6}" r="5" fill="#7fb2d9"/>`).join("")}`),
    charger: wrap(`<rect x="70" y="140" width="260" height="170" rx="20" fill="${C.body}"/><rect x="70" y="140" width="260" height="36" rx="18" fill="${C.ink}"/>
      <rect x="100" y="200" width="120" height="70" rx="10" fill="${C.ink}"/><text x="160" y="245" text-anchor="middle" font-family="Arial" font-weight="700" font-size="24" fill="${C.lime}">98%</text>
      <circle cx="270" cy="215" r="16" fill="${C.lime}"/><circle cx="270" cy="260" r="16" fill="${C.grey}"/>
      <path d="M330 220 C380 220 380 120 330 110" stroke="${C.ink}" stroke-width="10" fill="none" stroke-linecap="round"/>`),
    tank: wrap(`<path d="M110 120 H290 L270 300 Q266 318 246 318 H154 Q134 318 130 300z" fill="${C.light}" stroke="${C.body}" stroke-width="8"/>
      <rect x="160" y="88" width="80" height="36" rx="10" fill="${C.ink}"/><path d="M126 200 H274 L266 300 Q263 312 248 312 H152 Q137 312 134 300z" fill="#bfe08a" opacity=".8"/>
      ${[0, 1, 2, 3].map(i => `<rect x="280" y="${150 + i * 36}" width="16" height="4" fill="${C.body}"/>`).join("")}
      <text x="200" y="175" text-anchor="middle" font-family="Arial" font-weight="700" font-size="30" fill="${C.body}">40 L</text>`),
    remote: wrap(`<rect x="80" y="150" width="240" height="160" rx="40" fill="${C.body}"/><rect x="125" y="95" width="150" height="100" rx="10" fill="${C.ink}"/>
      <rect x="135" y="105" width="130" height="80" rx="6" fill="#2f4b3a"/><path d="M145 170 L180 140 L205 158 L250 120" stroke="${C.lime}" stroke-width="5" fill="none"/>
      <circle cx="135" cy="250" r="26" fill="${C.ink}"/><circle cx="265" cy="250" r="26" fill="${C.ink}"/><circle cx="135" cy="250" r="10" fill="${C.grey}"/><circle cx="265" cy="250" r="10" fill="${C.grey}"/>
      <rect x="180" y="230" width="40" height="10" rx="5" fill="${C.lime}"/>`),
    motor: wrap(`<rect x="130" y="120" width="140" height="170" rx="18" fill="${C.body}"/>
      ${[0, 1, 2, 3, 4, 5].map(i => `<rect x="${142 + i * 21}" y="140" width="10" height="130" rx="5" fill="${C.ink}"/>`).join("")}
      <rect x="120" y="100" width="160" height="30" rx="12" fill="${C.ink}"/><rect x="185" y="70" width="30" height="34" rx="6" fill="${C.grey}"/>
      <rect x="120" y="282" width="160" height="22" rx="10" fill="${C.ink}"/><rect x="150" y="290" width="100" height="6" rx="3" fill="${C.lime}"/>`),
    filter: wrap(`<rect x="150" y="90" width="100" height="40" rx="10" fill="${C.ink}"/><rect x="160" y="130" width="80" height="170" rx="12" fill="${C.light}" stroke="${C.body}" stroke-width="6"/>
      ${[0, 1, 2, 3, 4, 5, 6].map(i => `<line x1="166" y1="${150 + i * 21}" x2="234" y2="${150 + i * 21}" stroke="${C.grey}" stroke-width="3"/>`).join("")}
      ${[0, 1, 2].map(i => `<line x1="${182 + i * 18}" y1="136" x2="${182 + i * 18}" y2="294" stroke="${C.grey}" stroke-width="3"/>`).join("")}
      <rect x="150" y="296" width="100" height="16" rx="6" fill="${C.lime}"/>`),
    spreader: wrap(`<path d="M100 100 H300 L240 240 H160z" fill="${C.light}" stroke="${C.body}" stroke-width="8"/>
      <rect x="160" y="236" width="80" height="34" rx="8" fill="${C.ink}"/><ellipse cx="200" cy="286" rx="70" ry="14" fill="${C.body}"/>
      <path d="M118 120 H282 L262 165 H138z" fill="#d9c58a"/>
      ${[[-90, 300], [-60, 315], [60, 312], [95, 298], [-20, 322], [30, 324]].map(([x, y]) => `<circle cx="${200 + x}" cy="${y}" r="5" fill="#c9a94f"/>`).join("")}`),
  };

  const P = (id, cat, ua, en, sku, price, img) => ({ $id: "demo-" + id, category: cat, product_name: ua, product_name_en: en, artical: sku, price, url: IMG[img], demo: true });
  window.DEMO_PRODUCTS = [
    P(1, "Акумулятори", "Акумулятор 30 Ah для агродрона класу T50", "30 Ah battery for T50-class agri-drone", "SC-BAT-30", 52000, "battery"),
    P(2, "Акумулятори", "Зарядна станція 9 кВт з охолодженням", "9 kW charging station with cooling", "SC-CHG-9", 68000, "charger"),
    P(3, "Пропелери", "Пропелер 54″ для T50, пара (CW + CCW)", "54″ propeller for T50, pair (CW + CCW)", "SC-PRP-54", 4800, "prop"),
    P(4, "Обприскування", "Відцентровий розпилювач у зборі", "Centrifugal sprinkler assembly", "SC-NOZ-01", 7900, "nozzle"),
    P(5, "Обприскування", "Бак для розчину 40 л", "40 L spray tank", "SC-TNK-40", 11500, "tank"),
    P(6, "Обприскування", "Фільтр бака, сітка 50 mesh", "Tank filter, 50 mesh", "SC-FLT-50", 650, "filter"),
    P(7, "Запчастини", "Мотор з регулятором ESC", "Motor with ESC", "SC-MOT-01", 16500, "motor"),
    P(8, "Запчастини", "Пульт керування з екраном 7″", "Remote controller with 7″ screen", "SC-RC-7", 39000, "remote"),
    P(9, "Обприскування", "Система розкидання гранул 50 л", "50 L granule spreading system", "SC-SPR-50", 45000, "spreader"),
  ];
})();
