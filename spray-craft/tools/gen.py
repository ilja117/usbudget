#!/usr/bin/env python3
"""Генерує сторінки сайту Spray Craft зі спільних частин (шапка, футер, форма заявки).

Запуск:  python3 tools/gen.py
Сторінки пишуться в корінь spray-craft/. index.html редагується вручну:
скрипт лише оновлює в ньому шапку, форму заявки та футер.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CART_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h9.2a1 1 0 0 0 1-.8L20 8H6.2"/><circle cx="9" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/></svg>'
MAP = "https://www.google.com/maps/search/?api=1&query=%D0%A7%D0%B5%D0%BC%D0%B5%D1%80+%D0%A7%D0%B5%D1%80%D0%BD%D1%96%D0%B3%D1%96%D0%B2%D1%81%D1%8C%D0%BA%D0%B0+%D0%BE%D0%B1%D0%BB"

NAV = [("index.html#service", "Послуги", "svc"), ("index.html#advantages", "Переваги", ""),
       ("compare.html", "Порівняння", "compare"), ("our-service.html", "Сервіс", "service"),
       ("catalog.html", "Магазин", "shop"), ("#contacts", "Контакти", "")]


def head(title, desc):
    return f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Unbounded:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
'''


def header(active="", contacts="#contacts"):
    links = "\n".join(
        f'      <a href="{h if h != "#contacts" else contacts}"{" aria-current=\"page\"" if k and k == active else ""}>{t}</a>' for h, t, k in NAV)
    return f'''<header class="top" id="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Spray Craft — на головну"><img src="img/logo.svg" alt="Spray Craft" width="160" height="38"></a>
    <nav class="nav" id="nav">
{links}
    </nav>
    <a class="top-phone" href="tel:+380997596245">+380 99 759 62 45</a>
    <a class="cart-btn" href="cart.html" aria-label="Кошик">{CART_ICO}<span class="cart-count" hidden>0</span></a>
    <a class="btn btn-sm" href="{contacts}">Розрахувати вартість</a>
    <a class="lang-sw" href="en/__PAGE__" lang="en" title="English">EN</a>
    <button class="burger" aria-label="Меню" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
  </div>
</header>'''


def lead(title="Швидкий розрахунок вартості",
         text="Залиште ім’я та телефон — консультант зв’яжеться з вами і порахує ціну обробки під вашу культуру та площу.",
         service="", button="Отримати розрахунок"):
    return f'''<section id="contacts">
  <div class="wrap">
    <div class="lead rv" id="lead">
      <img class="lead-drone" src="img/drone.webp" alt="">
      <div>
        <h2>{title}</h2>
        <p>{text}</p>
      </div>
      <div>
        <form class="lf">
          <input type="hidden" name="service" value="{service}">
          <input name="name" autocomplete="name" placeholder="Ваше ім’я" required aria-label="Ваше ім’я">
          <input name="phone" type="tel" autocomplete="tel" placeholder="+380 __ ___ __ __" required aria-label="Телефон" pattern="[\\d\\s()+\\-]{{9,}}">
          <button class="btn" type="submit">{button} {ARROW}</button>
          <small>Або телефонуйте: <a href="tel:+380997596245"><b>+380 99 759 62 45</b></a></small>
        </form>
        <div class="lf-ok"><h3>Дякуємо за заявку!</h3><p>Ми зв’яжемося з вами найближчим часом.</p></div>
      </div>
    </div>
  </div>
</section>'''


def footer():
    return f'''<footer id="foot">
  <div class="wrap">
    <div class="foot">
      <div>
        <img src="img/logo.svg" alt="Spray Craft">
        <p>Оптимізуйте господарство з нашими дронами: ефективне обприскування, точне розподілення засобів, інноваційні технології.</p>
        <div class="socials">
          <a href="https://t.me/spray_craft" target="_blank" rel="noopener" aria-label="Telegram"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.4 4.3 18.3 19c-.2 1-.8 1.3-1.7.8l-4.7-3.5-2.3 2.2c-.3.3-.5.5-1 .5l.3-4.8 8.8-7.9c.4-.3-.1-.5-.6-.2L6.2 13 1.6 11.6c-1-.3-1-1 .2-1.5l18-6.9c.8-.3 1.6.2 1.6 1.1z"/></svg></a>
          <a href="#" aria-label="Instagram (додайте посилання)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
          <a href="#" aria-label="Facebook (додайте посилання)"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.3V10H7v4h3v7h4v-7h3l.5-4H14V8.6c0-.4.2-.6.6-.6z"/></svg></a>
          <a href="#" aria-label="YouTube (додайте посилання)"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M22 8.2c-.2-1.6-1-2.6-2.6-2.8C17.2 5.1 12 5.1 12 5.1s-5.2 0-7.4.3C3 5.6 2.2 6.6 2 8.2 1.8 9.4 1.8 12 1.8 12s0 2.6.2 3.8c.2 1.6 1 2.6 2.6 2.8 2.2.3 7.4.3 7.4.3s5.2 0 7.4-.3c1.6-.2 2.4-1.2 2.6-2.8.2-1.2.2-3.8.2-3.8s0-2.6-.2-3.8zM10 15V9l5.2 3z"/></svg></a>
          <a href="#" aria-label="TikTok (додайте посилання)"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3h-3.3v12.2a2.8 2.8 0 1 1-2-2.7V9.1a6.1 6.1 0 1 0 5.3 6V9a7.6 7.6 0 0 0 4.4 1.4V7.1a4.4 4.4 0 0 1-4.4-4.1z"/></svg></a>
        </div>
      </div>
      <div>
        <h4>Послуги</h4>
        <ul>
          <li><a href="entering.html">Внесення ЗЗР</a></li>
          <li><a href="desiccation.html">Десикація</a></li>
          <li><a href="trichograms.html">Внесення трихограми</a></li>
          <li><a href="rare-fertilizers.html">Диференційне внесення</a></li>
          <li><a href="our-service.html">Сервіс агродронів</a></li>
          <li><a href="catalog.html">Магазин</a></li>
          <li><a href="compare.html">Порівняння з конкурентами</a></li>
        </ul>
      </div>
      <div>
        <h4>Контакти</h4>
        <ul>
          <li><a class="big" href="tel:+380997596245">+380 99 759 62 45</a></li>
          <li><a class="big" href="tel:+380933070576">+380 93 307 05 76</a></li>
          <li><a href="mailto:spraycraft6@gmail.com">spraycraft6@gmail.com</a></li>
          <li><a href="{MAP}" target="_blank" rel="noopener">Чернігівська обл., с. Чемер</a></li>
        </ul>
      </div>
    </div>
    <div class="copy"><span>© Spray Craft, 2026. Усі права захищено.</span><span class="lang"><b>UA</b> · <a href="en/__PAGE__">EN</a></span></div>
  </div>
</footer>

<div class="callbar">
  <a class="btn" href="tel:+380997596245">Подзвонити</a>
  <a class="btn btn-ghost" style="background:var(--paper)" href="#contacts">Заявка</a>
</div>'''


def tail(extra_js=""):
    return f'''
<script src="js/site.js"></script>{extra_js}
</body>
</html>
'''


SERVICES = {
    "entering": ("entering.html", "Внесення ЗЗР", "Захист рослин дроном без колій і перевитрат.", "img/svc-zzr.webp"),
    "desiccation": ("desiccation.html", "Десикація", "Рівномірне дозрівання і раннє збирання.", "img/svc-desic.webp"),
    "trichograms": ("trichograms.html", "Внесення трихограми", "Біологічний захист утричі дешевше за інсектициди.", "img/svc-tricho.webp"),
    "rare-fertilizers": ("rare-fertilizers.html", "Диференційне внесення", "Норма за картою: більше там, де треба.", "img/svc-diff.webp"),
}


def other_services(current):
    cards = []
    for key, (href, name, sub, img) in SERVICES.items():
        if key == current:
            continue
        cards.append(f'''      <a class="mini rv" href="{href}">
        <span class="mini-img"><img src="{img}" alt=""></span>
        <span class="mini-body"><b>{name}</b><span>{sub}</span></span>
        <span class="mini-arr">{ARROW}</span>
      </a>''')
    return f'''<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">Інші послуги</span><h2>Що ще зробимо в полі</h2></div></div>
    <div class="minis">
{chr(10).join(cards)}
    </div>
  </div>
</section>'''


def service_page(key, *, title, desc, tag, h1, lead_text, img, img_alt, chip, facts, body, aside_list):
    href, name, _, _ = SERVICES[key]
    facts_html = "\n".join(f'      <div class="stat"><b>{b}</b><span>{s}</span></div>' for b, s in facts)
    aside = "\n".join(f"<li>{x}</li>" for x in aside_list)
    return (head(title, desc) + header("svc") + f'''

<main>
<section class="phero">
  <div class="wrap phero-in">
    <div>
      <nav class="crumbs" aria-label="Навігація"><a href="index.html">Головна</a><span>/</span><a href="index.html#service">Послуги</a><span>/</span><span aria-current="page">{name}</span></nav>
      <span class="eyebrow reveal-1">{tag}</span>
      <h1 class="reveal-1">{h1}</h1>
      <p class="hero-lead reveal-2">{lead_text}</p>
      <div class="hero-cta reveal-3">
        <a class="btn" href="#contacts">Замовити обробку {ARROW}</a>
        <a class="btn btn-ghost" href="tel:+380997596245">Подзвонити</a>
      </div>
    </div>
    <figure class="phero-img reveal-2">
      <img src="{img}" alt="{img_alt}">
      <figcaption class="chip-float">{chip}</figcaption>
    </figure>
  </div>
  <div class="wrap">
    <div class="stats rv">
{facts_html}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap article-grid">
    <article class="prose">
{body}
    </article>
    <aside class="side">
      <div class="side-card rv">
        <span class="eyebrow">Замовити</span>
        <h3>{name}</h3>
        <ul class="ticks">{aside}</ul>
        <a class="btn" href="#contacts" style="width:100%;justify-content:center">Отримати розрахунок</a>
        <a class="side-phone" href="tel:+380997596245">+380 99 759 62 45</a>
      </div>
    </aside>
  </div>
</section>

''' + other_services(key) + "\n\n" + lead(service=name) + "\n</main>\n\n" + footer() + tail())


# ---------------------------------------------------------------- сторінки послуг
PAGES = {}

PAGES["entering.html"] = service_page(
    "entering",
    title="Внесення ЗЗР агродронами — Spray Craft",
    desc="Внесення засобів захисту рослин агродронами: точна норма, 5–7 л/га робочого розчину, без колій і втрат урожаю.",
    tag="Врятуємо врожай",
    h1="Внесення ЗЗР <em>дронами</em>",
    lead_text="Фунгіциди, гербіциди та інсектициди точно за нормою, без колій і без пропусків. Працюємо навіть тоді, коли поле не тримає техніку.",
    img="img/p-zzr.webp", img_alt="Агродрон над полем озимих",
    chip="<b>5–7 л/га</b> робочого розчину",
    facts=[("0", "технологічних колій і витоптаних рослин"), ("до 6%", "урожаю зберігаємо замість втрат під колесами"),
           ("5–7 л", "розчину на гектар замість 100–200 л"), ("RTK", "точність маршруту до сантиметрів")],
    aside_list=["Фунгіциди, гербіциди, інсектициди", "Мікродобрива та стимулятори", "Обробка за картою-завданням", "Звіт і трек обробки"],
    body='''      <p class="intro">Внесення засобів захисту рослин (ЗЗР) агродронами — одна з найперспективніших технологій в агро. Вона дає точне й ефективне застосування препаратів, підвищує продуктивність і зменшує навантаження на довкілля.</p>
      <h2>Чому традиційне обприскування втрачає гроші</h2>
      <p>Ручні обприскувачі й трактори не завжди забезпечують точність і рівномірність. Через це на одних ділянках препарату забагато, на інших — замало. Перевитрата коштує грошей, недостача — врожаю, а колеса техніки ще й витоптують посіви.</p>
      <figure class="wide"><img src="img/stock-t50-sky.webp" alt="Агродрон DJI Agras у польоті"><figcaption>Агродрон летить на висоті 2–4 м над культурою, тож крапля не зноситься вітром і падає туди, куди треба.</figcaption></figure>
      <h2>Як працює дрон</h2>
      <p>Агродрон летить за заздалегідь побудованим маршрутом із RTK-навігацією і тримає задану норму на кожному метрі поля. Низхідний потік від гвинтів заганяє ультрадрібну краплю в нижній ярус рослин, тому препарат краще засвоюється.</p>
      <ul>
        <li><strong>Точність.</strong> Норма вноситься рівномірно, без перекриттів і пропусків.</li>
        <li><strong>Економія ресурсів.</strong> Менше препарату, води й пального, ніж при наземній обробці.</li>
        <li><strong>Без колій.</strong> Дрон не торкається поля, тож культура не витоптується, а ґрунт не ущільнюється.</li>
        <li><strong>Будь-які умови.</strong> Мокре поле, схили, високі посіви — для дрона не перешкода.</li>
      </ul>
      <div class="callout"><b>Екологічно.</b> Точне внесення допомагає уникнути надлишку хімії і зробити господарство стійкішим, зберігаючи високий урожай.</div>
      <h2>Підсумок</h2>
      <p>Внесення ЗЗР агродронами вирішує головні проблеми традиційних методів: неточність, перевитрату і втрати від колій. Це інструмент, який водночас ефективний і бережливий до ґрунту та довкілля.</p>''')

PAGES["desiccation.html"] = service_page(
    "desiccation",
    title="Десикація агродронами — Spray Craft",
    desc="Десикація соняшнику, ріпаку, сої та зернових агродронами: рівномірне дозрівання, раннє збирання, без витоптування посівів.",
    tag="Ідеальний результат",
    h1="Десикація <em>дронами</em>",
    lead_text="Підсушуємо посіви перед збиранням, щоб культура дозріла рівномірно, а комбайн вийшов у поле раніше й без втрат.",
    img="img/p-desic.webp", img_alt="Соняшник перед збиранням",
    chip="<b>Соняшник, ріпак, соя</b> та зернові",
    facts=[("5–10%", "рослин соняшнику топче наземна техніка — дрон ні"), ("0", "колій у високих густих посівах"),
           ("раніше", "збирання і менше залежності від погоди"), ("рівно", "дозрівання по всьому полю")],
    aside_list=["Соняшник, ріпак, соя, зернові", "Підбір строків і норми", "Обробка високих посівів", "Звіт і трек обробки"],
    body='''      <p class="intro">Десикація — це підсушування рослин на корені перед збиранням. Препарат-десикант пришвидшує дозрівання і висихання культури та бур’янів, тому поле стає готовим до збирання одночасно.</p>
      <h2>Навіщо потрібна десикація</h2>
      <ul>
        <li><strong>Рівномірне дозрівання.</strong> Вся площа достигає одночасно, без зелених ділянок.</li>
        <li><strong>Раннє збирання.</strong> Комбайн виходить у поле раніше, і ви менше залежите від осінніх дощів.</li>
        <li><strong>Менше втрат.</strong> Зменшується ризик гнилей і хвороб у вологу погоду, зберігаються кількість і якість урожаю.</li>
        <li><strong>Чистіше поле.</strong> Підсихають і бур’яни, тому комбайн працює легше, а зерно менш вологе.</li>
      </ul>
      <figure class="wide"><img src="img/stock-mobile-unit.webp" alt="Агродрон на мобільній платформі біля поля"><figcaption>Мобільна платформа з дроном і баком для розчину розгортається просто біля поля.</figcaption></figure>
      <h2>Чому саме дрон</h2>
      <p>На момент десикації культура висока й густа. Наземний обприскувач у такому посіві ламає та витоптує рослини: на соняшнику це 5–10% рослин уздовж колій. Дрон пролітає над посівом і нічого не пошкоджує.</p>
      <ul>
        <li><strong>Точність.</strong> Препарат вноситься рівномірно по всій площі, без пропусків.</li>
        <li><strong>Економія ресурсів.</strong> Менше води та препарату, ніж при наземній обробці.</li>
        <li><strong>Швидкість.</strong> Обробку можна провести саме у вузьке оптимальне вікно.</li>
      </ul>
      <div class="callout"><b>Порада.</b> Десикацію проводять при вологості насіння близько 30% (для соняшнику) — ми допоможемо визначити строки під вашу культуру.</div>''')

PAGES["trichograms.html"] = service_page(
    "trichograms",
    title="Внесення трихограми дронами — Spray Craft",
    desc="Внесення трихограми агродронами: біологічний захист від совок, вогнівки і кукурудзяного метелика, утричі дешевше за інсектициди.",
    tag="Без шкідників",
    h1="Внесення <em>трихограми</em>",
    lead_text="Біологічний захист кукурудзи, соняшнику та інших культур від совок і вогнівки. Без хімії і втричі дешевше за інсектициди.",
    img="img/p-tricho.webp", img_alt="Трихограма крупним планом",
    chip="<b>від 500 га</b> за день одним дроном",
    facts=[("40–85%", "ефективність проти шкідників залежно від умов"), ("до 14", "поколінь трихограми за сезон"),
           ("6–8 $", "за дві обробки на гектар"), ("×3", "дешевше, ніж інсектициди")],
    aside_list=["Кукурудза, соняшник та інші культури", "Три строки внесення", "Підходить для органіки", "Від 500 га за день"],
    body='''      <p class="intro">Дрони задають нові стандарти точності в агро. Одна з найефективніших сфер їх використання — внесення трихограми, сучасного методу біологічного захисту культур від шкідливих комах.</p>
      <h2>Що таке трихограма</h2>
      <p>Трихограма — дрібна перетинчастокрила комаха, яку розводять у лабораторіях. Самка відкладає яйця всередину яєць шкідників, і личинки знищують їх зсередини. Одна самка відкладає 40–80 яєць, дорослі особини виходять уже статевозрілими, а за сезон розвивається до 14 поколінь.</p>
      <h2>Коли вносимо</h2>
      <ol class="steps-list">
        <li><b>Початок</b> відкладання яєць шкідником.</li>
        <li><b>Масове</b> відкладання яєць.</li>
        <li><b>Через 1–2 тижні</b> після другого внесення.</li>
      </ol>
      <h2>Переваги</h2>
      <ul>
        <li><strong>Екологічність.</strong> Чистий метод, придатний для органічного землеробства.</li>
        <li><strong>Проникність.</strong> Трихограма знаходить яйця шкідників у важкодоступних місцях рослини.</li>
        <li><strong>Широкий спектр.</strong> Підходить для різних культур.</li>
        <li><strong>Економічність.</strong> Утричі дешевше, ніж інсектициди.</li>
      </ul>
      <h2>Порівняння витрат на 1 га</h2>
      <div class="tbl-wrap"><table class="cmp">
        <thead><tr><th></th><th>Інсектицид</th><th>Трихограма дроном</th></tr></thead>
        <tbody>
          <tr><td>Одна обробка</td><td>10–15 $</td><td><b>3,5–4 $</b></td></tr>
          <tr><td>Дві обробки</td><td>20–30 $</td><td><b>6–8 $</b></td></tr>
          <tr><td>Пальне, підвіз води, зарплата</td><td>додатково</td><td><b>вже враховано</b></td></tr>
        </tbody>
      </table></div>
      <p>Ціни на інсектициди системної дії проти совок, вогнівок і кукурудзяного метелика наведено за нормою на 1 га. Через 2–4 покоління шкідників потрібно щонайменше дві обробки. Вартість трихограми включає і саму трихограму, і внесення.</p>
      <div class="callout"><b>Економія:</b> 14–22 $ на кожному гектарі, тобто 1 400–2 200 $ на 100 га лише на препаратах.</div>''')

PAGES["rare-fertilizers.html"] = service_page(
    "rare-fertilizers",
    title="Диференційне внесення агродроном — Spray Craft",
    desc="Диференційне внесення добрив і ЗЗР агродроном за картами-завданнями: економія добрив 15–30%, ЗЗР 10–25%.",
    tag="Збільшення врожаю",
    h1="Диференційне <em>внесення</em>",
    lead_text="Дрон змінює норму прямо в польоті за картою-завданням: більше добрив туди, де рослинам бракує, менше — там, де все гаразд.",
    img="img/svc-diff.webp", img_alt="Карта неоднорідності поля для диференційного внесення",
    chip="<b>15–30%</b> економії добрив",
    facts=[("15–30%", "економії добрив за сезон"), ("10–25%", "менше засобів захисту рослин"),
           ("+0,3 т/га", "прибавки на сої в господарстві на Вінниччині"), ("RTK", "сантиметрова точність позиціонування")],
    aside_list=["Карти-завдання з супутника або дрона", "Азот, фосфор, калій, мікроелементи", "Локальне внесення ЗЗР", "Звіт і трек обробки"],
    body='''      <p class="intro">Диференційне внесення — це обробка поля не однією нормою, а точково, відповідно до потреб рослин у кожній зоні. Норма змінюється під час польоту за картою-завданням, що базується на реальних даних про стан посівів або ґрунту.</p>
      <h2>Карти-завдання</h2>
      <p>Основа точного внесення — якісна карта поля. Її будують за супутниковими знімками, спектральним аналізом, даними дронів-сканерів або агрохімічним аналізом ґрунту. Карта показує зони високої, середньої й низької продуктивності, нестачу азоту, фосфору чи калію, осередки шкідників і хвороб. Програма перетворює її на маршрут і норми для кожної ділянки.</p>
      <figure class="wide"><img src="img/stock-t50-sky.webp" alt="Агродрон у польоті"><figcaption>Під час польоту дрон зчитує свою позицію і змінює подачу розчину відповідно до карти.</figcaption></figure>
      <h2>Як дрон виконує завдання</h2>
      <p>Агродрон має GPS і RTK-модуль для точного позиціонування та форсунки зі змінною нормою. Над зоною з нестачею живлення він збільшує норму, над здоровою ділянкою — зменшує або вимикає подачу. Так економляться матеріали, час і ресурс техніки. А ще дрон працює там, де важка техніка застрягає: після дощів, на схилах, на вологих ділянках.</p>
      <h2>Що це дає</h2>
      <ul>
        <li><strong>Економія добрив 15–30% за сезон.</strong> Наприклад, на 500 га кукурудзи скорочення азоту на 20% дає до 8–10 тис. $.</li>
        <li><strong>На 10–25% менше ЗЗР.</strong> Менше витрат і менше хімії в ґрунтових водах.</li>
        <li><strong>Без ущільнення ґрунту</strong> і пошкодження посівів.</li>
      </ul>
      <h2>Приклади на культурах</h2>
      <div class="crop-grid">
        <div><b>Пшениця</b><span>Локальні фунгіциди у вологі періоди, коли хвороба лише на окремих ділянках.</span></div>
        <div><b>Соняшник і кукурудза</b><span>Оптимізація азотного живлення в критичні фази.</span></div>
        <div><b>Соя і ріпак</b><span>Локальне обприскування проти шкідників без впливу на здорові рослини.</span></div>
      </div>
      <div class="callout"><b>Кейс.</b> Господарство на Вінниччині, 1 200 га сої: диференційне обприскування проти павутинного кліща заощадило понад 15% інсектициду за сезон і дало прибавку до 0,3 т/га.</div>''')

# ---------------------------------------------------------------- сервіс
PAGES["our-service.html"] = (head("Сервіс і ремонт агродронів — Spray Craft",
                                  "Ремонт, діагностика та обслуговування агродронів і квадрокоптерів будь-яких марок. Оригінальні запчастини, гарантія.")
    + header("service") + f'''

<main>
<section class="phero">
  <div class="wrap phero-in">
    <div>
      <nav class="crumbs" aria-label="Навігація"><a href="index.html">Головна</a><span>/</span><span aria-current="page">Сервіс</span></nav>
      <span class="eyebrow reveal-1">Сервіс Spray Craft</span>
      <h1 class="reveal-1">Ремонт і обслуговування <em>агродронів</em></h1>
      <p class="hero-lead reveal-2">Як і будь-яка професійна техніка, агродрон потребує регулярного обслуговування. Беремо на себе повний цикл: від діагностики до складного ремонту.</p>
      <div class="hero-cta reveal-3">
        <a class="btn" href="#contacts">Замовити сервіс {ARROW}</a>
        <a class="btn btn-ghost" href="tel:+380997596245">Подзвонити</a>
      </div>
    </div>
    <figure class="phero-img tall reveal-2">
      <img src="img/team-service.webp" alt="Інженери Spray Craft обслуговують агродрон">
      <figcaption class="chip-float"><b>Будь-які марки</b> та моделі БПЛА</figcaption>
    </figure>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">Основні послуги</span><h2>Що робимо в сервісі</h2></div>
      <p>Оперативно знаходимо несправність, ремонтуємо і повертаємо дрон у поле. Знаємо, як дорого коштує простій у сезон.</p></div>
    <div class="svc-list">
      <div class="svc-li rv"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span><h3>Повна діагностика</h3><p>Перевіряємо всі системи: живлення, двигуни, обприскувальну систему, датчики й навігацію.</p></div>
      <div class="svc-li rv"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg></span><h3>Заміна деталей</h3><p>Міняємо пошкоджені вузли на оригінальні запчастини.</p></div>
      <div class="svc-li rv"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/></svg></span><h3>Налаштування і калібрування</h3><p>Калібруємо компас, IMU, витратоміри та форсунки, оновлюємо прошивку.</p></div>
      <div class="svc-li rv"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></span><h3>Профілактичне ТО</h3><p>Регламентне обслуговування до і після сезону, щоб дрон не підвів у полі.</p></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap about">
    <div class="about-photo rv"><img src="img/stock-t50-ground.webp" alt="Агродрон DJI Agras перед обслуговуванням"></div>
    <div class="rv">
      <span class="eyebrow">Чому ми</span>
      <h2>Розуміємо ціну простою в сезон</h2>
      <p>Ми самі щодня працюємо агродронами в полі, тому знаємо, наскільки важлива безвідмовність техніки під час польотів. Пропонуємо швидкі й ефективні рішення.</p>
      <ul class="ticks big">
        <li>Ремонт будь-яких марок і моделей БПЛА</li>
        <li>Кваліфіковані інженери з досвідом в агросекторі</li>
        <li>Гарантія якості на всі види робіт</li>
        <li>Оригінальні запчастини</li>
      </ul>
      <div class="service-strip"><p><strong>Потрібні запчастини?</strong> Подивіться наявність у нашому магазині.</p><a href="catalog.html">Магазин →</a></div>
    </div>
  </div>
</section>
''' + lead("Залишились питання?", "Менеджер відповість на всі запитання, оцінить ремонт і допоможе організувати доставку дрона в сервіс.", "Сервіс БПЛА", "Замовити сервіс")
    + "\n</main>\n\n" + footer() + tail())

# ---------------------------------------------------------------- магазин
PAGES["catalog.html"] = (head("Магазин — Spray Craft", "Магазин Spray Craft: товари та запчастини для агродронів з доставкою Новою поштою.")
    + header("shop") + f'''

<main>
<section class="phero slim">
  <div class="wrap">
    <nav class="crumbs" aria-label="Навігація"><a href="index.html">Головна</a><span>/</span><span aria-current="page">Магазин</span></nav>
    <div class="sec-head" style="margin:0">
      <div><span class="eyebrow">Магазин Spray Craft</span><h1 style="font-size:clamp(36px,5.4vw,68px);margin-top:16px">Все для агродронів</h1></div>
      <p>Обирайте товари, додавайте в кошик і оформлюйте замовлення з доставкою Новою поштою. Не знайшли потрібне? <a href="tel:+380997596245">Зателефонуйте</a> — підберемо.</p>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:32px">
  <div class="wrap">
    <div class="shop-bar">
      <div class="chips-filter" id="filters" role="group" aria-label="Фільтр за моделлю"><button aria-pressed="true" data-f="">Усі</button></div>
      <label class="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q" type="search" placeholder="Пошук за назвою чи артикулом" aria-label="Пошук"></label>
    </div>
    <div class="demo-note" id="demo-note" hidden><b>Тестова вітрина.</b> Товари й ціни нижче — шаблон для презентації. Справжні товари підтягнуться з бази, щойно вона буде доступна.</div>
    <div class="products" id="products" aria-live="polite">
      {''.join('<div class="pcard skel"><div class="pimg"></div><div class="pbody"><i></i><i></i><i></i></div></div>' for _ in range(8))}
    </div>
    <div class="shop-empty" id="shop-empty" hidden>
      <h3>Не вдалося завантажити товари</h3>
      <p>Перевірте з’єднання або зателефонуйте нам: <a href="tel:+380997596245">+380 99 759 62 45</a>. Ми підберемо потрібне.</p>
    </div>
  </div>
</section>

''' + lead("Не знайшли потрібне?", "Залиште телефон — підберемо запчастину або комплектуючі під вашу модель дрона.", "Магазин", "Підібрати товар")
    + "\n</main>\n\n" + footer()
    + tail('\n<script src="https://cdn.jsdelivr.net/npm/appwrite@17.0.0"></script>\n<script src="js/demo-products.js"></script>\n<script src="js/catalog.js"></script>'))

# ---------------------------------------------------------------- кошик
# ---------------------------------------------------------------- порівняння
Y = '<span class="ck y" title="Так">✓</span>'
N = '<span class="ck n" title="Ні">—</span>'
Q = '<span class="ck q">не вказано</span>'
def T(x): return f'<span class="tplv">{x}</span>'
CMP_ROWS = [
    ("Послуги в полі", None),
    ("Внесення ЗЗР", (Y, Y, Y)),
    ("Десикація", (Y, Y, Y)),
    ("Внесення трихограми", (Y, Y, Y)),
    ("Добрива та мікродобрива", (Y, Y, Y)),
    ("Диференційне внесення за картами-завданнями", (Y, Q, Q)),
    ("Аналіз ґрунту", (N, N, Y)),
    ("Розкидання бактороденциду", (N, Y, N)),
    ("Обприскування садів", (N, Y, N)),
    ("Техніка та навчання", None),
    ("Продаж нових агродронів DJI Agras", (N, Y, Y)),
    ("Вживані агродрони", (N, Y, N)),
    ("Запчастини й аксесуари", (Y, Y, Y)),
    ("Ремонт і обслуговування дронів", (Y, Y, Y)),
    ("Школа пілотів", (N, "Так, 3 дні · 80 000 грн", "Так, курси «Інтенсив» і AGRODRONES Pro")),
    ("Масштаб (за даними компаній)", None),
    ("Оброблено", (T("___ га"), "600 000+ га", "285+ тис. га у 2021–2026")),
    ("Досвід", (T("з ____ року"), "7 років", "засновник в агро з 2007 року")),
    ("Продуктивність", (T("___ га/день"), "до 5 000 га/день", Q)),
    ("Команда", (T("___ осіб"), Q, "50+ фахівців")),
    ("Вартість", None),
    ("Як дізнатися ціну", ("Калькулятор втрат + розрахунок менеджера", "Онлайн-калькулятор вартості", "Консультація")),
]
def cmp_table():
    rows = []
    for name, vals in CMP_ROWS:
        if vals is None:
            rows.append(f'<tr class="grp"><th colspan="4" scope="colgroup">{name}</th></tr>')
        else:
            rows.append(f'<tr><th scope="row">{name}</th>' + "".join(f'<td{" class=\"me\"" if i == 0 else ""}>{v}</td>' for i, v in enumerate(vals)) + '</tr>')
    return "\n".join("          " + r for r in rows)

PAGES["compare.html"] = (head("Spray Craft, Agroflot та Agronix: порівняння — Spray Craft",
                              "Порівняння сервісів обробки полів агродронами: Spray Craft, Agroflot та Agronix — послуги, техніка, масштаб і ціни.")
    + header("compare") + f"""

<main>
<section class="phero slim">
  <div class="wrap">
    <nav class="crumbs" aria-label="Навігація"><a href="index.html">Головна</a><span>/</span><span aria-current="page">Порівняння</span></nav>
    <div class="sec-head" style="margin:0">
      <div><span class="eyebrow">Чесне порівняння</span><h1 style="font-size:clamp(34px,5vw,64px);margin-top:16px">Spray Craft, Agroflot <em>та Agronix</em></h1></div>
      <p>Великі гравці ринку продають дрони, навчають пілотів і обробляють сотні тисяч гектарів. Ми — польова бригада, яка зосереджена на якості обробки вашого поля. Ось як ми відрізняємося.</p>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:40px">
  <div class="wrap">
    <div class="who">
      <div class="who-card me rv"><span class="tag">Ми</span><h3>Spray Craft</h3><p>Обробка полів агродронами, сервіс дронів і магазин запчастин. Мобільна бригада з Чернігівщини.</p><ul class="ticks"><li>Диференційне внесення за картами</li><li>Власний ремонт дронів</li><li>Один контакт від заявки до звіту</li></ul></div>
      <div class="who-card rv"><h3>Agroflot</h3><p>Продаж агродронів DJI Agras, нових і вживаних, запчастини, агропослуги, школа пілотів і власний стаціонарний сервіс.</p><a href="https://agroflot.com/" target="_blank" rel="noopener nofollow">agroflot.com ↗</a></div>
      <div class="who-card rv"><h3>Agronix</h3><p>Продаж агродронів DJI Agras, агропослуги, аналіз ґрунту, сервіс і навчання пілотів.</p><a href="https://agronix.ua/" target="_blank" rel="noopener nofollow">agronix.ua ↗</a></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">Порівняльна таблиця</span><h2>Послуги, техніка, масштаб</h2></div>
      <p>Дані конкурентів — з їхніх офіційних сайтів станом на 7 грудня 2026 року. Позначка «не вказано» означає, що на сайті компанії цієї інформації немає.</p></div>
    <div class="cmp-wrap rv">
      <table class="cmp-big">
        <thead><tr><th scope="col"><span class="sr">Критерій</span></th><th scope="col" class="me">Spray Craft</th><th scope="col">Agroflot</th><th scope="col">Agronix</th></tr></thead>
        <tbody>
{cmp_table()}
        </tbody>
      </table>
    </div>
    <p class="cmp-legend"><span class="ck y">✓</span> є &nbsp; <span class="ck n">—</span> немає &nbsp; <span class="tplv">___</span> заповніть своїми даними</p>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">Коли обрати нас</span><h2>Чому господарства працюють зі Spray Craft</h2></div></div>
    <div class="why">
      <div class="why-i rv"><b>01</b><h3>Фокус на полі, а не на продажах</h3><p>Ми не продаємо дрони й не навчаємо пілотів. Уся команда працює на якість обробки вашого поля.</p></div>
      <div class="why-i rv"><b>02</b><h3>Диференційне внесення</h3><p>Норма за картою-завданням: більше добрив там, де бракує, менше там, де все гаразд. Економія добрив 15–30% за сезон.</p></div>
      <div class="why-i rv"><b>03</b><h3>Поруч з вашими полями</h3><p>Базуємося на Чернігівщині й виїжджаємо мобільною бригадою зі своєю технікою просто до вашого поля.</p></div>
      <div class="why-i rv"><b>04</b><h3>Свій сервіс</h3><p>Ремонтуємо власні дрони самі, тож поломка в сезон не зриває ваші строки.</p></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="sources rv">
      <h3>Джерела та застереження</h3>
      <p>Дані про Agroflot — з <a href="https://agroflot.com/" target="_blank" rel="noopener nofollow">agroflot.com</a>, про Agronix — з <a href="https://agronix.ua/" target="_blank" rel="noopener nofollow">agronix.ua</a>, станом на 7 грудня 2026 року. Показники наведено так, як їх публікують самі компанії, без незалежної перевірки. Назви Agroflot, Agronix, DJI та Agras належать їхнім власникам. Якщо дані змінилися, напишіть нам — оновимо таблицю.</p>
    </div>
  </div>
</section>

""" + lead("Порівняйте на своєму полі", "Залиште телефон — порахуємо вартість обробки для вашої культури та площі, і ви зможете порівняти пропозиції.", "Порівняння", "Отримати розрахунок")
    + "\n</main>\n\n" + footer() + tail())


PAGES["cart.html"] = (head("Кошик — Spray Craft", "Оформлення замовлення в магазині Spray Craft.")
    + header("shop", "#foot") + '''

<main>
<section class="phero slim">
  <div class="wrap">
    <nav class="crumbs" aria-label="Навігація"><a href="index.html">Головна</a><span>/</span><a href="catalog.html">Магазин</a><span>/</span><span aria-current="page">Кошик</span></nav>
    <h1 style="font-size:clamp(36px,5.4vw,68px);margin-top:16px">Оформлення замовлення</h1>
  </div>
</section>

<section class="sec" style="padding-top:32px">
  <div class="wrap checkout" id="checkout">
    <div>
      <div class="cart-head"><h2>Ваш кошик</h2><button class="link-btn" id="clear">Очистити</button></div>
      <div id="cart-list" class="cart-list"></div>
      <div class="cart-empty" id="cart-empty" hidden>
        <h3>Кошик порожній</h3>
        <p>Додайте товари з магазину, і вони з’являться тут.</p>
        <a class="btn" href="catalog.html">До магазину</a>
      </div>
    </div>
    <form class="order side-card" id="order">
      <h3>Дані для доставки</h3>
      <label>ПІБ<input name="name" autocomplete="name" required></label>
      <div class="row2">
        <label>Телефон<input name="phone" type="tel" autocomplete="tel" required pattern="[\\d\\s()+\\-]{9,}" placeholder="+380"></label>
        <label>Ел. пошта<input name="email" type="email" autocomplete="email"></label>
      </div>
      <label>Місто<input name="city" id="city" list="city-list" autocomplete="off" required placeholder="Почніть вводити назву"><datalist id="city-list"></datalist></label>
      <label>Відділення або поштомат Нової пошти<input name="branch" id="branch" list="branch-list" autocomplete="off" required placeholder="Номер або адреса"><datalist id="branch-list"></datalist></label>
      <fieldset class="seg"><legend>Оплата</legend>
        <label><input type="radio" name="payment" value="Накладений платіж" checked><span>Накладений платіж</span></label>
        <label><input type="radio" name="payment" value="Безготівковий розрахунок"><span>Безготівкова</span></label>
      </fieldset>
      <label>Коментар<textarea name="comment" rows="3"></textarea></label>
      <div class="total"><span>До сплати</span><b id="total">0 грн</b></div>
      <button class="btn" type="submit" style="justify-content:center">Оформити замовлення</button>
      <small>Менеджер зателефонує для підтвердження замовлення.</small>
    </form>
    <div class="order-ok side-card" id="order-ok" hidden>
      <h3>Дякуємо за замовлення!</h3>
      <p>Ми зв’яжемося з вами найближчим часом, щоб підтвердити деталі.</p>
      <a class="btn" href="catalog.html">Повернутися в магазин</a>
    </div>
  </div>
</section>
</main>

''' + footer() + tail('\n<script src="js/cart.js"></script>'))


def main():
    for name, html in PAGES.items():
        (ROOT / name).write_text(html.replace("__PAGE__", name), encoding="utf-8")
        print("wrote", name)
    # index.html: оновлюємо спільні частини
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    s = re.sub(r'(?s)<header class="top".*?</header>', lambda m: header(), s, count=1)
    s = re.sub(r'(?s)<section id="contacts">.*?</section>', lambda m: lead(), s, count=1)
    s = re.sub(r'(?s)<footer[^>]*>.*?</footer>\s*<div class="callbar">.*?</div>', lambda m: footer(), s, count=1)
    p.write_text(s.replace("__PAGE__", "index.html"), encoding="utf-8")
    print("updated index.html")


if __name__ == "__main__":
    main()
