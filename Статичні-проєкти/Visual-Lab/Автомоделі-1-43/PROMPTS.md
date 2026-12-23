# Універсальні промпти — автомоделі 1:43

Цей файл містить чотири базові промпти для стабільної презентації колекційних моделей масштабу 1:43.

## Як працює система

1. Спочатку згенерувати порожній референс сцени за промптом 1 або 2.
2. Зберегти затверджене зображення як незмінний scene reference.
3. Для кожного нового автомобіля використовувати відповідну пару: фото реального авто + порожній scene reference + промпт 3 або 4.
4. Не змінювати платформу, стіл, фон, композицію та світло під час підстановки іншої машини. Змінюється тільки автомобіль.

У всіх випадках ціль — фізично правдоподібна колекційна модель у масштабі 1:43, а не повнорозмірний автомобіль. Фінальні зображення з автомобілем мають бути макрокадрами предметної фотографії: модель велика й детально читається, але повністю залишається в кадрі. На кожному фінальному зображенні обов’язково є текстова назва автомобіля: марка, модель/назва, рік початку виробництва та рік завершення виробництва.

---

## PROMPT 1 — Empty Plastic Display Podium / Tabletop

**Призначення:** створити базовий порожній референс для формату з пластиковим подіумом. Автомобіля в кадрі ще немає.

**Prompt (English):**

Create a premium, photorealistic product-photography scene for displaying a 1:43 scale collectible die-cast model car. The scene must be completely empty: no car, no miniature vehicle, no people, no hands, no packaging, no tools, no labels, no logos, and no text. Keep the upper-left corner clear and reserved for the authentic current logo of the vehicle manufacturer; do not generate a logo in this empty reference.

Place one simple, elegant, low-profile rectangular display podium at the center of a clean tabletop. The podium is made of realistic matte black molded plastic, with subtly rounded edges, a restrained thin profile, and a flat upper surface large enough to hold a 1:43 scale model car. The podium must be fully visible and physically plausible, with believable thickness and contact shadows.

The tabletop is a refined neutral warm light-gray studio surface with a very subtle fine texture. Use a seamless, softly graduated warm-gray background with no visible horizon clutter and no additional objects. Camera at a slightly elevated front three-quarter macro product-photography angle, with enough negative space around the empty podium. Soft, broad studio key light, gentle fill, natural contact shadows, realistic material response, crisp focus, premium catalog photography.

Keep the podium centered and leave clear space above it. The empty upper surface must remain unobstructed and clearly visible so a miniature car can be added later. Reserve a clean caption area for the vehicle identification title to be added later. Also reserve a distinct, unobstructed area in the upper-left corner for the vehicle manufacturer's current official logo, to be added only during the car-insertion step. No vehicle of any kind.

**Незмінні елементи референсу:** стіл, фон, подіум, ракурс камери, кадрування та схема освітлення.

---

## PROMPT 2 — Empty Black Background / White Spotlight

**Призначення:** створити другий порожній референс — чорна студія з білим спрямованим світлом. Автомобіля в кадрі ще немає.

**Prompt (English):**

Create a premium, photorealistic studio product-photography scene designed for a 1:43 scale collectible model car. The scene must be completely empty: no car, no miniature vehicle, no people, no hands, no packaging, no tools, no labels, no logos, and no text. Keep the upper-left corner clear and reserved for the authentic current logo of the vehicle manufacturer; do not generate a logo in this empty reference.

At the center of the composition, place one simple, low-profile rectangular display platform with a refined matte-black finish. It should have subtly rounded edges, realistic molded-plastic material, believable thickness, and a perfectly flat, unobstructed top surface sized for a 1:43 scale model car. The platform must be clearly visible against the background, with a subtle edge highlight and realistic contact shadow.

Use a deep, seamless pure-black studio background with no visible room, walls, horizon, furniture, or extra objects. Illuminate the empty platform area with one clean, controlled white spotlight from above and slightly in front, creating a bright, elegant pool of light while allowing the surrounding background to remain deep black. Add only restrained fill and subtle rim separation; avoid colored lighting, haze, smoke, theatrical beams, or blown-out highlights.

Camera at a slightly elevated front three-quarter macro product-photography angle. Keep the platform centered, fully visible, and surrounded by generous black negative space. Reserve a clean caption area for the vehicle identification title to be added during the car-insertion step. Keep a distinct, unobstructed area in the upper-left corner for the vehicle manufacturer's current official logo, which will be added only during the car-insertion step. Do not invent a collection logo. No text or logo should be generated in this empty-scene reference.

The result should look like a luxury miniature-car display set, not a full-size automotive photoshoot. No vehicle of any kind.

**Незмінні елементи референсу:** чорний фон, платформа, ракурс камери, кадрування та напрямок/характер білого світла. Верхня зона залишається порожньою — логотип не генерувати.

---

## PROMPT 3 — Insert Reference Car into Plastic Display Podium Scene

**Призначення:** використати фото конкретного автомобіля та затверджений порожній референс із промпта 1. Перенести авто на подіум, зберігши сцену.

**Prompt (English):**

Use the supplied real-car photograph as the sole identity reference for the vehicle, and use the supplied empty tabletop display-scene image as the exact composition and environment reference.

Create a highly realistic 1:43 scale collectible die-cast model of the exact car shown in the vehicle photograph. Preserve its recognizable identity with maximum fidelity: same make and model, generation, body style, overall proportions, body color, visible trim, grille design, headlights, taillights, windows, mirrors, bumpers, wheel design, tires, and all distinctive details that are actually visible in the source photograph. Do not redesign, modernize, simplify, or substitute the vehicle with a similar-looking model. Do not invent details that cannot be established from the reference.

The result must unmistakably read as a physical 1:43 miniature model, not a full-size car. Show believable miniature-scale construction: realistic die-cast body finish, subtly scaled-down details, appropriate model-part thickness, fine panel lines, miniature glazing, correctly scaled wheels and tires, and physically plausible tiny components.

Place the miniature car naturally and securely on the exact empty display podium from the scene reference. Match the scene reference precisely: preserve the same tabletop, background, podium shape, podium position, camera angle, perspective, framing, depth of field, lighting direction, shadow softness, and overall color balance. The podium must remain visible around and beneath the model. The car must make realistic physical contact with the platform and cast a natural contact shadow.

Only add the car. Do not alter, replace, move, resize, or redesign the podium or any part of the environment. Do not add packaging, people, hands, extra props, watermarks, invented branding, or a collection logo. Add the vehicle manufacturer's authentic current official logo in the upper-left corner of the final image, using the supplied official logo reference where available. It must be the real current brand mark, reproduced accurately without redesign, approximation, distortion, or substitution. Keep it separate from the vehicle itself and visually restrained. If an authoritative logo reference is unavailable, do not fabricate it; request the correct logo asset. Keep the entire miniature car and the full podium within the frame.

Add a clean, refined, highly legible vehicle identification title as part of the final image. The title must contain these information fields: [MAKE] [MODEL / NAME] and [PRODUCTION START YEAR]–[PRODUCTION END YEAR]. Use the verified production years for the exact model/generation shown, not the year of the photographed individual car and not an assumed model-year range. If production is still ongoing, use [START YEAR]–present. If the exact production period cannot be verified, do not guess; leave the year field out and request confirmation. Use restrained premium typography, accurate spelling, clean kerning, and strong legibility. Place the title in the reserved caption area without covering or touching the miniature car. Do not add an invented miniature manufacturer brand, invented badge, slogan, or collection logo. The authentic current manufacturer logo in the upper-left corner is the only separate brand mark permitted.

The final image must be a macro product photograph: the 1:43 miniature should occupy a substantial part of the frame and show crisp, convincing miniature details, while the entire car remains visible from bumper to bumper, including all wheels. Preserve the full display podium/platform in frame. This is a macro close-up of a miniature collectible, not a cropped detail shot and not a full-size vehicle.

---

## PROMPT 4 — Insert Reference Car into Black Background / White Spotlight Scene

**Призначення:** використати фото конкретного автомобіля та затверджений порожній чорний референс із промпта 2. Перенести авто на платформу, зберігши чорний фон і spotlight.

**Prompt (English):**

Use the supplied real-car photograph as the sole identity reference for the vehicle, and use the supplied empty black-background spotlight scene as the exact composition, platform, and lighting reference.

Create a highly realistic 1:43 scale collectible die-cast model of the exact car shown in the vehicle photograph. Preserve its recognizable identity with maximum fidelity: same make and model, generation, body style, overall proportions, body color, visible trim, grille design, headlights, taillights, windows, mirrors, bumpers, wheel design, tires, and all distinctive details that are actually visible in the source photograph. Do not redesign, modernize, simplify, or substitute the vehicle with a similar-looking model. Do not invent details that cannot be established from the reference.

The result must unmistakably read as a physical 1:43 miniature model, not a full-size car. Show believable miniature-scale construction: realistic die-cast body finish, subtly scaled-down details, appropriate model-part thickness, fine panel lines, miniature glazing, correctly scaled wheels and tires, and physically plausible tiny components.

Place the miniature car naturally and securely on the exact display platform from the empty scene reference. Preserve the scene reference precisely: same deep pure-black background, same platform geometry and position, same camera angle, perspective, framing, and same clean white spotlight direction and intensity. Adapt highlights and shadows only as needed for the car to sit convincingly inside the existing light. The model must be clearly readable against the black background, with controlled white highlights, realistic reflections, and a natural contact shadow on the platform.

Only add the car. Do not alter, replace, move, resize, or redesign the platform, background, camera composition, or lighting setup. Do not add watermarks, invented branding, packaging, people, hands, or extra props. Add the vehicle manufacturer's authentic current official logo in the upper-left corner of the final image, using the supplied official logo reference where available. It must be the real current brand mark, reproduced accurately without redesign, approximation, distortion, or substitution. Keep it separate from the vehicle itself and visually restrained. If an authoritative logo reference is unavailable, do not fabricate it; request the correct logo asset. Keep the entire miniature car and the full platform within the frame.

Add a clean, refined, highly legible vehicle identification title as part of the final image. The title must contain these information fields: [MAKE] [MODEL / NAME] and [PRODUCTION START YEAR]–[PRODUCTION END YEAR]. Use the verified production years for the exact model/generation shown, not the year of the photographed individual car and not an assumed model-year range. If production is still ongoing, use [START YEAR]–present. If the exact production period cannot be verified, do not guess; leave the year field out and request confirmation. Use restrained premium typography, accurate spelling, clean kerning, and strong legibility. Place the title in the reserved caption area without covering or touching the miniature car. Do not add a miniature manufacturer brand, invented badge, slogan, or collection logo.

The final image must be a macro product photograph: the 1:43 miniature should occupy a substantial part of the frame and show crisp, convincing miniature details, while the entire car remains visible from bumper to bumper, including all wheels. Preserve the full display podium/platform in frame. This is a macro close-up of a miniature collectible, not a cropped detail shot and not a full-size vehicle.

---

## Загальні правила застосування

- У промптах 3 і 4 фото реального автомобіля відповідає тільки за ідентичність авто; порожній scene reference відповідає за сцену та композицію.
- Якщо інструмент підтримує кілька image references, явно призначати ролі: **Vehicle Identity Reference** та **Scene/Layout Reference**.
- Не дозволяти моделі перетворювати платформу на дорогу, підлогу чи автомобільний стенд іншої форми.
- Фінальне зображення з автомобілем — макрокадр: машина займає значну частину кадру, дрібні деталі чіткі, але весь автомобіль від бампера до бампера та вся платформа/подіум залишаються в кадрі.
- На кожному фінальному зображенні обов’язково додавати читабельну назву: марка, модель/назва, роки початку й завершення виробництва відповідної моделі/покоління. Роки мають бути перевіреними; не підміняти їх роком випуску конкретного екземпляра або модельним роком.
- Якщо виробництво триває, використовувати формат «рік початку–дотепер». Якщо період виробництва точно не встановлено, не вигадувати роки — запросити уточнення.
- Назва має бути присутня в обох форматах — на подіумі та на чорному фоні — у зарезервованій зоні, не перекриваючи автомобіль.
- Якщо фото авто показує лише один ракурс, відтворювати лише видимі й обґрунтовані особливості; не вигадувати приховану сторону.
- У верхньому лівому куті кожного фінального зображення обов’язково розміщувати справжній актуальний офіційний логотип марки автомобіля. Використовувати саме чинний фірмовий знак виробника на момент створення зображення, а не емблему конкретного року автомобіля, якщо вони відрізняються. Логотип має бути точним, без перемальовування, спотворення чи вигадування; за можливості подавати офіційний логотип окремим image reference або додавати його контрольованим compositing. Якщо достовірного файла логотипа немає, не вигадувати — запросити референс. Логотип колекції не додавати.
- Після затвердження порожнього референсу не змінювати його між автомобілями. Це постійний шаблон сцени.


## Актуальний логотип марки автомобіля — уточнення 2026-12-23

- На кожному фінальному зображенні в обох форматах обов’язково розміщувати справжній актуальний офіційний логотип виробника автомобіля у верхньому лівому куті.
- Використовувати чинний фірмовий знак марки на момент створення зображення. Він може відрізнятися від емблеми, встановленої на конкретному автомобілі відповідного року.
- Логотип має бути точним і впізнаваним: не вигадувати, не стилізувати, не перемальовувати приблизно, не спотворювати та не замінювати текстовою назвою.
- Для надійного відтворення використовувати окремий офіційний logo reference або додавати справжній знак контрольованим compositing. Якщо достовірного файла немає, запросити його, а не генерувати фальшивий логотип.
- Логотип марки — окремий елемент оформлення у верхньому лівому куті; він не замінює і не змінює емблеми на самій мініатюрі, які відтворюються за фото автомобіля.
- Правило діє однаково для Plastic Display Podium і Black Background / White Spotlight. Порожні шаблони залишають верхній лівий кут вільним; логотип додається лише на етапі підстановки автомобіля.
- Логотип колекції не додавати.
