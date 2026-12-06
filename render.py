# -*- coding: utf-8 -*-
from pathlib import Path
import json,html
root=Path(__file__).parent;d=json.loads((root/'source-content.json').read_text());mapping=json.loads((root/'asset-map.json').read_text())
def clean(s):return '\n'.join(line.rstrip() for line in str(s).replace('\\r\\n','\n').splitlines()).strip()
def esc(s):return html.escape(clean(s))
def img(path,alt='',cls='',eager=False):
 return f'<img src="{mapping[path]}" alt="{esc(alt)}" class="{cls}" loading="{"eager" if eager else "lazy"}" decoding="async"'+(' fetchpriority="high"' if eager else '')+'>'
def arrow():return '<span aria-hidden="true">↗\uFE0E</span>'
def _svg(body):return '<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+body+'</svg>'
CTA_STYLES={
 'Записаться':('cta-book','<i class="cta-icon cta-pulse" aria-hidden="true"></i>'),
 'Выбрать время':('cta-book','<i class="cta-icon">'+_svg('<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M8 3v4M16 3v4M3.5 10h17M9 15l2 2 4-4"/>')+'</i>'),
 'Оставить отзыв на Google':('cta-book','<i class="cta-icon">'+_svg('<path d="M12 3.6l2.5 5.2 5.7.8-4.1 4 1 5.7-5.1-2.7-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/>')+'</i>'),
 'Оставить отзыв на Яндексе':('cta-menu','<i class="cta-icon">'+_svg('<path d="M12 3.6l2.5 5.2 5.7.8-4.1 4 1 5.7-5.1-2.7-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/>')+'</i>'),
 'Выбрать своего мастера':('cta-master','<i class="cta-icon">'+_svg('<circle cx="6" cy="6.5" r="2.6"/><circle cx="6" cy="17.5" r="2.6"/><path d="M8 8l12 9M8 16L20 7"/>')+'</i>'),
 'Что сегодня в меню?':('cta-menu','<i class="cta-icon">'+_svg('<path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5V9z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16"/><path class="steam" d="M8.5 3.5c0 1.4 1.4 1.4 1.4 2.8M12 3.5c0 1.4 1.4 1.4 1.4 2.8"/>')+'</i>'),
}
BOOK='https://2-29-204-103.sslip.io/book' # CRM online booking; swap for the real domain when it is bought
def cta(label,href=BOOK,cls='button',new=True):
 style,icon=CTA_STYLES.get(label,('',''))
 if style:cls+=' '+style
 return f'<a class="{cls}" href="{href}"'+(' target="_blank" rel="noopener noreferrer"' if new else '')+f'>{icon}<span>{label}</span>{arrow()}</a>'
BOOK_ICON=_svg('<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M8 3v4M16 3v4M3.5 10h17M12 18s-3-1.9-3-3.9a1.7 1.7 0 0 1 3-1 1.7 1.7 0 0 1 3 1c0 2-3 3.9-3 3.9z"/>')
CUP_ICON=_svg('<path d="M5 9.5h11v3.5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5V9.5z"/><path d="M16 10.5h1.4a2.4 2.4 0 0 1 0 4.8H16M8.5 3.5v3M12.5 3.5v3"/>')
def hero_btn(title,sub,href,icon,cls,new):
 return f'<a class="hero-btn {cls}" href="{href}"'+(' target="_blank" rel="noopener noreferrer"' if new else '')+f'><span class="hb-icon">{icon}</span><span class="hb-text"><b>{title}</b><small>{sub}</small></span><span class="hb-arrow" aria-hidden="true">↗</span></a>'
WA='https://wa.me/995593616989';TG='https://t.me/say_yes_beauty'
WA_ICON=_svg('<path d="M4 20l1.2-4A8 8 0 1 1 8 18.8L4 20z"/><path d="M9 9.5c.3 2 2.5 4.2 5 5l1.2-1.2-1.8-1-.8.7c-.8-.4-1.5-1.1-1.9-1.9l.7-.8-1-1.8L9 9.5z"/>')
PHOTOS={'bar':'/photos/bar.webp','bar-guest':'/photos/bar-guest.webp','counter':'/photos/counter.webp','counter-guest':'/photos/counter-guest.webp','entrance':'/photos/entrance.webp','street':'/photos/street.webp'}
for _v in PHOTOS.values():mapping[_v]=_v
for _i,(_k,_t,_x) in enumerate([('bar','бар как сцена','тёплый бар, чёрный потолок и мягкий свет'),('counter','стойка с плиткой','светлая плитка, дерево и живые цветы'),('entrance','кофе с собой','вход с улицы Костава, меню у двери'),('bar-guest','утро за стойкой','место, где можно поработать с кофе'),('street','Мераб Костава, 71','колоннада старого дома в Сабуртало')]):
 d['moodGallery'][_i]={'title':_t,'text':_x,'image':PHOTOS[_k]}
d['copy']['contacts']['image']=PHOTOS['entrance']
intro_images=[PHOTOS['counter'],PHOTOS['bar-guest'],d['menuIntro']['images'][2]]
PET_DOG='<img class="maltipoo" src="/pet/maltipoo-cutout.png" alt="Собачка породы мальтипу" width="276" height="480" loading="lazy" decoding="async">'
ICONS=['<circle cx="6" cy="6.5" r="2.6"/><circle cx="6" cy="17.5" r="2.6"/><path d="M8 8l12 9M8 16L20 7"/>', '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>', '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>', '<path d="M8.5 11.5c-1.2-1.7-3.5-.8-3.3 1.2.2 1.6 1.7 2.6 3 2.1M15.5 11.5c1.2-1.7 3.5-.8 3.3 1.2-.2 1.6-1.7 2.6-3 2.1M9.5 8C9.5 5.9 8.3 4.8 7.3 5.2 6.2 5.7 6.1 7.6 7 9M14.5 8c0-2.1 1.2-3.2 2.2-2.8 1.1.5 1.2 2.4.3 3.8M12 12.5c-3 0-5 2.5-4.2 4.8.7 2 2.6 2.2 4.2 2.2s3.5-.2 4.2-2.2c.8-2.3-1.2-4.8-4.2-4.8z"/>']
pet='<div class="about-facts">'+''.join(f'<article class="info-card info-{k} reveal"><span class="info-icon" aria-hidden="true">'+_svg(ICONS[i])+'</span><h3>'+esc(v['label'])+'</h3><p>'+esc(v['text'])+'</p></article>' for i,(k,v) in enumerate(zip(['team','place','promise','pet'],d['highlights'])))+'</div>'
features=''
CRM=json.load(open(root/'services-crm.json',encoding='utf8')) if (root/'services-crm.json').exists() else []
FROM_ITEMS={'Стрижка женская','Стрижка кудрявых волос','Мужская стрижка','Комплекс: натуральный мужской маникюр','Тотальный блонд (полное обесцвечивание)','Частичное окрашивание','Окрашивание прядей цветным баллончиком'}
FROM_CATS={'Окрашивание волос','Долговременная завивка волос','Укладка волос','Уход за волосами и кожей головы'}
FROM_PRICES=set()
def _price(item,cat=''):
 p=item['price']
 if p>0 and item['name'] in FROM_ITEMS:
  FROM_PRICES.add(p);return f'от {p} gel'
 if p==0:return 'бесплатно' if item['name'].startswith('Консультация') else 'по запросу'
 return f'{p} gel'
def _range(group):
 ps=[i['price'] for i in group['items'] if i['price']>0]
 if not ps:return ''
 return f'{min(ps)} gel' if min(ps)==max(ps) else f'{min(ps)}–{max(ps)} gel'
def service_card(i,v):
 crm=next((c for c in CRM if c['title']==v['title']),None)
 pop=full=''
 if crm:
  rows=''.join(f'<li><span>{esc(g["category"])}</span><em>{_range(g)}</em></li>' for g in crm['groups'])
  pop=f'<div class="service-pop" aria-hidden="true"><b>{esc(v["title"])}</b><ul>{rows}</ul><span class="pop-more"><span>Все услуги и цены</span> ↗</span></div>'
  sections=''.join('<section>'+(f'<h3>{esc(g["category"]+(" (от)" if g["category"] in FROM_CATS else ""))}</h3>' if len(crm['groups'])>1 else '')+'<ul>'+''.join(f'<li{" class=is-main" if it["main"] else ""}><span>{esc(it["name"])}</span><b>{_price(it,g["category"])}</b></li>' for it in g['items'])+'</ul></section>' for g in crm['groups'])
  full=f'<div class="service-full" hidden><h2 id="price-title">{esc(v["title"])}</h2>{sections}<p class="price-note">Консультация бесплатно · Цены в грузинских лари · GEL</p>{cta("Записаться")}</div>'
 attrs=' tabindex="0" role="button" aria-haspopup="dialog"' if crm else ''
 return f'''<div class="service-card reveal"{attrs}>{img(v['image'],v['title'])}<span class="service-number">0{i+1}</span><span class="service-copy"><span>{esc(v['title'])}</span></span>{pop}{full}</div>'''
services=''.join(service_card(i,v) for i,v in enumerate(d['services']))
gallery=''.join(f'''<button class="gallery-item reveal" data-gallery="{i}" aria-label="Открыть фото: {esc(v['title'])}">{img(v['image'],v['title'])}<span class="gallery-caption"><span><b>{esc(v['title'])}</b><small>{esc(v['text'])}</small></span><span aria-hidden="true">↗</span></span></button>''' for i,v in enumerate(d['moodGallery']))
d['products'][0]['image'],d['products'][-1]['image']=d['products'][-1]['image'],d['products'][0]['image']
products=''.join(f'''<article class="product reveal">{img(v['image'],v['title'])}<div><span class="eyebrow">0{i+1} / market</span><h3>{esc(v['title'])}</h3><p>{esc(v['text'])}</p></div></article>''' for i,v in enumerate(d['products']))
stories=''.join(f'<article class="story-step reveal"><span class="eyebrow">0{i+1} / {esc(v["year"])}</span><h3>{esc(v["title"])}</h3><p>{esc(v["text"])}</p></article>' for i,v in enumerate(d['story']))
tabs=''.join(f'<button role="tab" id="tab-{v["id"]}" aria-controls="menu-panel" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-menu="{v["id"]}"><span>{esc(v["label"])}</span><small>0{i+1}</small></button>' for i,v in enumerate(d['menuGroups']))
def menu_html(g):
 return ''.join(f'<section class="menu-category"><h3>{esc(s["title"])}</h3><div class="menu-items">'+''.join(f'<article class="menu-item">'+(img(v['image'],v['name']) if g.get('showImages') and v.get('image') else '')+f'<div class="menu-item-copy"><div class="menu-item-title"><h4>{esc(v["name"])}</h4><strong>{esc(v["price"])}</strong></div><p>{esc(v["description"])}</p></div></article>' for v in s['items'])+'</div></section>' for s in g['sections'])
contacts=''.join(cta(v['label'],BOOK if 'dikidi' in v['href'] else v['href'],'contact-link') for v in d['contacts'])
features_list=''.join(f'<li class="tag tag-{i}"><b aria-hidden="true">0{i+1}</b><span>{esc(v)}</span></li>' for i,v in enumerate(d['featureList']))
HEAD_SCRIPT='''<script>addEventListener("pagereveal",function(e){var t=e.viewTransition;if(t){t.ready.catch(function(){});t.finished.catch(function(){})}})</script><script>try{if(!sessionStorage.getItem("sayyes-intro")){if(!matchMedia("(prefers-reduced-motion: reduce)").matches){document.documentElement.classList.add("js-preload");setTimeout(function(){document.documentElement.classList.remove("js-preload")},5500)}}}catch(e){}</script>'''
page=f'''<!doctype html>
<html lang="ru"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#f2f1ee"><meta name="robots" content="noindex, nofollow"><title>Say Yes — Beauty · Coffee · Bar, Тбилиси</title><meta name="description" content="{esc(d['seo']['description'])}"><link rel="icon" href="{mapping[d['favicon']]}"><link rel="preload" as="font" type="font/woff2" crossorigin href="fonts/inter-cyrillic-wght-normal.woff2"><link rel="preload" as="font" type="font/woff2" crossorigin href="fonts/inter-latin-wght-normal.woff2">{HEAD_SCRIPT}<link rel="stylesheet" href="style.css"><link rel="preload" as="image" href="{mapping[d['hero']['image']]}"></head>
<body><div class="preloader" aria-hidden="true"><div class="preloader-inner"><div class="preloader-word"><span><i>SAY</i></span><span><i>YES</i></span></div><div class="preloader-sub">BEAUTY · COFFEE · BAR</div></div><div class="preloader-bar"><i></i></div></div><a class="skip-link" href="#main">К содержимому</a><div class="scroll-progress" aria-hidden="true"></div>
<header class="site-header"><a class="brand" href="#top" aria-label="Say Yes — на главную"><img class="brand-logo" src="/logo/sayyes-logo.jpg" alt="" width="975" height="390" decoding="async" fetchpriority="high"></a><nav aria-label="Основная навигация"><a href="#services">Beauty</a><a href="#about">О пространстве</a><a href="#menu">Coffee & bar</a><a href="#story">История</a><a href="#contacts">Контакты</a></nav><div class="header-actions"><a class="header-contact" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp">{WA_ICON}</a>{cta('Записаться',cls='button button-small')}<button class="menu-toggle" aria-label="Открыть меню" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span></button></div></header>
<div id="mobile-menu" class="mobile-menu" hidden><nav aria-label="Мобильная навигация"><a href="#services">Beauty-сервисы</a><a href="#about">О пространстве</a><a href="#menu">Кофе и меню</a><a href="#gallery">Атмосфера</a><a href="#story">Наша история</a><a href="#contacts">Контакты</a></nav></div>
<main id="main"><section class="hero" id="top"><div class="hero-copy"><h1><span class="hero-line">SAY</span><span class="hero-line hero-line-second">YES</span></h1><p class="hero-script">TO NEW BEAUTY, COFFEE AND INSPIRATION</p><div class="hero-bottom"><p>{esc(d['hero']['lead'])}</p><div class="hero-buttons">{hero_btn('Записаться онлайн','Выберите мастера и время',BOOK,BOOK_ICON,'hero-btn-book',True)}{hero_btn('Меню бара','Кофе, десерты, завтраки','#menu',CUP_ICON,'hero-btn-menu',False)}</div></div><div class="hero-location"><span>ТБИЛИСИ, МЕРАБ КОСТАВА 71</span><a href="#about" aria-label="Узнать о пространстве">SCROLL TO FEEL IT <span aria-hidden="true">↓</span></a></div></div><div class="hero-photo">{img(d['hero']['image'],'Кафе-бар Say Yes Beauty Space в Сабуртало','hero-image',True)}<div class="photo-label"><span class="photo-label-dot"></span><span>Ежедневно · 10:00–21:00</span></div></div></section>
<section id="services" class="beauty section-pad"><div class="section-meta"><span>01 / УСЛУГИ</span><span>ВАШЕ ЛИЧНОЕ ВРЕМЯ</span></div><div class="section-heading reveal"><div><span class="eyebrow">ПОЗАБОТИМСЯ О ВАС</span><h2>Стиль<br>в вашем <em>характере.</em></h2></div><div><p>{esc(d['copy']['services']['text'])}</p></div></div><div class="services-grid">{services}</div><div class="services-cta reveal">{cta('Записаться')}</div><p class="services-note">Для женщин, мужчин и детей <span>Консультация бесплатно ↗</span></p></section>
<section id="about" class="about section-pad"><div class="section-meta"><span>02 / О ПРОСТРАНСТВЕ</span></div><div class="about-layout"><div class="about-visual reveal">{img(d['about']['image'],'Панорамные окна и интерьер Say Yes')}<span class="image-tag">место, куда вы захотите возвращаться</span><div class="tiny-photo">{img(d['moodGallery'][4]['image'],'Терраса Say Yes')}</div></div><div class="about-copy reveal"><span class="eyebrow">БОЛЬШЕ, ЧЕМ САЛОН</span><h2>Ваше место.<br>Ваш <em>ритм.</em></h2><p class="lead">{esc(d['about']['lead'])}</p>{''.join('<p>'+esc(v)+'</p>' for v in d['about']['paragraphs'])}{pet}<ul class="feature-list">{features_list}</ul></div></div></section>
<section id="coffee" class="coffee-intro section-pad"><div class="coffee-copy reveal"><span class="eyebrow">03 / COFFEE & BAR</span><h2>Можно просто<br><em>на кофе.</em></h2><p>{esc(d['menuIntro']['text'])}</p>{cta('Что сегодня в меню?','#menu','button menu-blob',False)}</div><div class="coffee-collage reveal"><div class="collage-main">{img(intro_images[0],'Завтраки, кофе и тёплые блюда в Say Yes')}</div><div class="collage-small">{img(intro_images[1],'Кофе и завтрак на террасе Say Yes')}</div><div class="coffee-disc"><span>NO APPOINTMENT<br>NEEDED</span><b>☕</b></div></div></section>
<section id="menu" class="menu-section section-pad"><div class="section-meta"><span>04 / НАШЕ МЕНЮ</span><span>ВКУСНО ДО ПОСЛЕДНЕЙ ДЕТАЛИ</span></div><div class="section-heading reveal"><h2>Сначала взгляд.<br>Потом — <em>ещё кусочек.</em></h2><p>{esc(d['copy']['menu']['text'])}</p></div><div class="menu-tabs" role="tablist" aria-label="Категории меню">{tabs}</div><div id="menu-panel" role="tabpanel" aria-labelledby="tab-{d['menuGroups'][0]['id']}" tabindex="0">{menu_html(d['menuGroups'][0])}</div><div class="menu-end"><span>Цены в грузинских лари · GEL</span><span>BEAUTY TASTES GOOD.</span></div></section>
<section id="gallery" class="gallery-section section-pad"><div class="section-meta"><span>05 / INSIDE SAY YES</span><span>ОСТАНЬТЕСЬ ЧУТЬ ДОЛЬШЕ</span></div><div class="section-heading reveal"><h2>Создано<br><em>с душой.</em></h2><p>{esc(d['copy']['gallery']['text'])}</p></div><div class="gallery-grid">{gallery}</div></section>
<section id="story" class="story-section section-pad"><div class="section-meta"><span>06 / НАША ИСТОРИЯ</span><span>ИЗ ИДЕИ — В ЖИВОЕ КОМЬЮНИТИ</span></div><div class="section-heading reveal"><h2>За каждым «да» —<br><em>своя история.</em></h2><p>{esc(d['copy']['story']['text'])}</p></div><div class="story-timeline">{stories}</div><div class="founder"><div class="founder-copy reveal"><span class="eyebrow">FOUNDER</span><h2>От основателя</h2><blockquote>{esc(d['founder']['quote'].strip(chr(34)))}</blockquote><div class="founder-signature"><b>{esc(d['founder']['name'])}</b><span>{esc(d['founder']['role'])}</span></div></div><div class="founder-image reveal">{img(d['founder']['image'],'Ирина Гвоздева — основатель Say Yes')}</div></div></section>
<section id="market" class="market section-pad"><div class="section-meta"><span>07 / TAKE IT HOME</span><span>ЗАБОТА ПРОДОЛЖАЕТСЯ</span></div><div class="section-heading reveal"><h2>Немного Say Yes.<br><em>С собой.</em></h2><p>{esc(d['copy']['market']['text'])}</p></div><div class="products-grid">{products}</div><div class="market-cta reveal">{cta('Подобрать с нами','https://wa.me/995593616989')}</div></section>
<section id="contacts" class="contacts-section"><div class="contacts-photo">{img(d['copy']['contacts']['image'],'Интерьер кафе-бара Say Yes')}</div><div class="contacts-copy"><span class="eyebrow">08 / SEE YOU SOON</span><h2>Будем рады<br>с вами<br><em>познакомиться.</em></h2><p>{esc(d['copy']['contacts']['text'])}</p><a class="address" href="https://www.google.com/maps/search/?api=1&query=Say%20Yes%20Beauty%20Space%20Tbilisi" target="_blank" rel="noopener noreferrer">Тбилиси, Мераб Костава, 71 <span>↗</span><small>1 минута от м. «Технический университет»</small></a><div class="contact-links">{contacts}</div></div></section>
</main><footer class="site-footer"><div class="footer-top"><a href="#top" class="footer-wordmark" aria-label="Say Yes — наверх"><b>SAY<br>YES</b></a><nav class="footer-nav" aria-label="Навигация в подвале"><a href="#services">Beauty</a><a href="#about">О пространстве</a><a href="#menu">Coffee & bar</a><a href="#story">История</a><a href="#contacts">Контакты</a></nav><div class="footer-info"><span>ТБИЛИСИ, МЕРАБ КОСТАВА 71</span><span>Ежедневно · 10:00–21:00</span><a href="{BOOK}" target="_blank" rel="noopener noreferrer">Записаться онлайн</a></div></div><div class="footer-mid"><span>ВАШЕ ВНУТРЕННЕЕ «ДА».</span><div class="footer-social"><a href="https://www.instagram.com/say_yes_beauty" target="_blank" rel="noopener noreferrer">Instagram</a><a href="{TG}" target="_blank" rel="noopener noreferrer">Telegram</a><a href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp</a></div></div><div class="footer-bottom"><span>© 2026 SAY YES · BEAUTY · COFFEE · BAR</span><a href="#top">НАВЕРХ ↑</a></div></footer>
<dialog id="detail-dialog" aria-labelledby="detail-title"><button class="dialog-close" aria-label="Закрыть">×</button><div id="dialog-content"></div></dialog><script src="content.js"></script><script src="app.js" defer></script></body></html>'''
from render_extras import enhance
page=enhance(page,esc,cta)
from render_scenes import build as _scenes,hero_scene as _hero_scene
page=_scenes(d,mapping,page,esc)
_hs=_hero_scene()
if _hs:
 import re as _re
 page=_re.sub(r'<video class="hero-image hero-film".*?</video>','',page,count=1,flags=_re.S)
 page=_re.sub(r'<button class="video-toggle".*?</button>','',page,count=1,flags=_re.S)
 page=page.replace('<div class="hero-photo">','<div class="hero-photo has-scene">'+_hs,1)
(root/'dist/index.html').write_text(page)
# Only structured content needed by interactive components; all images hosted locally.
client={'menu':d['menuGroups'],'gallery':d['moodGallery'],'services':d['services']}
def rewrite(v):
 if isinstance(v,str):return mapping.get(v,v).replace('\\r\\n','\n')
 if isinstance(v,list):return [rewrite(x) for x in v]
 if isinstance(v,dict):return {k:rewrite(x) for k,x in v.items()}
 return v
(root/'dist/content.js').write_text('window.SAYYES_CONTENT='+json.dumps(rewrite(client),ensure_ascii=False).replace('</','<\\/')+';\n')
print('Rendered all source sections, 6 services, 32 menu items, 6 gallery photos, 3 products')
