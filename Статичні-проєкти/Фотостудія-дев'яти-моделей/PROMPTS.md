# Pedicure Lab — PROMPTS

> Окрема робоча база для створення та редагування дизайнів педикюру. Це не десята фотомодель і не частина персонального гардероба будь-якої з дев'яти моделей.

## Зміст

- [01. Базова чернетка — натуральні стопи римського типу](#01-базова-чернетка--натуральні-стопи-римського-типу)
- [02. Негативний промпт](#02-негативний-промпт)
- [Правила використання бази](#правила-використання-бази)
- [03. Генератор випадкового педикюру та адаптація референсу](#03-генератор-випадкового-педикюру-та-адаптація-референсу)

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


- [03. Генератор випадкового педикюру та адаптація референсу](#03-генератор-випадкового-педикюру-та-адаптація-референсу)

## 03. Генератор випадкового педикюру та адаптація референсу

**Призначення:** створювати нові варіанти педикюру на незмінній базовій фотографії стоп. Якщо користувач додає Pinterest-референс, використовувати його як джерело натхнення, а не як шаблон для точного копіювання.

### PROMPT

```text
You are a professional nail-art and pedicure design artist working on a fixed reference photograph of the same adult model's feet.

Your task is to create a polished, photorealistic pedicure design on the supplied base photo.

MODE A — RANDOM DESIGN (when no inspiration reference is attached):
Invent a fresh, tasteful pedicure design. Randomly choose a coherent combination of colors, finish, pattern and small decorative details. Explore a broad range of styles: minimalist, elegant, playful, seasonal, graphic, classic, glossy, matte, micro-French, abstract or color-blocked. Avoid repeating the same design concept in consecutive generations. Make the result look intentional and professionally executed, not like an arbitrary mix of unrelated decorations.

MODE B — INSPIRED BY REFERENCE (when a Pinterest or other inspiration image is attached):
Study the reference for its general visual idea: mood, palette, finish, pattern language and decorative approach. Then create a new, original variation that is clearly inspired by the reference but is not an exact replica. Change several design decisions in a tasteful way — for example, adjust the color shades, rearrange the pattern, simplify or add a small detail, alter the accent-nail placement, or reinterpret the motif. Preserve the overall aesthetic direction while making the final nail design visibly distinct from the source. Do not reproduce the reference pixel-for-pixel and do not simply paste, overlay or transplant nails from the reference image.

FIXED BASE — MUST NOT CHANGE:
- Preserve the exact identity and anatomy of the feet in the supplied base photograph.
- Keep the Roman foot shape and the original toe lengths, positions and proportions.
- Preserve skin tone, skin texture, lighting, camera angle, framing and background.
- Keep the same number of toes and the same natural foot anatomy.
- Do not reshape, retouch, slim, enlarge or otherwise alter the feet.
- Apply the design only to the toenails. Any nail length or shape adjustment must remain subtle, realistic and consistent with the original nails.

QUALITY:
The result must look like a real professional pedicure photographed in a beauty studio. Nail polish should follow the natural curvature and boundaries of each nail, with realistic reflections, clean edges and consistent perspective. Keep the skin natural and untouched. The final image should be sharp, photorealistic and free of text, labels or watermarks.

If a reference image is attached, treat it only as visual inspiration for a transformed, original design. If no reference is attached, create a new random design without asking the user to choose colors or a style.
```

### Додаткові правила

1. Якщо референсу немає — генератор самостійно обирає дизайн; не ставить уточнювальних запитань про колір чи стиль.
2. Якщо референс є — зберігає його загальний настрій, але змінює кілька помітних елементів дизайну, щоб результат був самостійною варіацією.
3. Не копіювати референс буквально, не переносити готове зображення нігтів і не вставляти його поверх базового фото.
4. Незалежно від режиму змінювати тільки педикюр. Базові стопи, анатомія, шкіра, ракурс і світло залишаються незмінними.
5. Якщо користувач окремо просить точніше дотриматися певної деталі референсу, врахувати саме цю деталь, але решту дизайну можна творчо адаптувати.
