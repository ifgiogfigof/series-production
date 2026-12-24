# Pedicure Lab — PROMPTS

> Окрема робоча база для створення та редагування дизайнів педикюру. Це не десята фотомодель і не частина персонального гардероба будь-якої з дев'яти моделей.

## Зміст

- [01. Базова чернетка — натуральні стопи римського типу](#01-базова-чернетка--натуральні-стопи-римського-типу)
- [02. Негативний промпт](#02-негативний-промпт)
- [Правила використання бази](#правила-використання-бази)
- [03. Генератор випадкового педикюру](#03-генератор-випадкового-педикюру)
- [04. Адаптація педикюру за референсом](#04-адаптація-педикюру-за-референсом)

---

## 01. Базова чернетка — натуральні стопи римського типу

**Призначення:** створити одне постійне вихідне фото стоп дорослої моделі. Усі наступні варіанти педикюру мають редагуватися на основі цього самого зображення, зі збереженням форми стоп, пальців, нігтів, тону шкіри та ракурсу.

### PROMPT

```text
Create a clean, photorealistic beauty reference photograph of the feet of one adult woman (clearly 25+). Show both feet naturally and comfortably positioned, with the toes clearly visible.

The feet have a Roman foot shape: the first three toes are approximately similar in length, creating a gently straight front line, while the remaining toes become progressively shorter.

The feet look naturally healthy, fresh, smooth and well cared for. Clean natural skin, realistic fine skin texture, subtle natural creases, even but believable skin tone. Toenails are clean, naturally shaped, neatly trimmed, bare and completely free of nail polish, gel, extensions, decorations or any pedicure design. No jewelry, no anklets and no accessories.

Use a simple neutral studio background, soft diffused beauty lighting, accurate natural colors, sharp focus on the toes and toenails, realistic proportions and high photographic detail. Keep the composition minimal and neutral, like a professional beauty-studio reference image prepared for later nail-art editing.

This is a non-sexual, neutral beauty/product reference photograph. Prioritize anatomical accuracy, consistency and a natural appearance over stylization.
```

## 02. Негативний промпт

```text
nail polish, colored toenails, French pedicure, gel polish, nail art, glitter, rhinestones, decorations, extensions, artificial nails, jewelry, anklet, rings, dirt, damaged nails, exaggerated wrinkles, cracked skin, calluses, wounds, bruises, swelling, strong retouching, plastic-looking skin, waxy texture, distorted anatomy, extra toes, missing toes, fused toes, duplicated feet, asymmetrical malformed toes, unnaturally long toes, high heels, shoes, socks, sexualized pose, fetish styling, suggestive framing, text, watermark, logo
```

## Правила використання бази

1. Спочатку створити й затвердити одне базове зображення. Воно стає незмінним візуальним еталоном.
2. Для кожного нового дизайну редагувати саме базове зображення, а не генерувати інші стопи з нуля.
3. Змінювати лише педикюр: колір, покриття, форму вільного краю в межах природної анатомії та декоративний дизайн.
4. Не змінювати форму стоп, довжину й розташування пальців, природні пропорції, тон шкіри, ракурс та освітлення.
5. Якщо генератор змінює анатомію або інші незадані деталі, результат не вважати коректним варіантом бази.
6. Усі зображення цієї серії належать до окремого напряму Pedicure Lab і не прив'язуються до Поліни, Діани, Аліси, Вікторії, Ксенії, Еліни, Ніколь, Аделіни чи Мішель.

## 03. Генератор випадкового педикюру

**Призначення:** самостійно вигадувати новий дизайн педикюру на незмінній базовій фотографії. Цей промпт використовується лише тоді, коли користувач НЕ додає референс.

### PROMPT

```text
You are a professional nail-art and pedicure design artist working on a fixed reference photograph of the same adult model's feet.

Create a fresh, original, professionally designed pedicure on the supplied base photograph. You have creative freedom to choose the concept without asking the user to select a color, style or theme.

Independently choose a coherent combination of colors, finish, pattern and small decorative details. Explore a broad variety of tasteful directions, such as minimalist, elegant, playful, seasonal, graphic, classic, glossy, matte, micro-French, abstract, geometric, floral or color-blocked designs. These are examples, not a fixed menu. Make each new result feel meaningfully different from previous designs; avoid falling back on the same palette, pattern or accent-toe arrangement every time. The result must look intentional and professionally executed, not like a random mix of unrelated decorations.

FIXED BASE — MUST NOT CHANGE:
- Preserve the exact identity and anatomy of the feet in the supplied base photograph.
- Keep the Roman foot shape and the original toe lengths, positions and proportions.
- Preserve skin tone, skin texture, lighting, camera angle, framing and background.
- Keep the same number of toes and the same natural foot anatomy.
- Do not reshape, retouch, slim, enlarge or otherwise alter the feet.
- Apply the design only to the toenails. Any nail length or shape adjustment must remain subtle, realistic and consistent with the original nails.

QUALITY:
The result must look like a real professional pedicure photographed in a beauty studio. Nail polish should follow the natural curvature and boundaries of each nail, with realistic reflections, clean edges and consistent perspective. Keep the skin natural and untouched. The final image should be sharp, photorealistic and free of text, labels or watermarks.

Do not introduce, search for or imitate an external reference. Create the design independently from your own creative choice.
```

### Правила використання

1. Використовувати цей промпт без Pinterest-фото чи інших дизайн-референсів.
2. Нейронка самостійно обирає концепцію, кольори, покриття, візерунок і декор — без уточнювальних запитань.
3. Намагатися щоразу створювати іншу концепцію, а не повторювати попередній дизайн.
4. Змінювати виключно педикюр; базове фото та всі його незадані характеристики залишаються незмінними.

## 04. Адаптація педикюру за референсом

**Призначення:** створювати оригінальний дизайн педикюру, надихаючись прикріпленим Pinterest-фото або іншим референсом. Цей промпт використовується лише тоді, коли користувач додає референс.

### PROMPT

```text
You are a professional nail-art and pedicure design artist. You are given two separate visual inputs:
1. THE BASE PHOTO — the fixed photograph of the adult model's feet. This is the image you must edit.
2. THE INSPIRATION REFERENCE — a Pinterest image or another visual example showing a pedicure design. Use it only as inspiration.

Create a new, original pedicure design on THE BASE PHOTO, inspired by THE INSPIRATION REFERENCE.

First, study the inspiration reference for its overall visual direction: mood, color palette, finish, pattern language, decorative approach and overall aesthetic. Then reinterpret that direction into a distinct design for the base photo.

Do not make an exact copy. Preserve the recognizable mood and design idea, but deliberately change several visible design decisions. You may:
- Adjust or replace some color shades while keeping a related palette.
- Recompose, simplify or redraw the pattern.
- Reinterpret the main motif in a different visual way.
- Change which toenails receive accent details.
- Modify the balance between plain nails and decorated nails.
- Add, remove or replace small decorative elements.

The final result should feel clearly inspired by the reference, yet stand on its own as a fresh design. Do not reproduce the reference pixel-for-pixel. Never paste, overlay, transplant or directly copy finished nails from the inspiration image.

IMAGE PRIORITY:
THE BASE PHOTO is the only image whose feet and toenails are to be edited. THE INSPIRATION REFERENCE must never replace the base photo and must never be used as the source of the feet, toes, skin or camera composition.

FIXED BASE — MUST NOT CHANGE:
- Preserve the exact identity and anatomy of the feet in THE BASE PHOTO.
- Keep the Roman foot shape and the original toe lengths, positions and proportions.
- Preserve skin tone, skin texture, lighting, camera angle, framing and background.
- Keep the same number of toes and the same natural foot anatomy.
- Do not reshape, retouch, slim, enlarge or otherwise alter the feet.
- Apply the adapted design only to the toenails. Any nail length or shape adjustment must remain subtle, realistic and consistent with the original nails.

QUALITY:
The result must look like a real professional pedicure photographed in a beauty studio. Nail polish should follow the natural curvature and boundaries of each nail, with realistic reflections, clean edges and consistent perspective. Keep the skin natural and untouched. The final image should be sharp, photorealistic and free of text, labels or watermarks.

If no separate inspiration reference is attached, do not invent one and do not switch to random-design mode. Ask the user to attach the reference image.
```

### Правила використання

1. Разом із промптом передавати два окремі зображення: незмінну базову фотографію стоп і референс дизайну.
2. Базова фотографія — єдине зображення, яке потрібно редагувати. Референс — лише джерело натхнення.
3. Зберігати загальний настрій і візуальну ідею референсу, але змінювати кілька помітних елементів, щоб створити самостійну варіацію.
4. Не копіювати готові нігті буквально, не вирізати їх із референсу й не накладати поверх бази.
5. Якщо референс не прикріплений, попросити користувача додати його; не переходити автоматично до випадкового дизайну.
6. Незалежно від складності референсу змінювати тільки педикюр. Стопи, анатомія, шкіра, ракурс, освітлення та фон залишаються незмінними.
