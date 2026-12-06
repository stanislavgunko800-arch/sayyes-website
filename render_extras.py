from pathlib import Path
import os
import json,html
ROOT=Path(__file__).parent
MAP_QUERY='Say%20Yes%20Beauty%20Space%2C%2071%20Merab%20Kostava%20Street%2C%20Tbilisi'
GOOGLE='https://www.google.com/maps/search/?api=1&query='+MAP_QUERY
YANDEX_REVIEWS='https://yandex.ru/maps/org/3763868459/reviews/'
DIRECTIONS='https://www.google.com/maps/dir/?api=1&destination='+MAP_QUERY

def feedback_enabled():
 # Kept as a switch in case the form has to be hidden again.
 cfg=ROOT/'wrangler.jsonc'
 return True # the form is always shown; until KV + CRM_TOKEN are set up (FEEDBACK.md) sending shows a polite error

FEEDBACK_TEMPLATE='''<template id="feedback-template"><div class="feedback-sheet"><h2 id="feedback-title">Анонимно</h2><p class="fb-lead">Напишите, что понравилось или что стоит улучшить. Имя, телефон и адрес мы не спрашиваем и не сохраняем. Сообщение прочитает только основатель студии Ирина.</p><form class="feedback-form" novalidate><fieldset class="fb-topics"><legend>О чём сообщение</legend><label><input type="radio" name="topic" value="idea" checked><span>Идея</span></label><label><input type="radio" name="topic" value="service"><span>Сервис</span></label><label><input type="radio" name="topic" value="praise"><span>Спасибо</span></label><label><input type="radio" name="topic" value="other"><span>Другое</span></label></fieldset><label class="fb-field"><span>Ваше сообщение</span><textarea name="message" rows="6" maxlength="2000" required></textarea></label><p class="fb-count"><span data-chars>0</span> / 2000</p><input class="fb-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="button" type="submit"><span>Отправить анонимно</span><span aria-hidden="true">↗</span></button><p class="fb-note">Если хотите получить ответ, оставьте контакт в тексте сообщения. Это ваш выбор.</p><p class="fb-status" role="status" aria-live="polite"></p></form><div class="fb-done" hidden><h3>Спасибо!</h3><p>Сообщение отправлено основателю студии Ирине. Оно анонимное.</p></div><div hidden><span data-fb="short">Напишите хотя бы пару предложений.</span><span data-fb="sending">Отправляем…</span><span data-fb="error">Не получилось отправить. Попробуйте ещё раз чуть позже.</span></div></div></template>'''

def enhance(page,esc,cta):
 old='<div class="hero-photo">';start=page.index(old)+len(old);end=page.index('<div class="photo-label">',start)
 video='''<video class="hero-image hero-film" id="hero-film" muted playsinline loop preload="none" poster="/video/hero.webp" data-desktop="/video/hero.mp4" data-mobile="/video/hero.mp4" aria-label="Моменты Say Yes: работа мастеров, волосы и макияж"></video><button class="video-toggle" aria-controls="hero-film" aria-label="Воспроизвести видео" aria-pressed="false"><span class="video-toggle-icon" aria-hidden="true">▷</span><span data-video-label>Смотреть видео</span></button>'''
 page=page[:start]+video+page[end:]
 film_cards=''.join(f'''<article class="film-card reveal"><div class="film-frame"><video class="service-film" controls playsinline preload="none" poster="/video/{key}-poster.webp" aria-label="{esc(title)}"><source src="/video/{key}.mp4" type="video/mp4"></video></div><div><span class="eyebrow">0{i+1} / SAY YES</span><h3>{esc(title)}</h3><p>{esc(text)}</p></div></article>''' for i,(key,title,text) in enumerate([
 ('craft','За красивым результатом','Внимание к деталям и работа нашей команды.'),('hair','В движении','Форма, текстура и лёгкость готовой укладки.'),('makeup','Смелость быть собой','Выразительный образ и творческий подход к макияжу.')]))
 film=f'''<section class="films-section section-pad" id="films"><div class="section-meta"><span>BEAUTY / В ДВИЖЕНИИ</span><span>НАСТОЯЩИЕ МОМЕНТЫ SAY YES</span></div><div class="section-heading reveal"><h2>Не только красиво.<br><em>По-настоящему.</em></h2><p>Посмотрите, как мы работаем, и найдите вдохновение для своего следующего визита.</p></div><div class="films-grid">{film_cards}</div><div class="film-booking">{cta('Выбрать своего мастера')}</div></section>'''
 page=page.replace('<section id="coffee"',film+'\n<section id="coffee"')
 reels='''<section class="reels-section section-pad" id="reels"><div class="section-meta"><span>SAY YES / В КАДРЕ</span><span>БЫТЬ СОБОЙ</span></div><div class="reels-layout"><div class="reels-copy reveal"><span class="eyebrow">НАСТОЯЩИЕ МОМЕНТЫ</span><h2>Загляните<br><em>внутрь.</em></h2><p>Так проходит день в Say Yes: работа мастеров, кофе за соседним столиком и люди, которые возвращаются снова.</p>'''+cta('Записаться')+'''</div><div class="reels-videos reveal reels-one"><div class="reel-frame"><video class="service-film" muted playsinline loop preload="none" poster="/video/reel.webp" aria-label="Say Yes: пространство, мастера и гости"><source src="/video/reel.mp4" type="video/mp4"></video></div></div></div></section>'''
 page=page.replace('<section id="story"',reels+'\n<section id="story"',1)

 reviews_data=json.loads((ROOT/'reviews.json').read_text());reviews=reviews_data['items']
 source_names={'google':'Google Maps','yandex':'Яндекс'}
 source_links={'google':GOOGLE,'yandex':reviews_data['sources']['yandex']}
 source_links_label={'google':'Все отзывы Say Yes на Google ↗','yandex':'Все отзывы Say Yes на Яндексе ↗'}
 rotations=[-2.4,1.6,-1.2,2.2,-1.8,1.1,-2.1,1.9,-0.9,2.5]
 def review_card(i,v):
  date=f'<span> · {v["date"]}</span>' if v.get('date') else ''
  paragraphs=''.join(f'<p>{esc(x)}</p>' for x in v['text'].split('\n\n'))
  long=len(v['text'])>230
  more='<button class="note-more" type="button">Читать целиком</button>' if long else ''
  return f'''<article class="note tone-{i%4}" style="--r:{rotations[i%len(rotations)]}deg"{' data-long' if long else ''}><span class="note-tape" aria-hidden="true"></span><div class="note-top"><span class="note-mark" aria-hidden="true">“</span><span class="review-source"><span>{source_names[v['source']]}</span>{date}</span></div><div class="note-text" lang="ru">{paragraphs}</div><div class="note-bottom"><b lang="ru">{esc(v['author'])}</b><a href="{esc(source_links[v['source']])}" target="_blank" rel="noopener noreferrer">{source_links_label[v['source']]}</a></div>{more}</article>'''
 cards=''.join(review_card(i,v) for i,v in enumerate(reviews))
 review_section=f'''<section id="reviews" class="reviews-section section-pad"><div class="section-meta"><span>ГОСТИ О SAY YES</span><span>СЛОВА, КОТОРЫЕ ГРЕЮТ</span></div><div class="section-heading reveal"><h2>Возвращаются<br><em>за эмоциями.</em></h2></div><div class="notes-board"><div class="notes-wall" role="list" aria-label="Отзывы гостей">{cards}</div><button class="notes-more" type="button">Показать все отзывы</button></div><div class="reviews-actions">{cta('Оставить отзыв на Google',GOOGLE,'button')}{cta('Оставить отзыв на Яндексе',YANDEX_REVIEWS,'button button-outline')}<button type="button" class="button button-outline cta-menu feedback-open"><i class="cta-icon"><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3.5" y="5.5" width="17" height="13" rx="3"/><path d="M4 7.5l8 5.5 8-5.5"/></svg></i><span>Оставить отзыв анонимно</span><span aria-hidden="true">↗</span></button></div></section>'''
 page=page.replace('<section id="contacts"',review_section+'\n<section id="contacts"')

 gift='<section id="gift" class="gift-section section-pad"><div class="gift-inner"><div class="gift-copy reveal"><span class="eyebrow">GIFT CARD</span><h2>Подарочный<br><em>сертификат.</em></h2><p class="gift-lead">Идеальная идея подарка: сертификат Say Yes для себя или для близких.</p><p>Можно оформить онлайн или в студии. Им можно оплатить не только услуги, но и подарки, уход за волосами и напитки в нашем баре.</p>'+cta('Заказать сертификат','https://wa.me/995593616989','button')+'</div><div class="gift-photos reveal"><img class="gift-photo gift-photo-1" src="/photos/gift-1.webp" alt="Подарочный сертификат Say Yes" width="1000" height="564" loading="lazy" decoding="async"><img class="gift-photo gift-photo-2" src="/photos/gift-2.webp" alt="Подарочный сертификат Say Yes: это подарок" width="1000" height="564" loading="lazy" decoding="async"></div></div></section>'
 page=page.replace('<section id="reviews"',gift+'\n<section id="reviews"',1)
 stats_html='''<div class="stats reveal" role="list"><div class="stat" role="listitem"><b data-count="14" data-suffix="+">14+</b><span>лет в beauty-индустрии</span></div><div class="stat" role="listitem"><b data-count="3">3</b><span>пространства за нашу историю</span></div><div class="stat" role="listitem"><b data-count="6">6</b><span>направлений beauty-услуг</span></div><div class="stat" role="listitem"><b data-count="32">32</b><span>позиции в меню кафе-бара</span></div></div>'''
 page=page.replace('<div class="founder"',stats_html+'<div class="founder"',1)

 page=page.replace('<div class="contact-links">','<p class="opening-hours">Ежедневно · 10:00–21:00</p><div class="route-buttons">'+cta('Построить маршрут',DIRECTIONS)+cta('Открыть Google Maps',GOOGLE,'text-link')+'</div><div class="contact-links">')
 map_section='''<section class="map-section" aria-label="Say Yes на карте Google"><iframe src="https://www.google.com/maps?q=71%20Merab%20Kostava%20Street%2C%20Tbilisi&z=17&output=embed" title="Карта: Тбилиси, Мераб Костава, 71" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><div class="map-caption"><b>Say Yes Beauty Space</b><span>Тбилиси, Мераб Костава, 71</span></div></section>'''
 page=page.replace('</main>',map_section+'</main>')
 page=page.replace('href="#contacts">Контакты</a>','href="#reviews">Отзывы</a><a href="#contacts">Контакты</a>')
 sticky='<a class="mobile-booking" href="https://2-29-204-103.sslip.io/book" target="_blank" rel="noopener noreferrer"><i class="cta-icon cta-pulse" aria-hidden="true"></i><span>Выбрать время</span><span aria-hidden="true">↗</span></a>'
 page=page.replace('<dialog id="detail-dialog"',sticky+'<dialog id="detail-dialog"')
 if feedback_enabled():
  marker='<div class="contact-links">';s=page.index(marker);e=page.index('</div>',s)
  page=page[:e]+'<button type="button" class="contact-link feedback-open"><span>Анонимно</span></button>'+page[e:]
  page=page.replace('<dialog id="detail-dialog"',FEEDBACK_TEMPLATE+'<dialog id="detail-dialog"',1)
 return page
