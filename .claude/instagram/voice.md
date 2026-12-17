# voice.md

Заполнено по трём рилсам автора (расшифровка речи и кадры, декабрь 2026).
Поля с `{{уточнить}}` по видео определить нельзя — их заполняет автор.

---

## ЯЗЫК КОНТЕНТА — ВАЖНО

- **Аудитория англоязычная, Австралия.** Сценарии, подписи, текст на экране,
  комментарии и директ пишем **на английском**, австралийское написание
  (metre, colour, fibreboard, grey) и местные слова: body corporate, strata,
  hybrid flooring, engineered timber.
- Общаться с автором (объяснения, разборы, вопросы) — по-русски.
- База хуков в `ig-reel` и проверки в `ig-human` настроены на русский язык.
  Хук из базы берём как **приём** и переписываем по-английски; оценки
  `hookscore.py` и `detect.py` для английского текста считаем ориентиром,
  а не истиной.

## Кто я

- **Имя:** {{уточнить}}
- **Ник:** {{уточнить}}
- **Чем занимаюсь, одним предложением:** продаём и укладываем полы
  (engineered timber, ламинат, hybrid, винил) — свой шоурум и бригада на
  объектах.
- **С кем говорю:** владельцы домов и квартир в Австралии, которые выбирают
  пол под ремонт или новостройку; плюс строители и девелоперы, для которых мы
  делаем объекты (в ролике упоминается проект для строительной компании).
  Квартирные покупатели упираются в акустические требования body corporate.
- **Что продаю:** покрытия и укладку под ключ — от квартиры до дома на
  200+ м² с ёлочкой, бордюрами и лестницами. Цены: {{уточнить}}

## Как я звучу

- **Три моих рилса (расшифровка, ошибки распознавания исправлены):**

  1. *Объект, ёлочка (88 с):* «Today we are in Camp Hill, we are doing the
     herringbone engineered timber flooring. It's around 210 square metres…
     We are doing the herringbone with the borders and we are separating the
     borders and the herringbone with the solid brass. As you can see here,
     like real solid brass… So customer is gonna get the real luxury look.
     …It's 2.2 metre by 220 millimetres width… We made sure that the subfloor
     is grinded, so it matches the thickness of the tile over there. So pretty
     much there is no height difference. Stay tuned, we will post the final
     project videos very, very soon.»
  2. *Hybrid vs laminate (59 с, шоурум):* «The difference between the hybrid
     and laminate. This is laminate and this is hybrid… Stone and plastic
     composite does not absorb the water, so they're considered as 100%
     waterproof, but when it comes to the laminate they are mostly water
     resistant, and there is a difference between waterproof and water
     resistant… Laminate might perform slightly better than the hybrid, just
     because they have, most of the time, aluminium oxide coating; hybrid is
     polyurethane coating… It's just the pros and cons for laminate and the
     hybrid.»
  3. *Vinyl vs hybrid (40 с, шоурум):* «If people want something durable and
     waterproof, they have two options: vinyl and hybrid flooring. Vinyl
     flooring will be more suitable for the houses where there is concrete and
     they don't have any acoustic requirements. And hybrid flooring will be
     more suitable for the apartments, when the body corporate have the very
     strict acoustic requirements. So if they go with the vinyl, they have to
     put extra acoustic underlay. It's gonna be extra cost. But when they go
     with the hybrid flooring, they don't have to do anything.»

- **В кадре я:** спокойно, по-деловому, как мастер, который объясняет
  клиенту в шоуруме. Без шуток и без «продающего» нажима. Много жестов:
  показываю рукой на образец, провожу ладонью по стыку.
- **Слова, которые я правда говорю:** «as you can see», «pretty much», «when it
  comes to…», «most of the time», «we made sure that…», «so…» в начале фразы,
  «gonna», «stay tuned», «the real luxury look», «pros and cons».
- **Слова, которые я никогда не скажу вслух:** маркетинговый пафос и
  ИИ-штампы: «elevate your space», «game-changer», «stunning transformation»,
  «unlock», «dream home», «you won't believe». Восклицаний почти нет.
- **На «ты» или на «вы» со зрителем:** в английском — нейтрально: чаще говорю
  о клиенте в третьем лице («customer decided…», «if people want…», «they
  have two options»), а не «you». Можно добавлять прямое «you», но мягко.
- **Мат:** нет.
- **Эмодзи в подписях:** {{уточнить}}
- **Лицо в кадре:** всегда, в объяснениях — в камеру; на объектах — проход по
  комнатам, крупные планы стыков, рука в кадре.
- **Закадр или в камеру:** в камеру, петличка. На объекте часть кадров идёт
  под голос без лица.
- **Темп:** ~175 слов в минуту (замер по трём рилсам: 180, 179, 161). Для
  `beats.py --wpm` брать **175**. Говорю быстро, длинными фразами через «and»
  и «but».
- **Формат видео:** вертикаль 9:16, субтитры по 1–3 слова внизу по центру,
  белые без плашки. Два типа роликов: (1) обзор объекта с цифрами — площадь,
  размер доски, число ступеней; (2) сравнение двух материалов у стенда
  в шоуруме, 40–60 секунд.

## Мои позиции

Взято из роликов; автор может поправить формулировки.

1. Waterproof и water resistant — не одно и то же; ламинат на HDF воду
   впитывает, поэтому «водостойкий ламинат» ≠ «водонепроницаемый».
2. По царапинам ламинат часто держит лучше hybrid (оксид алюминия против
   полиуретана), хотя многие думают наоборот.
3. Для квартир со строгими требованиями body corporate hybrid выходит дешевле
   винила: у винила обязательна дополнительная акустическая подложка.
4. Переход от пола к плитке должен быть без перепада — ради этого шлифуем
   основание, а не ставим порог.
5. {{уточнить}}

## Чего не трогаю

- **Темы, о которых не пишу:** {{уточнить}}
- **Клиенты, цифры и имена, которые нельзя называть публично:** {{уточнить}}
  (по умолчанию: не называть адреса объектов точнее пригорода и не называть
  строителя без согласия).
- **Что мне нельзя обещать:** «100% waterproof» говорим только про материал
  (SPC), а не про весь пол; никаких гарантий без условий производителя; не
  обещать сроки и цены без замера.

## Доказательства, которые можно использовать

- Camp Hill: ~210 м², engineered timber ёлочкой с бордюрами и латунной
  вставкой; в жилых зонах прямая доска 2,2 м × 220 мм; 18 ступеней с углом
  45° без носиков; переход на плитку без перепада за счёт шлифовки основания.
- {{уточнить: число объектов, лет в деле, отзывы, гарантия}}
- {{уточнить}}

## Призыв

- **Моё кодовое слово, если оно есть:** {{уточнить}} (для англоязычной
  аудитории — английское слово, например QUOTE или SAMPLE)
- **Что человек получает за это слово:** {{уточнить}}
- **Через что выдаю:** {{уточнить}}
- **Куда ведёт ссылка в шапке:** {{уточнить}}
