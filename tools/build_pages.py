#!/usr/bin/env python3
"""books.json থেকে প্রতিটি বইয়ের আলাদা পাতা (/b/<slug>/), /books/, /track/, হোম ও 404 বানায়।
চালানোর নিয়ম: python3 tools/build_pages.py   (NOINDEX = False করলে গুগলে ঢোকার অনুমতি দেয়)"""
import json,os,html
NOINDEX=False  # গুগল সূচিতে নেবে (আবার বন্ধ করতে True)
TODAY='2026-12-27'
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS=json.load(open(os.path.join(ROOT,'books.json'),encoding='utf-8'))
BN="০১২৩৪৫৬৭৮৯"
bn=lambda s:str(s).translate({ord(str(i)):BN[i] for i in range(10)})
e=html.escape
SHELL='''<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{robots}
<link rel="canonical" href="https://antahnagar.com{path}">
<meta property="og:type" content="{ogt}"><meta property="og:site_name" content="আন্তঃনগর"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://antahnagar.com{img}"><meta property="og:url" content="https://antahnagar.com{path}">
<meta name="theme-color" content="#2c2a55"><link rel="icon" href="/logo-icon.png"><link rel="apple-touch-icon" href="/logo-icon-192.png"><link rel="manifest" href="/manifest.webmanifest">{ld}
<script>window.ND_PAGE="{page}";window.ND_BOOK="{slug}";</script></head><body>
<div class="ann">🖋️ প্রতিটি বইয়ের সাথে <b>লেখকের অটোগ্রাফ</b> ও <b>নিজ হাতে লেখা চিঠি</b></div>
<header class="hd"><div class="row">
 <a class="brand" href="/"><img class="lg" src="/logo-ticket-480.webp" width="108" height="36" alt="আন্তঃনগর"></a>
 <nav class="nav"><a href="/">হোম</a><a href="/books/">সব বই</a><a href="/track/">অর্ডার ট্র্যাক</a></nav>
 <div class="search"><form id="sf" autocomplete="off"><input id="q" placeholder="বই খুঁজুন…" aria-label="খুঁজুন"><button>খুঁজুন</button></form><div class="sug" id="sug"></div></div>
 <button class="bag" id="bagb" aria-label="ব্যাগ"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 8h14l-1.2 11H6.2z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg><i id="bagn"></i></button>
</div></header>
<main id="app">{noscript}</main>
<footer><div class="wrap fx">
<div class="f1"><span class="fl"><img src="/logo-ticket-480.webp" width="240" height="80" alt="আন্তঃনগর" loading="lazy"></span><p>আন্তঃনগর: আরিফ খন্দকারের বইয়ের নিজস্ব দোকান। পছন্দের বই বেছে অর্ডার দিন, বই হাতে পেয়ে দাম মেটান।</p></div>
<div class="fc"><h4>বই</h4><a href="/books/">সব বই</a><a href="/books/#ebooks">ই-বুক</a><a href="/author/">লেখক পরিচিতি</a><a href="/genre/thriller/">থ্রিলার</a><a href="/genre/romantic/">রোমান্টিক</a><a href="/genre/novel/">উপন্যাস</a><a href="/genre/poetry/">কাব্যগ্রন্থ</a></div>
<div class="fc"><h4>আন্তঃনগর</h4><a href="/#how">কীভাবে অর্ডার করবেন</a><a href="/track/">অর্ডার ট্র্যাক</a><a href="/help/">সাহায্য ও প্রশ্নোত্তর</a><a href="https://arifkhandaker.com/" rel="noopener">লেখকের সাইট</a></div>
<div class="fc"><h4>যোগাযোগ</h4><a href="tel:+8801823818887">📞 ০১৮২৩৮১৮৮৮৭</a><a href="https://wa.me/8801823818887" rel="noopener">💬 হোয়াটসঅ্যাপ</a><a href="https://antahnagar.com/">🌐 antahnagar.com</a></div>
<div class="fq"><div><b>ফোনে ইনস্টল করুন</b><small>হোম স্ক্রিনে রাখলেই অ্যাপের মতো খুলবে</small><button type="button" id="fi">আমাকে ইনস্টল করুন</button></div></div>
<div class="fqr"><img src="/qr.svg" width="96" height="96" alt="আন্তঃনগরের QR কোড" loading="lazy"><div><b>স্ক্যান করে আন্তঃনগরে আসুন</b><small>বন্ধুকে দেখান বা ফোনের ক্যামেরা দিয়ে স্ক্যান করুন</small></div></div>
<div class="fb">© ২০২৬ আন্তঃনগর · লেখক আরিফ খন্দকার · সর্বস্বত্ব সংরক্ষিত</div></div></footer>
<nav class="bnav"><a href="/" data-t="home"><b>⌂</b>হোম</a><a href="/books/" data-t="books"><b>▤</b>সব বই</a><a href="#" id="bn-bag"><b>🛍</b>ব্যাগ</a><a href="/track/" data-t="track"><b>🚚</b>ট্র্যাক</a></nav>
<div class="inst" id="inst"><img src="/logo-icon-96.webp" width="30" height="30" alt=""><div><b>ইনস্টল করুন</b><small>ফোনের হোম স্ক্রিনে আন্তঃনগর</small></div><button type="button" class="ix" aria-label="বন্ধ করুন">✕</button><span class="tm"></span></div>
<a class="wafab" id="wafab" href="https://wa.me/8801823818887?text=%E0%A6%A8%E0%A7%80%E0%A6%B2%20%E0%A6%A6%E0%A6%B0%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%BE%20%E0%A6%B8%E0%A6%BE%E0%A6%87%E0%A6%9F%20%E0%A6%A5%E0%A7%87%E0%A6%95%E0%A7%87%20%E0%A6%AC%E0%A6%B2%E0%A6%9B%E0%A6%BF" target="_blank" rel="noopener" aria-label="WhatsApp-এ কথা বলুন"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-2.9-.4-4.1-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.6.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.1 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7s1.8 2.8 4.4 3.9c1.6.7 2.3.7 3.1.6.5-.1 1.5-.6 1.7-1.2s.2-1.1.2-1.2-.2-.2-.5-.4z"/></svg></a>
<div class="ov" id="ov"></div><div class="sheet" id="sheet"></div><div class="rd" id="rd"></div><div class="toast" id="toast"></div>
<link rel="stylesheet" href="/style.css?v=46"><script src="/config.js?v=13"></script><script src="/app.js?v=40"></script></body></html>'''
def write(path,**k):
    d=os.path.join(ROOT,path.strip('/'));os.makedirs(d,exist_ok=True)
    k.setdefault('slug','');k.setdefault('ld','');k.setdefault('noscript','');k.setdefault('ogt','website');k.setdefault('img','/logo-wide.png')
    k['robots']='\n<meta name="robots" content="noindex,nofollow">' if (NOINDEX or k.pop('noidx',False)) else ''
    k['path']=path if path.endswith('/') else path+'/'
    out=SHELL.format(**k)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(out)
home_desc='আন্তঃনগরে আরিফ খন্দকারের ৪৮টি বই, প্রতিটির সঙ্গে লেখকের অটোগ্রাফ আর হাতে লেখা চিঠি। বই হাতে পেয়ে দাম দিন।'
write('/',title='আন্তঃনগর — আরিফ খন্দকারের বই, লেখকের অটোগ্রাফসহ',desc=home_desc,page='home',ogt='website',
      noscript='<div class="wrap"><h1>আন্তঃনগর</h1><p>'+e(home_desc)+'</p><p><a href="/books/">সব বই দেখুন</a></p></div>')
write('/books/',title='সব বই — আরিফ খন্দকার | আন্তঃনগর',desc='আন্তঃনগরের বইয়ের তাক: আরিফ খন্দকারের '+bn(len(BOOKS))+'টি বই, থ্রিলার থেকে কবিতা। সবচেয়ে নতুন বই সবার আগে।',page='books',
      noscript='<div class="wrap"><h1>আরিফ খন্দকারের বই</h1><ul>'+''.join('<li><a href="/b/%s/">%s</a></li>'%(b['slug'],e(b['title'])) for b in BOOKS)+'</ul></div>')
AUTHOR_BODY='''<article class="aq">
<header class="aqh"><div class="aqp"><div class="aqf"><img src="/author-portrait.jpg" alt="লেখক আরিফ খন্দকার, জানালার আলোয় সাদা পাঞ্জাবিতে" width="1000" height="1252"></div><span class="aqs" aria-hidden="true">গল্প</span></div>
<div class="aqt"><small>লেখক পরিচিতি</small><h1>আরিফ খন্দকার</h1><p class="aql">যাঁর আসল বাসস্থান গল্পের ভেতর</p>
<ul class="aqk"><li><span>জন্ম</span><b>২৩ আগস্ট</b></li><li><span>শহর</span><b>নরসিংদী</b></li><li><span>প্রকাশিত বই</span><b>৬২</b></li></ul></div></header>
<section class="aqb">
<div class="aqc"><i>০১</i><h2>একটি ঠিকানা, যা মানচিত্রে নেই</h2><p class="dc">আরিফ খন্দকারের জন্ম ২৩ আগস্ট, নরসিংদী শহরে। জন্মেছিলেন একটি শহরে, অথচ তাঁর বেড়ে ওঠার বড় একটি অংশ জুড়ে রয়েছে অসংখ্য গল্প, অগণিত চরিত্র আর কিছু অদৃশ্য মানুষের বসবাস। তাঁর প্রকৃত ঠিকানা তাই কোনো শহরের মানচিত্রে খুঁজে পাওয়া যাবে না। তাঁর আসল বাসস্থান গল্পের ভেতর।</p></div>
<blockquote class="aqq">প্রত্যেক মানুষের বুকের ভেতর একটি করে উপন্যাস থাকে।</blockquote>
<div class="aqc"><i>০২</i><h2>মানুষ, গল্পের আরেকটি নাম</h2><p>তিনি মনে করেন, মানুষ আসলে গল্পেরই আরেকটি নাম। প্রত্যেক মানুষের বুকের ভেতর একটি করে উপন্যাস থাকে, কিছু কবিতা জমে থাকে নিঃশব্দে, আর কিছু গল্প কখনো কাউকে বলা হয়ে ওঠে না। সেই না-বলা গল্পগুলোর কাছেই বারবার ফিরে যান তিনি।</p></div>
<div class="aqc"><i>০৩</i><h2>কোনো গণ্ডিতে বাঁধা পড়েননি</h2><p>লেখালেখির ক্ষেত্রে কোনো নির্দিষ্ট গণ্ডিতে নিজেকে আটকে রাখতে চাননি আরিফ খন্দকার। গল্প, কবিতা, উপন্যাস, সায়েন্স ফিকশন কিংবা থ্রিলার—প্রতিটি মাধ্যমে তিনি খুঁজে ফেরেন মানুষের বহুরূপী অস্তিত্ব। কখনো প্রেমের আড়ালে লুকিয়ে থাকা দীর্ঘশ্বাস, কখনো রহস্যের পেছনে দাঁড়িয়ে থাকা অন্ধকার, কখনোবা একেবারে সাধারণ কোনো মানুষের অসাধারণ হয়ে ওঠার গল্প।</p></div>
<div class="aqc"><i>০৪</i><h2>মানুষের ভেতরে ঢোকার গোপন দরজা</h2><p>তাঁর কাছে সাহিত্য কেবল বিনোদন নয়, বরং মানুষের ভেতরে প্রবেশের একটি গোপন দরজা। যে দরজা দিয়ে ঢুকলে দেখা যায়, প্রত্যেক হাসির পেছনে কিছু কান্না থাকে, প্রতিটি নীরবতার নিজস্ব ভাষা থাকে, আর কিছু বিচ্ছেদ সারাজীবন শেষ হয়েও শেষ হয় না।</p></div>
<blockquote class="aqq">প্রত্যেক হাসির পেছনে কিছু কান্না থাকে, প্রতিটি নীরবতার নিজস্ব ভাষা থাকে।</blockquote>
<div class="aqc"><i>০৫</i><h2>৬২টি বই, ৬২টি পৃথিবী</h2><p>এ পর্যন্ত তাঁর প্রকাশিত বইয়ের সংখ্যা ৬২। সংখ্যাটি তাঁর লেখালেখির পথচলার একটি হিসাবমাত্র। এর প্রতিটি বইয়ে রয়েছে আলাদা কিছু মানুষ, আলাদা কিছু পৃথিবী, কিছু প্রেম, কিছু প্রস্থান এবং কিছু এমন অনুভূতি, যাদের ভাষা খুঁজে পাওয়া সহজ নয়।</p></div>
<div class="aqc"><i>০৬</i><h2>যে গল্পের শেষ নেই</h2><p>আরিফ খন্দকার জানেন না, তাঁর গল্পের শেষ কোথায়। হয়তো কোনোদিন শেষ হবে না। কারণ তিনি বিশ্বাস করেন, মানুষ একদিন হারিয়ে যায়, সময় পুরোনো হয়ে যায়, এমনকি স্মৃতিও একসময় অস্পষ্ট হয়ে আসে। অথচ একটি ভালো গল্প তার পাঠকের ভেতর বেঁচে থাকে বহুকাল।</p><p>তিনি তাই লিখে যেতে চান। নতুন মানুষের গল্প, পুরোনো মানুষের গল্প, আমাদের চেনা পৃথিবীর গল্প, আবার এমন কিছু পৃথিবীর গল্প—যেখানে হয়তো কোনোদিন আমাদের যাওয়া হবে না।</p></div>
</section>
<section class="aqe"><p>“কারণ, তাঁর কাছে লেখালেখি কেবল গল্প বলা নয়; বরং এই পৃথিবী ছেড়ে যাওয়ার আগে পৃথিবীর কাছে নিজের কিছুটা রেখে যাওয়া।”</p><a class="btn gold" href="/books/">আরিফ খন্দকারের বইগুলো দেখুন</a><div class="aqg"><a href="/genre/thriller/">থ্রিলার</a><a href="/genre/romantic/">রোমান্টিক</a><a href="/genre/novel/">উপন্যাস</a><a href="/genre/poetry/">কাব্যগ্রন্থ</a></div></section>
</article>'''
AUTHOR_LD=json.dumps({"@context":"https://schema.org","@type":"Person","name":"আরিফ খন্দকার","alternateName":"Arif Khandaker","jobTitle":"লেখক","birthPlace":"নরসিংদী, বাংলাদেশ","url":"https://arifkhandaker.com/","image":"https://antahnagar.com/author-portrait.jpg","description":"আরিফ খন্দকার: গল্প, উপন্যাস, থ্রিলার, সায়েন্স ফিকশন ও কবিতার লেখক, যাঁর প্রকাশিত বইয়ের সংখ্যা ৬২।"},ensure_ascii=False)
write('/author/',title='আরিফ খন্দকার: যাঁর আসল বাসস্থান গল্পের ভেতর | আন্তঃনগর',desc='নরসিংদীর লেখক আরিফ খন্দকারের কথা: না-বলা গল্প, মানুষের গোপন দরজা আর ৬২টি বইয়ের পথচলা। তাঁর সব বই আন্তঃনগরে।',page='author',ogt='profile',img='/author-portrait.jpg',ld='<script type="application/ld+json">'+AUTHOR_LD+'</script>',noscript=AUTHOR_BODY)
write('/help/',title='সাহায্য ও প্রশ্নোত্তর | আন্তঃনগর',desc='আন্তঃনগর থেকে বই অর্ডার, দাম দেওয়ার উপায় ও ডেলিভারি চার্জ নিয়ে সাধারণ প্রশ্নের উত্তর।',page='help',noscript='''<div class="wrap hlp"><h1>সাহায্য ও প্রশ্নোত্তর</h1><p>আন্তঃনগর থেকে বই কেনা কীভাবে, ডেলিভারি ও দাম নিয়ে সাধারণ প্রশ্নের উত্তর এখানে।</p>
<div class="box"><h2>কীভাবে অর্ডার করবেন</h2><ol><li>পছন্দের বইয়ে <b>এক ক্লিকে অর্ডার</b> চাপুন। একাধিক বই নিতে চাইলে <b>＋ ব্যাগে রাখুন</b> চাপুন।</li><li>নাম, মোবাইল নম্বর আর পুরো ঠিকানা দিন। পরেরবার এই তথ্য ফোনে মনে থাকবে।</li><li><b>অর্ডার নিশ্চিত করুন</b> চাপুন। একটা অর্ডার নম্বর পাবেন, ওটা সেভ বা স্ক্রিনশট করে রাখুন।</li></ol></div>
<div class="box"><h2>দাম কীভাবে দেবেন</h2><p>ক্যাশ অন ডেলিভারি: অর্ডারের সময় কিছুই দিতে হয় না, বই হাতে পেয়ে বইয়ের দাম ও ডেলিভারি চার্জ একসাথে দিন। চাইলে আগাম বিকাশ (সেন্ড মানি), নগদ বা রকেটে ০১৮২৩৮১৮৮৮৭ নম্বরে পাঠাতে পারেন, এটা ঐচ্ছিক।</p></div>
<div class="box"><h2>🚚 কত সময়ে বই পাবেন</h2><ul><li><b>ঢাকার ভেতরে:</b> অর্ডার নিশ্চিত হওয়ার পর মাত্র ১২ ঘণ্টার মধ্যে বই আপনার দরজায়।</li><li><b>ঢাকার বাইরে:</b> ৪৮ ঘণ্টার মধ্যে দেশের যেকোনো প্রান্তে।</li></ul></div>
<div class="box"><h2>ডেলিভারি চার্জ</h2><ul><li>ঢাকার ভেতরে ৪০ টাকা, ঢাকার বাইরে ৭৫ টাকা।</li><li>৩,০০০ টাকা বা তার বেশির বই নিলে ডেলিভারি চার্জ ফ্রি।</li></ul></div>
<div class="box"><h2>প্রতিটি বইয়ের সঙ্গে কী পাবেন</h2><p>লেখক আরিফ খন্দকারের অটোগ্রাফ আর তাঁর নিজ হাতে লেখা একটি চিঠি।</p></div>
<div class="box"><h2>অর্ডারের পর কী হয়</h2><p>অর্ডারের পর আমরা ফোন করে নিশ্চিত করি। আপনার অর্ডারের অবস্থা অর্ডার নম্বর দিয়ে <a href="/track/">অর্ডার ট্র্যাক</a> পাতায় দেখা যায়।</p></div>
<div class="box"><h2>আরও কিছু জানার থাকলে</h2><p>ফোন: <a href="tel:+8801823818887">০১৮২৩৮১৮৮৮৭</a> · <a href="https://wa.me/8801823818887" rel="noopener">হোয়াটসঅ্যাপে লিখুন</a></p></div></div>''')
write('/track/',title='অর্ডার ট্র্যাক | আন্তঃনগর',desc='অর্ডার নম্বর দিয়ে আপনার বইয়ের অবস্থা দেখুন।',page='track',noidx=True)
for b in BOOKS:
    d=b['hook']+((' দাম '+bn(b['price'])+' টাকা। লেখকের অটোগ্রাফ ও নিজ হাতে লেখা চিঠিসহ।') if b['price'] else '')
    ld={"@context":"https://schema.org","@type":"Book","name":b['title'],"author":{"@type":"Person","name":"আরিফ খন্দকার"},"genre":b['genre'],"inLanguage":"bn","image":"https://antahnagar.com/"+b['cover'],"description":" ".join(b.get('desc') or [b['hook']]),
        "url":"https://antahnagar.com/b/%s/"%b['slug'],
        "offers":{"@type":"Offer","price":b['price'],"priceCurrency":"BDT","availability":"https://schema.org/"+("OutOfStock" if b['out'] else "PreOrder" if b['pre'] else "InStock"),"url":"https://antahnagar.com/b/%s/"%b['slug']}}
    if b.get('pages'):ld['numberOfPages']=int(''.join(c for c in str(b['pages']) if c.isdigit() or c in BN).translate({ord(BN[i]):str(i) for i in range(10)}) or 0) or None
    ld={k:v for k,v in ld.items() if v}
    write('/b/%s/'%b['slug'],title='%s — আরিফ খন্দকার | আন্তঃনগর'%b['title'],desc=d,page='book',slug=b['slug'],ogt='book',img='/og/%s.jpg'%b['slug'],
          ld='\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',
          noscript='<div class="wrap"><h1>%s</h1><p>লেখক: আরিফ খন্দকার · %s</p><p>%s</p>%s</div>'%(e(b['title']),e(b['genre']),e(b['hook'])+''.join('</p><p>'+e(x) for x in b.get('desc',[])),('<p>দাম: %s টাকা</p>'%bn(b['price'])) if b['price'] else '<p>স্টক শেষ</p>'))

GENRES=[('thriller', 'থ্রিলার উপন্যাস', 'থ্রিলার', 'গা-ছমছমে রাত, ধাঁধা আর অপরাধের গল্প। আরিফ খন্দকারের থ্রিলার, হরর ও ঐতিহাসিক রহস্যের বইগুলো এখানে, প্রতিটি লেখকের অটোগ্রাফ ও হাতে লেখা চিঠিসহ।'), ('romantic', 'রোমান্টিক উপন্যাস', 'রোমান্টিক উপন্যাস', 'অপেক্ষা, ভালোবাসা আর না-বলা কথার উপন্যাস। আরিফ খন্দকারের প্রেমের বইগুলো লেখকের অটোগ্রাফসহ একখানে।'), ('novel', 'উপন্যাস', 'উপন্যাস', 'মানুষের ঘর, সংসার আর টিকে থাকার লড়াইয়ের উপন্যাস। আরিফ খন্দকারের গল্পের বইগুলো একসঙ্গে।'), ('poetry', 'কাব্যগ্রন্থ', 'কাব্যগ্রন্থ', 'ছোট ছোট পঙ্‌ক্তিতে মেঘ, প্রেম আর একা বিকেল। আরিফ খন্দকারের কাব্যগ্রন্থ লেখকের অটোগ্রাফসহ।')]
GFN={'thriller':lambda g:'থ্রিলার' in g,'romantic':lambda g:g.startswith('রোমান্টিক'),'novel':lambda g:g=='উপন্যাস','poetry':lambda g:g=='কাব্যগ্রন্থ'}
for s,n,l,d in GENRES:
    bs=[b for b in BOOKS if GFN[s](b['genre'])]
    write('/genre/%s/'%s,title='%s — আরিফ খন্দকারের %sটি বই | আন্তঃনগর'%(n,bn(len(bs))),desc=d,page='genre',slug=s,
          noscript='<div class="wrap"><h1>%s</h1><p>%s</p><ul>%s</ul></div>'%(e(n),e(d),''.join('<li><a href="/b/%s/">%s</a></li>'%(b['slug'],e(b['title'])) for b in bs)))
open(os.path.join(ROOT,'404.html'),'w',encoding='utf-8').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>পাতাটি পাওয়া যায়নি | আন্তঃনগর</title><body style="font-family:sans-serif;text-align:center;padding:60px;color:#111111"><h1>পাতাটি পাওয়া যায়নি</h1><p><a href="/">আন্তঃনগরের হোমে ফিরুন</a></p>')
urls=['/','/books/','/author/','/help/']+['/genre/%s/'%g[0] for g in GENRES]+['/b/%s/'%b['slug'] for b in BOOKS]
open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>https://antahnagar.com%s</loc><lastmod>%s</lastmod></url>\n'%(u,TODAY) for u in urls)+'</urlset>\n')
open(os.path.join(ROOT,'robots.txt'),'w',encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: https://antahnagar.com/sitemap.xml\n')
print('pages:',4+len(BOOKS),'sitemap urls:',len(urls))
