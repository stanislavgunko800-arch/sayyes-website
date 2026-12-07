"""Human-authored English and Georgian translations of source content."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SOURCE=json.loads((ROOT/'source-content.json').read_text())
CATALOG={}
def clean(s):return '\n'.join(x.rstrip() for x in str(s).replace('\\r\\n','\n').splitlines()).strip()
def pair(ru,en,ka):CATALOG[clean(ru)]={'en':en,'ka':ka}
def put(path,en,ka):
 value=SOURCE
 for k in path.split('.'):value=value[int(k)] if isinstance(value,list) else value[k]
 pair(value,en,ka)

put('seo.description','Say Yes Beauty Space in Tbilisi: beauty services, coffee, breakfasts, desserts, cocktails, professional care and a welcoming space in Saburtalo.','Say Yes Beauty Space თბილისში: სილამაზის მომსახურება, ყავა, საუზმე, დესერტები, კოქტეილები, პროფესიონალური მოვლის საშუალებები და მყუდრო სივრცე საბურთალოზე.')
put('hero.lead','A beauty space and café-bar in the heart of Saburtalo. A place to take care of yourself and enjoy a little time out.','სილამაზის სივრცე და კაფე-ბარი საბურთალოს შუაგულში, სადაც შეგიძლიათ საკუთარ თავზე იზრუნოთ და სასიამოვნოდ გაატაროთ დრო.')
put('about.lead','Say Yes is more than a beauty salon.\nIt is an urban space for beauty and relaxation.','Say Yes სილამაზის სალონზე მეტია.\nეს სილამაზისა და დასვენების ურბანული სივრცეა.')
put('about.paragraphs.0','We created a place where switching off comes naturally: come for a beauty treatment, stay for coffee, meet friends or choose your next home-care favourite.','ჩვენ შევქმენით ადგილი, სადაც განტვირთვა მარტივია: მობრძანდით სილამაზის პროცედურაზე, დარჩით ყავაზე, შეხვდით მეგობრებს ან შეარჩიეთ სახლის მოვლის საშუალებები.')
put('about.paragraphs.1','An experienced team, attention to detail and a warm, welcoming atmosphere help us deliver the result you expect — and make you want to return.','გამოცდილი გუნდი, დეტალებისადმი ყურადღება და თბილი, კომფორტული გარემო გეხმარებათ მიიღოთ სასურველი შედეგი და დაბრუნების სურვილს გიჩენთ.')
put('founder.quote','"What matters to me is that you come not just for a service, but for a feeling: confidence, lightness and that inner ‘yes’.\nThank you sincerely for choosing us and for your trust."','"ჩემთვის მნიშვნელოვანია, რომ ადამიანი მხოლოდ მომსახურებისთვის კი არა, განსაკუთრებული შეგრძნებისთვის მოდიოდეს: თავდაჯერებისთვის, სიმსუბუქისთვის და იმ შინაგანი „კის“ საპოვნელად.\nგულწრფელად გმადლობთ არჩევანისა და ნდობისთვის."')
put('founder.name','Irina Gvozdeva','ირინა გვოზდევა')
put('founder.role','Founder of Say Yes Beauty · Coffee · Bar','Say Yes Beauty · Coffee · Bar-ის დამფუძნებელი')
put('menuIntro.text','More than a café-bar — the heart of our space. Great coffee, delicious food and an atmosphere to enjoy before, after or without a beauty appointment.','კაფე-ბარზე მეტი — ჩვენი სივრცის გული. ხარისხიანი ყავა, გემრიელი კერძები და სასიამოვნო გარემო: მომსახურებამდე, მის შემდეგ ან უბრალოდ, წინასწარი ჩაწერის გარეშე.')
H=[
('Experienced beauty experts','A talented, experienced team that knows its craft.','გამოცდილი სპეციალისტები','ძლიერი და გამოცდილი გუნდი, რომელმაც თავისი საქმე კარგად იცის.'),
('An easy-to-reach location','71 Merab Kostava Street, Tbilisi\n1 minute from Technical University metro.','მოსახერხებელი მდებარეობა','თბილისი, მერაბ კოსტავას ქუჩა 71\nმეტრო „ტექნიკური უნივერსიტეტიდან“ 1 წუთში.'),
('A result we stand behind','We take responsibility for the quality of every service.','ხარისხის გარანტია','პასუხისმგებლობას ვიღებთ თითოეული მომსახურების ხარისხზე.'),
('Pets are welcome','We understand how much it means to keep your companion close.','მეგობრული გარემო ცხოველებისთვის','გვესმის, რამდენად მნიშვნელოვანია საყვარელ ცხოველთან ერთად ყოფნა.')]
for i,(title,text,kt,kx) in enumerate(H):put(f'highlights.{i}.label',title,kt);put(f'highlights.{i}.text',text,kx)
ST=[
('the founder','The person behind the brand','Founded by Irina Gvozdeva, whose 14+ years in beauty, including work as a stylist and lead technologist at Wella Professionals, shaped a team and a place where professionalism, aesthetics and warmth meet.','დამფუძნებელი','ადამიანი ბრენდის მიღმა','პროექტი ირინა გვოზდევამ დააარსა. სილამაზის სფეროში 14 წელზე მეტმა გამოცდილებამ, სტილისტად და Wella Professionals-ის წამყვან ტექნოლოგად მუშაობამ დაეხმარა შეექმნა გუნდი და სივრცე, სადაც პროფესიონალიზმი, ესთეტიკა და გულითადი დამოკიდებულება ერთმანეთს ერწყმის.'),
('the journey','A time of change','Since 2022, two moves and two locations marked important chapters. Our 150 m² and 250 m² spaces saw us grow, open a bar and photo studio, bring people together and create the atmosphere that became part of our story.','გადაადგილებები','ცვლილებების გზა','2022 წლიდან ორი გადაადგილება, ორი მისამართი და ორი მნიშვნელოვანი ეტაპი გავიარეთ. 150 მ² და 250 მ² სივრცეებში ვიზრდებოდით, გავხსენით ბარი და ფოტოსტუდია, გავაერთიანეთ ადამიანები და შევქმენით ატმოსფერო, რომელიც ჩვენი ისტორიის ნაწილია.'),
('today','Our third home','A compact, thoughtfully designed space in central Saburtalo, built from scratch with our own hands in one of Tbilisi’s most convenient locations.','დღეს','მესამე სახლი','კომპაქტური და გააზრებულად მოწყობილი სივრცე საბურთალოს ცენტრში, რომელიც ერთ-ერთ საუკეთესო ადგილას, ნულიდან, საკუთარი ხელით შევქმენით.')]
for i,(year,title,text,ky,kt,kx) in enumerate(ST):
 for field,en,ka in [('year',year,ky),('title',title,kt),('text',text,kx)]:put(f'story.{i}.{field}',en,ka)
F=[('Beauty services for women, men and children','სილამაზის მომსახურება ქალებისთვის, კაცებისა და ბავშვებისთვის'),('A full café-bar with food and drinks','სრულფასოვანი კაფე-ბარი სასმელებითა და კერძებით'),('A cosy terrace and spaces to meet','მყუდრო ტერასა და სივრცეები შეხვედრებისთვის'),('Themed evenings, talks and workshops','თემატური საღამოები, ლექციები და მასტერკლასები'),('Professional home-care products','პროფესიონალური მოვლის საშუალებები'),('Personalised training programmes','ინდივიდუალური სასწავლო პროგრამები')]
for i,(en,ka) in enumerate(F):put(f'featureList.{i}',en,ka)
S=[('Hair','Cuts, colour, styling, treatments, bio-perms and straightforward advice.','თმა','შეჭრა, შეღებვა, ვარცხნილობა, მოვლის პროცედურები, ბიოდახვევა და კონსულტაცია.'),('Nails','Beautiful shaping, polish and finishing touches that bring your look together.','ფრჩხილები','აკურატული ფორმა, დაფარვა და დეტალები, რომლებიც თქვენს იერს სრულყოფილს ხდის.'),('Brows & lashes','Thoughtful shaping, gentle correction and a naturally expressive result.','წარბები და წამწამები','ფორმის მიცემა, დელიკატური კორექცია და გამომხატველი, ბუნებრივი შედეგი.'),('Men’s grooming','Haircuts, beard care, grey blending and relaxed, unhurried service.','კაცის მოვლა','შეჭრა, წვერის მოვლა, ჭაღარის შენიღბვა და მშვიდი მომსახურება ზედმეტი აჩქარების გარეშე.'),('Makeup','Any idea. Any occasion. Any reference. We will bring it to life.','მაკიაჟი','ნებისმიერი იდეა, ღონისძიება თუ ნიმუში — თქვენს ჩანაფიქრს განვახორციელებთ.'),('Children','We love creating a look for your child.\nFor ages 4 to 8.','ბავშვები','სიხარულით შევუქმნით თქვენს შვილს ახალ იერს.\n4-დან 8 წლამდე ბავშვებისთვის.')]
for i,(title,text,kt,kx) in enumerate(S):put(f'services.{i}.title',title,kt);put(f'services.{i}.text',text,kx)
G=[('The bar takes centre stage','A warm bar, dark ceiling and soft light.','ბარი სცენაზე','თბილი ბარი, შავი ჭერი და რბილი განათება.'),('Mirrors & lines','Salon geometry, light and reflections.','სარკეები და ხაზები','სალონის გეომეტრია, სინათლე და ანარეკლები.'),('Thoughtful spaces','Quiet working zones with a character of their own.','გააზრებული სივრცეები','მშვიდი სამუშაო ზონები საკუთარი ხასიათით.'),('Natural light','Large panoramic windows throughout the space.','ბუნებრივი განათება','დიდი პანორამული ფანჯრები მთელ სივრცეში.'),('The cosy terrace','Meetings, coffee, conversation and friends.','მყუდრო ტერასა','შეხვედრები, ყავა, საუბრები და სტუმრები.'),('The menu wall','The menu becomes part of the interior.','მენიუს კედელი','მენიუ, როგორც ინტერიერის ნაწილი.')]
for i,(title,text,kt,kx) in enumerate(G):put(f'moodGallery.{i}.title',title,kt);put(f'moodGallery.{i}.text',text,kx)
P=[('Professional care','Expert-selected hair and skin care, with advice from our specialists.\nWella Professionals, Davines, Keune.','პროფესიონალური მოვლა','სპეციალისტების მიერ შერჩეული თმისა და კანის მოვლის საშუალებები, კონსულტაციასთან ერთად.\nWella Professionals, Davines, Keune.'),('Accessories','Jewellery and little accents that make your look complete and memorable.','აქსესუარები','სამკაულები და დეტალები, რომლებიც თქვენს იერს სრულყოფილსა და დასამახსოვრებელს ხდის.'),('Hair tools','Tools for styling your hair.','თმის ხელსაწყოები','თმის ვარცხნილობის შესაქმნელი ხელსაწყოები.')]
for i,(title,text,kt,kx) in enumerate(P):put(f'products.{i}.title',title,kt);put(f'products.{i}.text',text,kx)
put('contacts.3.label','Leave a review','დატოვეთ შეფასება');put('contacts.4.label','Book online','ონლაინ ჩაწერა')
COPY={
'gallery':('We designed the interior to make you want to stay a little longer — for the pleasure of it.','ინტერიერი ისე შევქმენით, რომ ცოტა ხნით კიდევ დარჩენა მოგინდეთ — უბრალოდ სიამოვნებისთვის.'),
'menu':('Breakfasts, coffee, lemonades and cocktails. A menu to explore with your eyes before you choose your favourite.','საუზმე, ყავა, ლიმონათები და კოქტეილები — მენიუ, რომელსაც ჯერ თვალით დააგემოვნებთ, შემდეგ კი ფავორიტს შეარჩევთ.'),
'services':('All the beauty services you need, from regular care to getting ready for a special occasion.','სილამაზის ყველა საჭირო მომსახურება — ყოველდღიური მოვლიდან განსაკუთრებული ღონისძიებისთვის მომზადებამდე.'),
'story':('The courage to start again, a love of the craft and a space that grew from one person’s idea into a lively community.','თავიდან დაწყების გამბედაობა, საქმის სიყვარული და სივრცე, რომელიც ერთი ადამიანის იდეიდან ცოცხალ საზოგადოებად იქცა.'),
'market':('Keep the salon feeling going at home, with carefully selected products and expert guidance.','გააგრძელეთ სალონის მოვლა სახლში — ყურადღებით შერჩეული საშუალებებითა და პროფესიონალური რჩევებით.'),
'contacts':('Message us, book a service or leave a review on Google Maps.\nConsultations are free.','მოგვწერეთ, ჩაეწერეთ მომსახურებაზე ან დატოვეთ შეფასება Google Maps-ზე.\nკონსულტაცია უფასოა.')}
for key,(en,ka) in COPY.items():put(f'copy.{key}.text',en,ka)
MG=[('Food','Breakfasts & desserts','Breakfast all day: soft syrniki, choux rings, cheesecake and warm dishes to go with coffee.','საჭმელი','საუზმე და დესერტები','საუზმე მთელი დღე: ნაზი სირნიკები, ხაჭოს რგოლები, ჩიზქეიქი და თბილი კერძები ყავასთან.'),('Hot drinks','Coffee & cocoa','From espresso to a generous latte — coffee to match your mood.','ცხელი სასმელები','ყავა და კაკაო','ესპრესოდან დიდ ლატემდე — ყავა თქვენი განწყობისთვის.'),('Cold drinks','Lemonades & iced coffee','Ice, berries and citrus for a refreshing glass.','ცივი სასმელები','ლიმონათები და ცივი ყავა','ყინული, კენკრა და ციტრუსი — სიგრილე ჭიქაში.'),('Alcohol','Cocktails & wine','Evening light, a beautiful glass and a thoughtfully stocked bar.','ალკოჰოლი','კოქტეილები და ღვინო','საღამოს შუქი, ლამაზი ჭიქა და ყურადღებით შერჩეული ბარი.')]
for i,(label,title,intro,kl,kt,ki) in enumerate(MG):
 for key,en,ka in [('label',label,kl),('title',title,kt),('intro',intro,ki)]:put(f'menuGroups.{i}.{key}',en,ka)
MS=[('Desserts','დესერტები'),('Breakfast all day','საუზმე მთელი დღე'),('Soups','სუპები'),('Coffee','ყავა'),('Tea & sweet comforts','ჩაი და ტკბილი სითბო'),('Coffee & juices','ყავა და წვენები'),('Lemonades & soft drinks','ლიმონათები და გაზიანი სასმელები'),('Wine, prosecco & beer','ღვინო, პროსეკო და ლუდი'),('Cocktails','კოქტეილები')]
_n=0
for _gi,_g in enumerate(SOURCE['menuGroups']):
 for _si,_s in enumerate(_g['sections']):
  put(f'menuGroups.{_gi}.sections.{_si}.title',*MS[_n]);_n+=1
MI=[
('Choux ring with cottage cheese','Choux pastry filled with delicate cottage-cheese cream.\nChoose classic or a flavoured version.','ხაჭოს კრემიანი რგოლი','მოხარშული ცომის რგოლი ნაზი ხაჭოს კრემით.\nკლასიკური ან თქვენთვის სასურველი არომატით.'),
('Chocolate cookie','A rich chocolate cookie packed with chocolate chips.','შოკოლადის ქუქი','მდიდარი შოკოლადის გემო და შოკოლადის ნატეხები.'),
('Date truffles','Dates, coconut, nuts and cocoa, with no added sugar.','ფინიკის კანფეტები','ფინიკი, ქოქოსი, თხილი და კაკაო დამატებული შაქრის გარეშე.'),
('Syrniki','Three tender cottage-cheese pancakes with sour cream and strawberry topping or condensed milk.\nChoose classic or dried apricot.','სირნიკები','სამი ნაზი ხაჭოს ბლინი არაჟნითა და მარწყვის ტოპინგით ან შესქელებული რძით.\nკლასიკური ან გარგარის ჩირით.'),
('Crêpes','Choose classic or salmon.\nServed with sour cream.','ბლინები','კლასიკური ან ორაგულით.\nმიირთმევა არაჟანთან ერთად.'),
('Mac & cheese','Classic, with chicken or with pulled BBQ pork.','Mac & cheese','კლასიკური, ქათმით ან BBQ ღორის დაშლილი ხორცით.'),
('Pumpkin soup with prawns','Warming, fragrant and beautifully balanced.','გოგრის სუპი კრევეტებით','ნოყიერი, არომატული და დაბალანსებული გემოთი.'),
('Espresso / double','A rich coffee shot made with freshly ground beans.','ესპრესო / ორმაგი','ინტენსიური ყავა ახლად დაფქული მარცვლებისგან.'),
('Americano','Espresso topped with hot water for a smooth, lighter cup.','ამერიკანო','ცხელი წყლით განზავებული ესპრესო — მსუბუქი და რბილი.'),
('Cappuccino','Espresso with velvety milk foam.','კაპუჩინო','ესპრესო ხავერდოვანი რძის ქაფით.'),
('Latte','Smooth coffee with a generous amount of warm milk.','ლატე','ნაზი ყავა დიდი რაოდენობით ცხელი რძით.'),
('Flat White','Strong espresso with a thin layer of silky microfoam.','ფლეთ უაითი','ძლიერი ესპრესო აბრეშუმისებრი რძის ქაფის თხელი ფენით.'),
('Irish / Baileys coffee','Coffee with Irish whiskey or Baileys liqueur.','ირლანდიური / Baileys ყავა','ყავა ირლანდიური ვისკით ან Baileys-ის ლიქიორით.'),
('Seasonal tea','Fragrant tea with seasonal fruit and additions.','სეზონური ჩაი','არომატული ჩაი სეზონური ხილითა და დანამატებით.'),
('Herbal / Earl Grey','An herbal blend or classic black tea with bergamot.','მცენარეული / ერლ გრეი','მცენარეული ნაზავი ან კლასიკური შავი ჩაი ბერგამოტით.'),
('Cocoa / hot chocolate','Classic cocoa, with marshmallows, or rich hot chocolate.','კაკაო / ცხელი შოკოლადი','კლასიკური კაკაო, მარშმელოუთი ან სქელი ცხელი შოკოლადი.'),
('Espresso tonic','Espresso and tonic with a light citrus bitterness.','ესპრესო ტონიკი','ესპრესო და ტონიკი ციტრუსის მსუბუქი სიმწარით.'),
('Iced Americano','Classic black coffee over ice.','ცივი ამერიკანო','კლასიკური შავი ყავა ყინულით.'),
('Iced latte','Smooth coffee with cold milk and ice.','ცივი ლატე','ნაზი ყავა ცივი რძითა და ყინულით.'),
('Coffee with ice cream','Refreshing coffee with a scoop of vanilla ice cream.','ყავა ნაყინით','გამაგრილებელი ყავა ვანილის ნაყინის ბურთულით.'),
('Freshly squeezed juice','Natural juice made from fresh fruit.','ახლად გამოწურული წვენი','ნატურალური წვენი ახალი ხილისგან.'),
('Lemonade','Choose a citrus or berry flavour.','ლიმონათი','ციტრუსის ან კენკრის გემოთი.'),
('Milkshake','A creamy milk drink with ice cream.','რძის კოქტეილი','ნაზი რძის სასმელი ნაყინით.'),
('Coca-Cola / Sprite','Classic, Zero or Sprite.','Coca-Cola / Sprite','კლასიკური, Zero ან Sprite.'),
('Schweppes / Red Bull','Refreshing tonic or an energy drink.','Schweppes / Red Bull','გამაგრილებელი ტონიკი ან ენერგეტიკული სასმელი.'),
('Wine, 180 ml','White dry or semi-sweet; red dry or semi-sweet.','ღვინო, 180 მლ','თეთრი მშრალი ან ნახევრად ტკბილი; წითელი მშრალი ან ნახევრად ტკბილი.'),
('Prosecco D.O.C.','Extra Dry, 150 ml, or a 750 ml bottle of Extra Dry / Brut.','პროსეკო D.O.C.','Extra Dry, 150 მლ, ან Extra Dry / Brut-ის 750 მლ ბოთლი.'),
('Heineken / Corona Extra','Beer, 330 ml.','Heineken / Corona Extra','ლუდი, 330 მლ.'),
('Aperol Spritz','Aperol, sparkling wine and light citrus notes.','Aperol Spritz','Aperol, ცქრიალა ღვინო და ციტრუსის მსუბუქი ნოტები.'),
('French 75','Gin, sparkling wine, lemon juice and a touch of sweetness.','French 75','ჯინი, ცქრიალა ღვინო, ლიმონის წვენი და მსუბუქი სიტკბო.'),
('Gin Tonic','The classic pairing of gin and tonic.','ჯინ-ტონიკი','ჯინისა და ტონიკის კლასიკური შეხამება.'),
('Negroni / Bellini','Italian bittersweetness or a light, fruity cocktail.','Negroni / Bellini','იტალიური მომწარო გემო ან მსუბუქი ხილის კოქტეილი.')]
MENU_NEW={
'Сырники':('Syrniki','Three tender cottage-cheese pancakes with sour cream and homemade jam or condensed milk.\nChoose classic or dried apricot.','სირნიკები','სამი ნაზი ხაჭოს ბლინი არაჟნითა და სახლში მომზადებული მურაბით ან შესქელებული რძით.\nკლასიკური ან გარგარის ჩირით.'),
'Блины':('Crêpes','Filled with cottage cheese or chicken.\nServed with sour cream.','ბლინები','ხაჭოთი ან ქათმით.\nმიირთმევა არაჟანთან ერთად.'),
'Борщ':('Borscht','Classic beetroot soup, served hot.','ბორში','კლასიკური ჭარხლის სუპი, ცხელად მიირთმევა.'),
'Irish coffee':('Irish coffee','Coffee with Irish whiskey.','ირლანდიური ყავა','ყავა ირლანდიური ვისკით.'),
'Baileys coffee':('Baileys coffee','Coffee with Baileys liqueur.','Baileys ყავა','ყავა Baileys-ის ლიქიორით.'),
'Травяной чай':('Herbal tea','A fragrant herbal blend.','მცენარეული ჩაი','არომატული მცენარეული ნაზავი.'),
'Эрл грей':('Earl Grey','Classic black tea with bergamot.','ერლ გრეი','კლასიკური შავი ჩაი ბერგამოტით.'),
'Соки в ассортименте':('Juices','Packaged juices, several flavours.','წვენები ასორტიმენტში','შეფუთული წვენები, რამდენიმე გემო.'),
'Coca-Cola, Sprite, Schweppes':('Coca-Cola, Sprite, Schweppes','Classic or Zero, Sprite, Schweppes tonic.','Coca-Cola, Sprite, Schweppes','კლასიკური ან Zero, Sprite, Schweppes ტონიკი.'),
'Red Bull':('Red Bull','Energy drink.','Red Bull','ენერგეტიკული სასმელი.'),
'Газированная вода':('Sparkling water','Sparkling mineral water.','გაზიანი წყალი','გაზიანი მინერალური წყალი.'),
'Негрони':('Negroni','Italian bittersweetness: gin, vermouth and bitter.','Negroni','იტალიური მომწარო გემო: ჯინი, ვერმუტი და ბიტერი.'),
'Беллини':('Bellini','A light, fruity cocktail with prosecco.','Bellini','მსუბუქი ხილის კოქტეილი პროსეკოთი.'),
'Heineken / Corona':('Heineken / Corona Extra','Beer, 330 ml.','Heineken / Corona Extra','ლუდი, 330 მლ.'),
'Вино 180 мл':('Wine, 180 ml','White dry or semi-sweet; red dry or semi-sweet.','ღვინო, 180 მლ','თეთრი მშრალი ან ნახევრად ტკბილი; წითელი მშრალი ან ნახევრად ტკბილი.'),
'Просекко D.O.C.':('Prosecco D.O.C.','Extra Dry, 150 ml, or a 750 ml bottle of Extra Dry.','პროსეკო D.O.C.','Extra Dry, 150 მლ, ან Extra Dry-ის 750 მლ ბოთლი.'),
}
OLD_NAMES=['Творожное колечко', 'Кукис', 'Финиковые конфеты', 'Сырники', 'Блины', 'Mac & cheese', 'Тыквенный суп с креветками', 'Эспрессо / двойной', 'Американо', 'Капучино', 'Латте', 'Flat White', 'Irish / Baileys coffee', 'Сезонный чай', 'Травяной / Эрл грей', 'Какао / горячий шоколад', 'Эспрессо тоник', 'Холодный американо', 'Холодный латте', 'Кофе с мороженым', 'Свежевыжатый сок', 'Лимонад', 'Молочный коктейль', 'Coca-Cola / Sprite', 'Schweppes / Red Bull', 'Вино 180 мл', 'Просекко D.O.C.', 'Heineken / Corona Extra', 'Aperol Spritz', 'French 75', 'Gin Tonic', 'Negroni / Bellini']
MIN=dict(zip(OLD_NAMES,MI))
MIN.update(MENU_NEW)
for gi,g in enumerate(SOURCE['menuGroups']):
 for si,section in enumerate(g['sections']):
  for ii,item in enumerate(section['items']):
   name,desc,kn,kd=MIN[item['name']];put(f'menuGroups.{gi}.sections.{si}.items.{ii}.name',name,kn);put(f'menuGroups.{gi}.sections.{si}.items.{ii}.description',desc,kd)

STATIC=[
('Say Yes — Beauty · Coffee · Bar, Тбилиси','Say Yes — Beauty · Coffee · Bar, Tbilisi','Say Yes — სილამაზე · ყავა · ბარი, თბილისი'),
('К содержимому','Skip to content','შინაარსზე გადასვლა'),('Say Yes — на главную','Say Yes — home','Say Yes — მთავარი'),('Основная навигация','Main navigation','მთავარი ნავიგაცია'),
('О пространстве','Our space','ჩვენი სივრცე'),('Beauty','Beauty','სილამაზე'),('Coffee & bar','Coffee & bar','ყავა და ბარი'),('История','Our story','ისტორია'),('Контакты','Contact','კონტაქტი'),('Записаться','Book a visit','ჩაწერა'),('Открыть меню','Open navigation','მენიუს გახსნა'),('Закрыть меню','Close navigation','მენიუს დახურვა'),('Мобильная навигация','Mobile navigation','მობილური ნავიგაცია'),('Beauty-сервисы','Beauty services','სილამაზის მომსახურება'),('Кофе и меню','Coffee & menu','ყავა და მენიუ'),('Атмосфера','The atmosphere','ატმოსფერო'),('Наша история','Our story','ჩვენი ისტორია'),
('YOUR LITTLE ESCAPE IN TBILISI','YOUR LITTLE ESCAPE IN TBILISI','თქვენი პატარა შესვენება თბილისში'),('to yourself.','to yourself.','საკუთარ თავს.'),('Время для себя','Time for yourself','დრო საკუთარი თავისთვის'),('ТБИЛИСИ, МЕРАБ КОСТАВА 71','TBILISI, 71 MERAB KOSTAVA ST','თბილისი, მერაბ კოსტავას 71'),('Узнать о пространстве','Explore our space','გაიცანით ჩვენი სივრცე'),('SCROLL TO FEEL IT','SCROLL TO FEEL IT','ჩამოჰყევი განწყობას'),
('Кафе-бар Say Yes Beauty Space в Сабуртало','Say Yes Beauty Space café-bar in Saburtalo','Say Yes Beauty Space-ის კაფე-ბარი საბურთალოზე'),('BEAUTY SPACE','BEAUTY SPACE','სილამაზის სივრცე'),('WITH A COFFEE SOUL','WITH A COFFEE SOUL','ყავის სულით'),('Beauty, coffee, care — наши сервисы','Beauty, coffee, care — our services','სილამაზე, ყავა, ზრუნვა — ჩვენი მომსახურება'),('BEAUTY','BEAUTY','სილამაზე'),('COFFEE','COFFEE','ყავა'),('CARE','CARE','ზრუნვა'),('ЭСТЕТИКА. ЗАБОТА. ВАШ РИТМ.','AESTHETICS. CARE. YOUR RHYTHM.','ესთეტიკა. ზრუნვა. თქვენი რიტმი.'),
('To new beauty, coffee and inspiration','To new beauty, coffee and inspiration','ახალი სილამაზის, ყავისა და შთაგონებისკენ'),('TO NEW BEAUTY','TO NEW BEAUTY','ახალი სილამაზისკენ'),('AND INSPIRATION','AND INSPIRATION','და შთაგონებისკენ'),('Приостановить бегущую строку','Pause the moving text','მოძრავი ტექსტის შეჩერება'),('Запустить бегущую строку','Resume the moving text','მოძრავი ტექსტის გაგრძელება'),
('01 / О ПРОСТРАНСТВЕ','01 / OUR SPACE','01 / ჩვენი სივრცე'),('BEAUTY IS A FEELING','BEAUTY IS A FEELING','სილამაზე შეგრძნებაა'),('Панорамные окна и интерьер Say Yes','Panoramic windows and the Say Yes interior','პანორამული ფანჯრები და Say Yes-ის ინტერიერი'),('stay a little longer.','stay a little longer.','ცოტა ხნით დარჩით.'),('Терраса Say Yes','The Say Yes terrace','Say Yes-ის ტერასა'),('БОЛЬШЕ, ЧЕМ САЛОН','MORE THAN A SALON','სალონზე მეტი'),('Ваше место.','Your place.','თქვენი ადგილი.'),('Ваш','Your','თქვენი'),('ритм.','rhythm.','რიტმი.'),('Давайте знакомиться','Let’s get to know each other','მოდით, გავიცნოთ ერთმანეთი'),
('02 / BEAUTY SPACE','02 / BEAUTY SPACE','02 / სილამაზის სივრცე'),('ВАШЕ ЛИЧНОЕ ВРЕМЯ','A MOMENT JUST FOR YOU','დრო მხოლოდ თქვენთვის'),('ПОЗАБОТИМСЯ О ВАС','LET US TAKE CARE OF YOU','ჩვენ ვიზრუნებთ თქვენზე'),('Красота','Beauty','სილამაზე'),('в вашем','with your','თქვენი'),('характере.','character.','ხასიათით.'),('Выбрать время','Choose a time','დროის არჩევა'),('Для женщин, мужчин и детей','For women, men and children','ქალებისთვის, კაცებისა და ბავშვებისთვის'),('Консультация бесплатно ↗','Free consultation ↗','უფასო კონსულტაცია ↗'),('Консультация бесплатно.','Consultations are free.','კონსულტაცია უფასოა.'),
('03 / COFFEE & BAR','03 / COFFEE & BAR','03 / ყავა და ბარი'),('Можно просто','You can just','უბრალოდ'),('на кофе.','come for coffee.','ყავაზეც.'),('Что сегодня в меню?','What’s on the menu?','რა გვაქვს მენიუში?'),('Лимонады и коктейли Say Yes','Say Yes lemonades and cocktails','Say Yes-ის ლიმონათები და კოქტეილები'),('something','something','რაღაც'),('good is brewing.','good is brewing.','კარგი მზადდება.'),('Завтраки, кофе и тёплые блюда в Say Yes','Breakfasts, coffee and warm dishes at Say Yes','საუზმე, ყავა და თბილი კერძები Say Yes-ში'),('a little','a little','პატარა'),('coffee break ↗','coffee break ↗','ყავის შესვენება ↗'),('Кофе и завтрак на террасе Say Yes','Coffee and breakfast on the Say Yes terrace','ყავა და საუზმე Say Yes-ის ტერასაზე'),('NO APPOINTMENT','NO APPOINTMENT','წინასწარი ჩაწერა'),('NEEDED','NEEDED','არ გჭირდებათ'),
('04 / НАШЕ МЕНЮ','04 / OUR MENU','04 / ჩვენი მენიუ'),('ВКУСНО ДО ПОСЛЕДНЕЙ ДЕТАЛИ','DELICIOUS IN EVERY DETAIL','გემრიელი ყოველ დეტალში'),('Сначала взгляд.','First, a look.','ჯერ შეხედავ.'),('Потом —','Then —','შემდეგ —'),('ещё кусочек.','one more bite.','კიდევ ერთი ლუკმა.'),('Категории меню','Menu categories','მენიუს კატეგორიები'),('Цены в грузинских лари · GEL','Prices in Georgian lari · GEL','ფასები ქართულ ლარში · GEL'),('BEAUTY TASTES GOOD.','BEAUTY TASTES GOOD.','სილამაზეს კარგი გემო აქვს.'),
('05 / INSIDE SAY YES','05 / INSIDE SAY YES','05 / Say Yes-ის სივრცე'),('ОСТАНЬТЕСЬ ЧУТЬ ДОЛЬШЕ','STAY A LITTLE LONGER','დარჩით ცოტა ხნით'),('Создано','Made','შექმნილია'),('с душой.','with soul.','გულით.'),
('06 / НАША ИСТОРИЯ','06 / OUR STORY','06 / ჩვენი ისტორია'),('ИЗ ИДЕИ — В ЖИВОЕ КОМЬЮНИТИ','FROM AN IDEA TO A COMMUNITY','იდეიდან — ცოცხალ საზოგადოებამდე'),('За каждым «да» —','Behind every yes —','ყოველი „კის“ მიღმა —'),('своя история.','a story.','საკუთარი ისტორია.'),('СЛОВО ОСНОВАТЕЛЯ','FROM OUR FOUNDER','დამფუძნებლის სიტყვა'),('Ирина Гвоздева — основатель Say Yes','Irina Gvozdeva — founder of Say Yes','ირინა გვოზდევა — Say Yes-ის დამფუძნებელი'),('with love,','with love,','სიყვარულით,'),('Irina','Irina','ირინა'),
('07 / TAKE IT HOME','07 / TAKE IT HOME','07 / წაიღე თან'),('ЗАБОТА ПРОДОЛЖАЕТСЯ','THE CARE CONTINUES','ზრუნვა გრძელდება'),('Немного Say Yes.','A little Say Yes.','ცოტა Say Yes.'),('С собой.','To take home.','თქვენთან ერთად.'),('Подобрать с нами','Let us help you choose','შეარჩიეთ ჩვენთან ერთად'),('market','market','მაღაზია'),
('Интерьер кафе-бара Say Yes','The Say Yes café-bar interior','Say Yes-ის კაფე-ბარის ინტერიერი'),('08 / SEE YOU SOON','08 / SEE YOU SOON','08 / შეხვედრამდე'),('Заглядывайте.','Come on in.','შემოგვიარეთ.'),('Вам здесь','You’re always','აქ ყოველთვის'),('рады.','welcome.','გელოდებიან.'),('Тбилиси, Мераб Костава, 71','71 Merab Kostava Street, Tbilisi','თბილისი, მერაბ კოსტავას ქუჩა 71'),('1 минута от м. «Технический университет»','1 minute from Technical University metro','მეტრო „ტექნიკური უნივერსიტეტიდან“ 1 წუთში'),('with love, Say Yes team ♡','with love, the Say Yes team ♡','სიყვარულით, Say Yes-ის გუნდი ♡'),('Say Yes — наверх','Say Yes — back to top','Say Yes — ზემოთ დაბრუნება'),('ТБИЛИСИ, САБУРТАЛО','TBILISI, SABURTALO','თბილისი, საბურთალო'),('ВАШЕ ВНУТРЕННЕЕ «ДА».','YOUR INNER YES.','თქვენი შინაგანი „კი“.'),('НАВЕРХ ↑','BACK TO TOP ↑','ზემოთ ↑'),('Закрыть','Close','დახურვა'),('Предыдущее фото','Previous photo','წინა ფოტო'),('Следующее фото','Next photo','შემდეგი ფოტო'),('Выбрать язык','Choose language','ენის არჩევა'),('Открыть фото:','Open photo:','ფოტოს გახსნა:'),('BEAUTY / SAY YES','BEAUTY / SAY YES','სილამაზე / SAY YES')]
for ru,en,ka in STATIC:pair(ru,en,ka)
# The quote in HTML is displayed without the outer quotation marks.
q=clean(SOURCE['founder']['quote']);pair(q.strip('"'),CATALOG[q]['en'].strip('"'),CATALOG[q]['ka'].strip('"'))
for i,v in enumerate(SOURCE['moodGallery']):pair('Открыть фото: '+v['title'],'Open photo: '+CATALOG[clean(v['title'])]['en'],'ფოტოს გახსნა: '+CATALOG[clean(v['title'])]['ka'])
RU_OVERRIDES={'YOUR LITTLE ESCAPE IN TBILISI':'ВАША ПАУЗА В РИТМЕ ТБИЛИСИ','to yourself.':'для себя.','BEAUTY SPACE':'ПРОСТРАНСТВО КРАСОТЫ','WITH A COFFEE SOUL':'С КОФЕЙНОЙ ДУШОЙ','BEAUTY':'КРАСОТА','COFFEE':'КОФЕ','CARE':'ЗАБОТА','SCROLL TO FEEL IT':'ПОЧУВСТВУЙТЕ АТМОСФЕРУ','TO NEW BEAUTY':'НОВОЙ КРАСОТЕ','AND INSPIRATION':'И ВДОХНОВЕНИЮ','BEAUTY IS A FEELING':'КРАСОТА — ЭТО ОЩУЩЕНИЕ','stay a little longer.':'останьтесь чуть дольше.','something':'что-то','good is brewing.':'хорошее готовится.','a little':'маленькая','coffee break ↗':'кофейная пауза ↗','NO APPOINTMENT':'МОЖНО БЕЗ','NEEDED':'ЗАПИСИ','BEAUTY TASTES GOOD.':'У КРАСОТЫ ЕСТЬ ВКУС.','with love,':'с любовью,','Irina':'Ирина','with love, Say Yes team ♡':'с любовью, команда Say Yes ♡'}
EXTRAS=[
('Моменты Say Yes: работа мастеров, волосы и макияж','Say Yes moments: our team at work, hair and makeup','Say Yes-ის მომენტები: ოსტატების მუშაობა, თმა და მაკიაჟი'),
('Воспроизвести видео','Play video','ვიდეოს ჩართვა'),('Приостановить видео','Pause video','ვიდეოს შეჩერება'),('Смотреть видео','Watch the film','ვიდეოს ნახვა'),('Пауза','Pause','პაუზა'),
('BEAUTY / В ДВИЖЕНИИ','BEAUTY / IN MOTION','სილამაზე / მოძრაობაში'),('НАСТОЯЩИЕ МОМЕНТЫ SAY YES','REAL SAY YES MOMENTS','Say Yes-ის ნამდვილი მომენტები'),('Не только красиво.','More than beautiful.','მხოლოდ ლამაზი კი არა.'),('По-настоящему.','Truly yours.','ნამდვილი.'),('Посмотрите, как мы работаем, и найдите вдохновение для своего следующего визита.','See our craft in action and find inspiration for your next visit.','ნახეთ ჩვენი მუშაობის პროცესი და იპოვეთ შთაგონება შემდეგი ვიზიტისთვის.'),
('За красивым результатом','Behind the result','ლამაზი შედეგის მიღმა'),('Внимание к деталям и работа нашей команды.','Careful details and our team’s craft.','დეტალებისადმი ყურადღება და ჩვენი გუნდის შრომა.'),('В движении','In motion','მოძრაობაში'),('Форма, текстура и лёгкость готовой укладки.','Shape, texture and the lightness of a finished style.','ფორმა, ტექსტურა და დასრულებული ვარცხნილობის სიმსუბუქე.'),('Смелость быть собой','Dare to be yourself','გამბედაობა, იყო საკუთარი თავი'),('Выразительный образ и творческий подход к макияжу.','Expressive looks and a creative approach to makeup.','გამომხატველი იერი და შემოქმედებითი მიდგომა მაკიაჟისადმი.'),('Выбрать своего мастера','Find your stylist','აირჩიეთ თქვენი ოსტატი'),('Мастера и свободное время — в онлайн-записи.','Explore our team and available times in online booking.','ოსტატები და თავისუფალი დროები — ონლაინ ჩაწერის გვერდზე.'),
('ГОСТИ О SAY YES','GUESTS ON SAY YES','სტუმრები Say Yes-ზე'),('СЛОВА, КОТОРЫЕ ГРЕЮТ','WORDS THAT STAY WITH US','სიტყვები, რომლებიც გვათბობს'),('Возвращаются','They come back','ბრუნდებიან'),('за эмоциями.','for the emotions.','ემოციებისთვის.'),('Коротко о том, что отмечают наши гости. Это пересказ реальных отзывов; полный текст — по ссылке на источник.','A brief summary of real guest reviews. These are editorial summaries; follow the source links for the full original reviews.','ჩვენი სტუმრების რეალური შეფასებების მოკლე შეჯამება. ეს გადმოცემული შინაარსია; სრული ორიგინალი იხილეთ წყაროს ბმულზე.'),
('Отмечает внимательную работу Юлии, результат и доброжелательную атмосферу.','Praises Yulia’s attentive work, the result and the welcoming atmosphere.','აღნიშნავს იულიას ყურადღებიან მუშაობას, შედეგსა და კეთილგანწყობილ გარემოს.'),('Хвалит кофе, удобство визита с ребёнком и стрижку чёлки.','Enjoyed the coffee, a child-friendly visit and a fringe trim.','აქებს ყავას, ბავშვთან ერთად ვიზიტის კომფორტსა და ჩოლკის შეჭრას.'),('Рассказывает об удачном окрашивании и тщательной работе колориста.','Describes a successful colour appointment and the colourist’s careful work.','წერს წარმატებულ შეღებვასა და კოლორისტის გულდასმით მუშაობაზე.'),
('Мария Иса','Maria Isa','მარია ისა'),('Ольга Кучерова','Olga Kucherova','ოლგა კუჩეროვა'),('Виктория С.','Victoria S.','ვიქტორია ს.'),('Читать оригинал ↗','Read the original ↗','ორიგინალის ნახვა ↗'),('Яндекс · 15.08.2026','Yandex · 15.08.2026','Yandex · 15.08.2026'),('Яндекс · 19.05.2026','Yandex · 19.05.2026','Yandex · 19.05.2026'),('Яндекс · 19.09.2025','Yandex · 19.09.2025','Yandex · 19.09.2025'),
('Отзывы','Reviews','შეფასებები'),('01 / УСЛУГИ','01 / SERVICES','01 / სერვისები'),('Запись онлайн','Book online','ონლაინ ჯავშანი'),('Записаться онлайн','Book online','ონლაინ ჯავშანი'),('Выберите мастера и время','Choose your specialist and time','აირჩიეთ სპეციალისტი და დრო'),('Меню бара','Bar menu','ბარის მენიუ'),('Кофе, десерты, завтраки','Coffee, desserts, breakfast','ყავა, დესერტები, საუზმე'),('Открыть Google Maps','Open Google Maps','Google Maps-ის გახსნა'),('Построить маршрут','Get directions','მარშრუტის დაგეგმვა'),('Ежедневно · 10:00–21:00','Every day · 10:00–21:00','ყოველდღე · 10:00–21:00'),('Say Yes на карте Google','Say Yes on Google Maps','Say Yes Google-ის რუკაზე'),('Карта: Тбилиси, Мераб Костава, 71','Map: 71 Merab Kostava Street, Tbilisi','რუკა: თბილისი, მერაბ კოსტავას ქუჩა 71')]
for ru,en,ka in EXTRAS:pair(ru,en,ka)
for ru,en,ka in [
 ('лет в beauty-индустрии','years in the beauty industry','წელი beauty ინდუსტრიაში'),
 ('пространства за нашу историю','spaces across our story','სივრცე ჩვენი ისტორიის განმავლობაში'),
 ('направлений beauty-услуг','beauty service categories','სილამაზის სერვისის მიმართულება'),
 ('позиции в меню кафе-бара','items on the café-bar menu','პოზიცია კაფე-ბარის მენიუში'),
]:pair(ru,en,ka)
for ru,en,ka in [
 ('Реальные отзывы гостей с Google Maps и Яндекса. Если отзыв сокращён, пропуск отмечен многоточием.','Real guest reviews from Google Maps and Yandex. Where a review is shortened, the cut is marked with an ellipsis.','სტუმრების რეალური შეფასებები Google Maps-იდან და Yandex-იდან. თუ შეფასება შემოკლებულია, გამოტოვებული ადგილი მრავალწერტილით არის აღნიშნული.'),
 ('Все отзывы ↗','All reviews ↗','ყველა შეფასება ↗'),
 ('Яндекс','Yandex','Yandex'),
 ('Предыдущие отзывы','Previous reviews','წინა შეფასებები'),
 ('Следующие отзывы','Next reviews','შემდეგი შეფასებები'),
 ('Отзывы гостей','Guest reviews','სტუმრების შეფასებები'),
]:pair(ru,en,ka)
for ru,en,ka in [
 ('Все отзывы Say Yes на Google ↗','All Say Yes reviews on Google ↗','Say Yes-ის ყველა შეფასება Google-ზე ↗'),
 ('Все отзывы Say Yes на Яндексе ↗','All Say Yes reviews on Yandex ↗','Say Yes-ის ყველა შეფასება Yandex-ზე ↗'),
]:pair(ru,en,ka)
for ru,en,ka in [
 ('Оставить отзыв на Google','Leave a review on Google','დატოვეთ შეფასება Google-ზე'),
 ('Оставить отзыв на Яндексе','Leave a review on Yandex','დატოვეთ შეფასება Yandex-ზე'),
]:pair(ru,en,ka)
for ru,en,ka in [
 ('ВАШ РИТМ','YOUR RHYTHM','თქვენი რიტმი'),
 ('для себя','for yourself','საკუთარ თავს'),
 ('Красота, кофе, забота — Say Yes','Beauty, coffee, care — Say Yes','სილამაზე, ყავა, ზრუნვა — Say Yes'),
 ('Красота. Кофе. Забота. И время только для вас.','Beauty. Coffee. Care. And time just for you.','სილამაზე. ყავა. ზრუნვა. და დრო მხოლოდ თქვენთვის.'),
 ('или напишите','or message us','ან მოგვწერეთ'),
 ('Собачка породы мальтипу','A maltipoo dog','მალტიპუს ჯიშის ძაღლი'),
 ('01 / BEAUTY SPACE','01 / BEAUTY SPACE','01 / სილამაზის სივრცე'),
 ('02 / О ПРОСТРАНСТВЕ','02 / OUR SPACE','02 / ჩვენი სივრცე'),
]:pair(ru,en,ka)
for ru,en,ka in [
 ('КРАСОТА','BEAUTY','სილამაზე'),
 ('КОФЕ','COFFEE','ყავა'),
 ('ЗАБОТА','CARE','ზრუნვა'),
]:pair(ru,en,ka)
for ru,en,ka in [
 ('Читать целиком','Read the full review','წაიკითხეთ სრულად'),
 ('Показать все отзывы','Show all reviews','ყველა შეფასების ჩვენება'),
]:pair(ru,en,ka)

# CRM price list for the services popovers (names/categories come from services-crm.json)
from services_tr import SERVICES as _SRV,CATEGORIES as _CAT,UI as _UI
for _k,(_en,_ka) in {**_SRV,**_CAT}.items():
 if clean(_k) not in CATALOG:pair(_k,_en,_ka)
for _ru,_en,_ka in _UI:pair(_ru,_en,_ka)

for _ru,_en,_ka in [('Всё для вас','Everything for you','ყველაფერი თქვენთვის'),('Ваш новый ритуал','Your new ritual','თქვენი ახალი რიტუალი'),('Лица Say Yes','The faces of Say Yes','Say Yes-ის სახეები')]:pair(_ru,_en,_ka)

for _ru,_en,_ka in [
 ('Анонимно','Anonymously','ანონიმურად'),
 ('Напишите, что понравилось или что стоит улучшить. Имя, телефон и адрес мы не спрашиваем и не сохраняем. Сообщение прочитает только основатель студии Ирина.','Tell us what you liked or what we could improve. We do not ask for or keep your name, phone or address. Only Irina, the studio founder, will read your message.','დაწერეთ, რა მოგეწონათ ან რა შეიძლება გავაუმჯობესოთ. სახელს, ტელეფონს და მისამართს არ ვითხოვთ და არ ვინახავთ. შეტყობინებას მხოლოდ სტუდიის დამფუძნებელი ირინა წაიკითხავს.'),
 ('О чём сообщение','What is it about','რას ეხება შეტყობინება'),
 ('Идея','Idea','იდეა'),('Сервис','Service','სერვისი'),('Спасибо','Thank you','მადლობა'),('Другое','Other','სხვა'),
 ('Ваше сообщение','Your message','თქვენი შეტყობინება'),
 ('Отправить анонимно','Send anonymously','ანონიმურად გაგზავნა'),
 ('Если хотите получить ответ, оставьте контакт в тексте сообщения. Это ваш выбор.','If you would like a reply, leave your contact in the message. That is your choice.','თუ პასუხი გსურთ, დატოვეთ საკონტაქტო ინფორმაცია შეტყობინების ტექსტში. ეს თქვენი არჩევანია.'),
 ('Спасибо!','Thank you!','მადლობა!'),
 ('Сообщение отправлено основателю студии Ирине. Оно анонимное.','Your message has been sent to Irina, the studio founder. It is anonymous.','შეტყობინება სტუდიის დამფუძნებელ ირინას გაეგზავნა. ის ანონიმურია.'),
 ('Напишите хотя бы пару предложений.','Please write at least a couple of sentences.','დაწერეთ მინიმუმ რამდენიმე წინადადება.'),
 ('Отправляем…','Sending…','იგზავნება…'),
 ('Не получилось отправить. Попробуйте ещё раз чуть позже.','Could not send. Please try again a little later.','გაგზავნა ვერ მოხერხდა. სცადეთ ცოტა ხანში.'),
]:pair(_ru,_en,_ka)

pair('Оставить отзыв анонимно','Leave an anonymous review','დატოვეთ ანონიმური შეფასება')

# Reels block and new photo captions
for _ru,_en,_ka in [
 ('SAY YES / В КАДРЕ','SAY YES / ON CAMERA','SAY YES / კადრში'),
 ('БЫТЬ СОБОЙ','BE YOURSELF','იყავი საკუთარი თავი'),
 ('НАСТОЯЩИЕ МОМЕНТЫ','REAL MOMENTS','რეალური მომენტები'),
 ('Загляните','Step','შემოიხედეთ'),
 ('внутрь.','inside.','შიგნით.'),
 ('Так проходит день в Say Yes: работа мастеров, кофе за соседним столиком и люди, которые возвращаются снова.','This is a day at Say Yes: our masters at work, coffee at the next table and people who keep coming back.','ასე მიდის დღე Say Yes-ში: ოსტატების მუშაობა, ყავა გვერდით მაგიდასთან და ადამიანები, რომლებიც ისევ და ისევ ბრუნდებიან.'),
 ('Say Yes: пространство, мастера и гости','Say Yes: the space, the masters and the guests','Say Yes: სივრცე, ოსტატები და სტუმრები'),
 ('Say Yes: уход и макияж','Say Yes: care and make-up','Say Yes: მოვლა და მაკიაჟი'),
 ('тёплый бар, чёрный потолок и мягкий свет','a warm bar, black ceiling and soft light','თბილი ბარი, შავი ჭერი და რბილი განათება'),
 ('стойка с плиткой','the tiled counter','კაფელიანი დახლი'),
 ('светлая плитка, дерево и живые цветы','light tiles, wood and fresh flowers','ღია კაფელი, ხე და ცოცხალი ყვავილები'),
 ('кофе с собой','coffee to go','ყავა თან წასაღებად'),
 ('вход с улицы Костава, меню у двери','the entrance from Kostava street, the menu by the door','შესასვლელი კოსტავას ქუჩიდან, მენიუ კართან'),
 ('утро за стойкой','morning at the counter','დილა დახლთან'),
 ('место, где можно поработать с кофе','a place to work with a coffee','ადგილი, სადაც ყავით შეგიძლიათ იმუშაოთ'),
 ('Мераб Костава, 71','Merab Kostava, 71','მერაბ კოსტავა, 71'),
 ('колоннада старого дома в Сабуртало','the colonnade of an old house in Saburtalo','ძველი სახლის კოლონადა საბურთალოზე'),
 ('Открыть фото: тёплый бар, чёрный потолок и мягкий свет','Open photo: a warm bar, black ceiling and soft light','ფოტოს გახსნა: თბილი ბარი, შავი ჭერი და რბილი განათება'),
]:pair(_ru,_en,_ka)
for _ru,_en,_ka in [('бар как сцена','the bar as a stage','ბარი როგორც სცენა')]:pair(_ru,_en,_ka)
for _ru,_en,_ka in [
 ('Открыть фото: Мераб Костава, 71','Open photo: Merab Kostava, 71','ფოტოს გახსნა: მერაბ კოსტავა, 71'),
 ('Открыть фото: кофе с собой','Open photo: coffee to go','ფოტოს გახსნა: ყავა თან წასაღებად'),
 ('Открыть фото: стойка с плиткой','Open photo: the tiled counter','ფოტოს გახსნა: კაფელიანი დახლი'),
 ('Открыть фото: утро за стойкой','Open photo: morning at the counter','ფოტოს გახსნა: დილა დახლთან'),
]:pair(_ru,_en,_ka)

pair('место, куда вы захотите возвращаться','a place you will want to come back to','ადგილი, სადაც დაბრუნება მოგინდებათ')
pair('Take a pause.','Take a pause.','დაისვენეთ.')

# "from" prices in the service lists
import json as _json
for _s in _json.load(open(ROOT/'services-crm.json',encoding='utf8')):
 for _g in _s['groups']:
  for _i in _g['items']:
   if _i['price']>0:pair(f"от {_i['price']} gel",f"from {_i['price']} gel",f"{_i['price']} gel-დან")

pair('Будем рады','We would be glad','მოხარულები ვიქნებით')
pair('с вами','to','თქვენთან')
pair('познакомиться.','meet you.','გაგიცნობთ.')
pair('От основателя','From the founder','დამფუძნებლისგან')
pair('Навигация в подвале','Footer navigation','ნავიგაცია ფუტერში')
pair('Записаться онлайн','Book online','ონლაინ ჩაწერა')

pair('Подарочный','Gift','სასაჩუქრე')
pair('сертификат.','card.','სერტიფიკატი.')
pair('Идеальная идея подарка: сертификат Say Yes для себя или для близких.','The perfect gift idea: a Say Yes gift certificate, for yourself or your loved ones.','იდეალური საჩუქარი: Say Yes-ის სასაჩუქრე სერტიფიკატი საკუთარი თავისთვის ან საყვარელი ადამიანებისთვის.')
pair('Можно оформить онлайн или в студии. Им можно оплатить не только услуги, но и подарки, уход за волосами и напитки в нашем баре.','Available online or in our studio. It can be used not only for services, but also for gifts, hair care products and drinks at our bar.','შეგიძლიათ შეიძინოთ ონლაინ ან ჩვენს სტუდიაში. მისით შეიძლება არა მხოლოდ მომსახურების, არამედ საჩუქრების, თმის მოვლის საშუალებებისა და ბარის სასმელების გადახდაც.')
pair('Заказать сертификат','Order a gift card','სერტიფიკატის შეკვეთა')

pair('Подарочный сертификат Say Yes','Say Yes gift certificate','Say Yes-ის სასაჩუქრე სერტიფიკატი')
pair('Подарочный сертификат Say Yes: это подарок','Say Yes gift certificate: this is a gift','Say Yes-ის სასაჩუქრე სერტიფიკატი: ეს საჩუქარია')

pair('Стиль','Style','სტილი')
for _cat in ['Окрашивание волос','Долговременная завивка волос','Укладка волос','Уход за волосами и кожей головы']:
 _t=CATALOG[clean(_cat)];pair(_cat+' (от)',_t['en']+' (from)',_t['ka']+' (-დან)')

# nutrition per 100 g
for _ru,_en,_ka in [('На 100 г: ~54–92 ккал (в среднем ~73) · Б ~4–6 г · Ж ~2–4 г · У ~5–8 г', 'Per 100 g: ~54–92 kcal (avg. ~73) · protein ~4–6 g · fat ~2–4 g · carbs ~5–8 g', '100 გ-ზე: ~54–92 კკალ (საშ. ~73) · ცილა ~4–6 გ · ცხიმი ~2–4 გ · ნახშირწყალი ~5–8 გ'), ('На 100 г: Б ~5–8 г · Ж ~3–8 г · У ~8–12 г', 'Per 100 g: protein ~5–8 g · fat ~3–8 g · carbs ~8–12 g', '100 გ-ზე: ცილა ~5–8 გ · ცხიმი ~3–8 გ · ნახშირწყალი ~8–12 გ'), ('Классические, на 100 г: Б ~9–11 г · Ж ~5–7 г · У ~25–35 г', 'Classic, per 100 g: protein ~9–11 g · fat ~5–7 g · carbs ~25–35 g', 'კლასიკური, 100 გ-ზე: ცილა ~9–11 გ · ცხიმი ~5–7 გ · ნახშირწყალი ~25–35 გ'), ('С курагой, на 100 г: Б ~8–10 г · Ж ~4–6 г · У ~30–40 г', 'With dried apricot, per 100 g: protein ~8–10 g · fat ~4–6 g · carbs ~30–40 g', 'ჩირით (გარგარი), 100 გ-ზე: ცილა ~8–10 გ · ცხიმი ~4–6 გ · ნახშირწყალი ~30–40 გ'), ('С курицей, на 100 г: 186 ккал · Б 9,4 г · Ж 7,6 г · У 19,8 г', 'With chicken, per 100 g: 186 kcal · protein 9.4 g · fat 7.6 g · carbs 19.8 g', 'ქათმით, 100 გ-ზე: 186 კკალ · ცილა 9,4 გ · ცხიმი 7,6 გ · ნახშირწყალი 19,8 გ'), ('С творогом, на 100 г: Б ~10–13 г · Ж ~10–15 г · У ~30–40 г', 'With cottage cheese, per 100 g: protein ~10–13 g · fat ~10–15 g · carbs ~30–40 g', 'ხაჭოთი, 100 გ-ზე: ცილა ~10–13 გ · ცხიმი ~10–15 გ · ნახშირწყალი ~30–40 გ')]:pair(_ru,_en,_ka)
