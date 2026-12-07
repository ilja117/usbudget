# Spray Craft — редизайн сайту

Сторінки: `index.html`, `entering.html` (ЗЗР), `desiccation.html`, `trichograms.html`,
`rare-fertilizers.html`, `our-service.html`, `catalog.html` (магазин), `cart.html` (кошик).
Імена файлів збігаються зі старим сайтом, тож посилання і SEO не зламаються.

- `css/site.css`, `js/site.js` — спільні стилі й скрипт. У `js/site.js` вкажіть `FORM_ENDPOINT`,
  щоб заявки й замовлення йшли на ваш сервер (без нього відкривається лист на spraycraft6@gmail.com).
- `js/catalog.js` — товари з тієї ж бази Appwrite, що й на старому сайті.
- `js/cart.js` — кошик (сумісний зі старим `localStorage["cart"]`). Для підказок міст і відділень
  Нової пошти впишіть ключ у `NP_API_KEY`.
- `tools/gen.py` — генерує внутрішні сторінки зі спільних шапки/футера/форми. Правите тексти там,
  потім `python3 tools/gen.py`.
- `tools/preview.py` — збирає в `preview/` автономні копії з вбудованими фото (для перегляду/пересилання).
  На хостинг викладайте файли з кореня, не `preview/`.

Фото `img/stock-*.webp` — з Wikimedia Commons, ліцензія CC0 (DJI Agras T50 — автор Blervis;
мобільна платформа — Wikideas1). Решта фото — з вашого сайту.
