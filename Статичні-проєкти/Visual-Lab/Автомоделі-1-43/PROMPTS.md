## Зміст

- [PROMPT 1 — Empty Black Background / White Spotlight](#prompt-1--empty-black-background--white-spotlight)
- [PROMPT 2 — Insert Reference Car into Black Background / White Spotlight Scene](#prompt-2--insert-reference-car-into-black-background--white-spotlight-scene)
- [Загальні правила застосування](#загальні-правила-застосування)
- [Актуальний логотип марки автомобіля](#актуальний-логотип-марки-автомобіля--уточнення-2026-12-23)

# Універсальні промпти — автомоделі 1:43

Затверджений єдиний формат презентації колекції: чорний фон і білий спрямований spotlight. Білий/світлий фон та пластиковий подіум на нейтральному столі більше не використовуються.

## Як працює система

1. Спочатку згенерувати порожній референс сцени за PROMPT 1.
2. Зберегти затверджене зображення як незмінний scene reference.
3. Для кожного нового автомобіля використовувати пару: фото реального авто + порожній scene reference + PROMPT 2.
4. Не змінювати платформу, фон, композицію та освітлення під час підстановки іншої машини. Змінюється тільки автомобіль.

Усі фінальні зображення мають показувати фізично правдоподібну колекційну модель масштабу 1:43, а не повнорозмірний автомобіль. Модель займає значну частину макрокадру, але повністю залишається в кадрі разом із платформою. Обов’язкові читабельна назва автомобіля з перевіреними роками виробництва та справжній актуальний офіційний логотип марки у верхньому лівому куті.

---

## PROMPT 1 — Empty Black Background / White Spotlight

**Призначення:** створити другий порожній референс — чорна студія з білим спрямованим світлом. Автомобіля в кадрі ще немає.

**Prompt (English):**

```text
Create a premium, photorealistic studio product-photography scene designed for a 1:43 scale collectible model car. The scene must be completely empty: no car, no miniature vehicle, no people, no hands, no packaging, no tools, no labels, no logos, and no text. Keep the upper-left corner clear and reserved for the authentic current logo of the vehicle manufacturer; do not generate a logo in this empty reference.

At the center of the composition, place one simple, low-profile rectangular display platform with a refined matte-black finish. It should have subtly rounded edges, realistic molded-plastic material, believable thickness, and a perfectly flat, unobstructed top surface sized for a 1:43 scale model car. The platform must be clearly visible against the background, with a subtle edge highlight and realistic contact shadow.

Use a deep, seamless pure-black studio background with no visible room, walls, horizon, furniture, or extra objects. Illuminate the empty platform area with one clean, controlled white spotlight from above and slightly in front, creating a bright, elegant pool of light while allowing the surrounding background to remain deep black. Add only restrained fill and subtle rim separation; avoid colored lighting, haze, smoke, theatrical beams, or blown-out highlights.

Camera at a slightly elevated front three-quarter macro product-photography angle from the DRIVER'S SIDE of the vehicle. This is the permanent driver-side presentation: when a car is later inserted, its driver-side flank must face the camera. Arrange the empty platform footprint and composition to support that driver-side view, with the platform fully visible beneath the future car; do not design a passenger-side presentation. Keep the platform fully visible and surrounded by generous black negative space. Reserve a clean caption area for the vehicle identification title to be added during the car-insertion step. Keep a distinct, unobstructed area in the upper-left corner for the vehicle manufacturer's current official logo, which will be added only during the car-insertion step. Do not invent a collection logo. No text or logo should be generated in this empty-scene reference.

The result should look like a luxury miniature-car display set, not a full-size automotive photoshoot. No vehicle of any kind.
```

**Незмінні елементи референсу:** чорний фон, платформа, ракурс камери, кадрування та напрямок/характер білого світла. Верхня зона залишається порожньою — логотип не генерувати.

---

---

## PROMPT 2 — Insert Reference Car into Black Background / White Spotlight Scene

**Призначення:** використати фото конкретного автомобіля та затверджений порожній чорний референс із промпта 1. Перенести авто на платформу, зберігши чорний фон і spotlight.

**Prompt (English):**

```text
Use the supplied real-car photograph as the sole identity reference for the vehicle, and use the supplied empty black-background spotlight scene as the exact composition, platform, and lighting reference.

Create a highly realistic 1:43 scale collectible die-cast model of the exact car shown in the vehicle photograph. Preserve its recognizable identity with maximum fidelity: same make and model, generation, body style, overall proportions, body color, visible trim, grille design, headlights, taillights, windows, mirrors, bumpers, wheel design, tires, and all distinctive details that are actually visible in the source photograph. Do not redesign, modernize, simplify, or substitute the vehicle with a similar-looking model. Do not invent details that cannot be established from the reference.

The result must unmistakably read as a physical 1:43 miniature model, not a full-size car. Show believable miniature-scale construction: realistic die-cast body finish, subtly scaled-down details, appropriate model-part thickness, fine panel lines, miniature glazing, correctly scaled wheels and tires, and physically plausible tiny components.

Present the miniature from the DRIVER'S SIDE. The camera must show the vehicle's actual driver-side flank, using a front three-quarter view from the driver's side. Place the miniature car naturally and securely on the exact display platform from the empty scene reference, with the platform positioned beneath and supporting the car from this driver-side presentation. Do not use the passenger side as the main visible side. Determine the driver side from the supplied vehicle reference; never mirror or flip the car, steering wheel, or asymmetric details. Preserve the scene reference precisely: same deep pure-black background, same platform geometry and position, same camera angle, perspective, framing, and same clean white spotlight direction and intensity. Adapt highlights and shadows only as needed for the car to sit convincingly inside the existing light. The model must be clearly readable against the black background, with controlled white highlights, realistic reflections, and a natural contact shadow on the platform.

Only add the car. Do not alter, replace, move, resize, or redesign the platform, background, camera composition, or lighting setup. Do not add watermarks, invented branding, packaging, people, hands, or extra props. Add the vehicle manufacturer's authentic current official logo in the upper-left corner of the final image, using the supplied official logo reference where available. It must be the real current brand mark, reproduced accurately without redesign, approximation, distortion, or substitution. Keep it separate from the vehicle itself and visually restrained. If an authoritative logo reference is unavailable, do not fabricate it; request the correct logo asset. Keep the entire miniature car and the full platform within the frame.

Add a clean, refined, highly legible vehicle identification title as part of the final image. The exact full vehicle name must appear in quotation marks, including all distinguishing details for this specific exhibit (make, model, generation, body style/version, and verified production period where applicable). Insert this exact supplied string: [EXACT FULL VEHICLE NAME IN QUOTATION MARKS]. Reproduce it verbatim, including both quotation marks; do not abbreviate, paraphrase, translate, omit distinguishing details, or invent wording. The title must contain these information fields: [MAKE] [MODEL / NAME] and [PRODUCTION START YEAR]–[PRODUCTION END YEAR]. Use the verified production years for the exact model/generation shown, not the year of the photographed individual car and not an assumed model-year range. If production is still ongoing, use [START YEAR]–present. If the exact production period cannot be verified, do not guess; leave the year field out and request confirmation. Use restrained premium typography, accurate spelling, clean kerning, and strong legibility. Place the title in the reserved caption area without covering or touching the miniature car. Do not add a miniature manufacturer brand, invented badge, slogan, or collection logo.

The final image must be a macro product photograph: the 1:43 miniature should occupy a substantial part of the frame and show crisp, convincing miniature details, while the entire car remains visible from bumper to bumper, including all wheels. Preserve the full display podium/platform in frame. This is a macro close-up of a miniature collectible, not a cropped detail shot and not a full-size vehicle.
```

---



## Точний напис повної назви автомобіля — обов'язково

- На фінальному зображенні назва автомобіля має бути подана **повністю та в лапках**. Лапки обов'язково мають бути видимими як частина напису.
- Перед генерацією підставити точну назву конкретного експоната замість плейсхолдера: [EXACT FULL VEHICLE NAME IN QUOTATION MARKS].
- Приклад формату: "Škoda Octavia III Combi дорестайлінг (2012–2017)".
- Не скорочувати назву до самої марки й моделі. Не пропускати покоління, кузов, версію чи інше уточнення, яке відрізняє цей експонат від інших.
- Відтворити на зображенні наданий рядок дослівно, з правильними літерами, діакритикою, цифрами, дефісами та лапками. Не перекладати, не перефразовувати й не вигадувати назву.
- Якщо точний рядок не надано або його складники не підтверджені, запросити уточнення замість самостійного вгадування.

## Загальні правила застосування

- У PROMPT 2 фото реального автомобіля відповідає тільки за ідентичність авто та визначення його справжньої водійської сторони; порожній чорний scene reference відповідає за сцену, платформу, світло та композицію.
- **Обов'язковий ракурс — сторона водія:** усі автомобілі показувати з боку водія, базово під переднім три чверті. Водійський бік кузова має бути звернений до камери. Пасажирський бік не використовувати як основний.
- Платформа має бути під автомобілем і підтримувати його в композиції з боку водія; не зміщувати її так, щоб головним став пасажирський бік. Повна платформа й автомобіль мають залишатися в кадрі.
- Не віддзеркалювати автомобіль заради потрібного ракурсу: зберігати правильне розташування керма та всіх асиметричних деталей. Якщо водійську сторону неможливо визначити за референсом, запросити додаткове фото.
- Якщо інструмент підтримує кілька image references, явно призначати ролі: **Vehicle Identity Reference** та **Scene/Layout Reference**.
- Не дозволяти моделі перетворювати платформу на дорогу, підлогу чи автомобільний стенд іншої форми.
- Фінальне зображення — макрокадр: машина займає значну частину кадру, дрібні деталі чіткі, але весь автомобіль від бампера до бампера та вся платформа залишаються в кадрі.
- На кожному фінальному зображенні обов’язково додавати читабельну назву: марка, модель/назва, роки початку й завершення виробництва відповідної моделі/генерації. Роки мають бути перевіреними; не підміняти їх роком випуску конкретного екземпляра або модельним роком.
- Якщо виробництво триває, використовувати формат «рік початку–дотепер». Якщо період виробництва точно не встановлено, не вигадувати роки — запросити уточнення.
- У верхньому лівому куті кожного фінального зображення обов’язково розміщувати справжній актуальний офіційний логотип марки автомобіля. Використовувати саме чинний фірмовий знак виробника на момент створення зображення, а не емблему конкретного року автомобіля, якщо вони відрізняються.
- Логотип має бути точним, без перемальовування, спотворення чи вигадування; за можливості подавати офіційний логотип окремим image reference або додавати його контрольованим compositing. Якщо достовірного файла логотипа немає, не вигадувати — запросити референс.
- Логотип марки — окремий елемент оформлення у верхньому лівому куті; він не замінює і не змінює емблеми на самій мініатюрі, які відтворюються за фото автомобіля.
- Логотип колекції не додавати.
- Після затвердження порожнього чорного референсу не змінювати його між автомобілями. Це постійний шаблон сцени.


## Обов'язковий ракурс — сторона водія (2026-12-24)

Це правило застосовується до обох базових промптів і всіх майбутніх автомобілів:
- Постійний презентаційний бік — **сторона водія**, не пасажира.
- Базовий ракурс — передній три чверті з боку водія; водійський бік кузова має бути чітко видимим.
- Порожня сцена PROMPT 1 має бути побудована під цей ракурс, а платформа — розташована й зорієнтована для автомобіля, який буде показаний з боку водія.
- У PROMPT 2 платформа залишається під автомобілем і підтримує його в цій композиції; камера не переходить на пасажирський бік.
- Визначати водійську сторону за референсом конкретного автомобіля. Не віддзеркалювати фото, кермо чи асиметричні елементи. Для автомобілів із правим або лівим кермом орієнтуватися на фактичне розташування керма.
- Якщо водійську сторону не можна впевнено встановити, запросити фото з потрібного боку замість здогадок.
