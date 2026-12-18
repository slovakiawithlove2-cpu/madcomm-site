#!/usr/bin/env python3
"""Builds index.html (Slovak) and en/index.html (English) from the copy below.
Edit CONFIG and COPY, then run: python3 tools/build.py"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

CONFIG = {
    "email": "a.hill@madcomm.sk",              # contact address the form sends to
    "service": {"en": "[Service name]", "sk": "[Názov služby]"},
    "owner": {"en": "Jonathan", "sk": "Jonathan"},
    "price": {"en": {"web": "from €390", "seo": "from €690 + €149/mo", "geo": "from €199"},
              "sk": {"web": "od 390 €", "seo": "od 690 € + 149 €/mes.", "geo": "od 199 €"}},
    "etsy_line": {"en": "[One line on what she makes]", "sk": "[Jedna veta o tom, čo tvorí]"},
}

COPY = {
 "en": dict(lang="en", path="/en/", title="Madcomm – Websites & SEO/GEO for small businesses and sole traders in Slovakia",
  meta="Simple, modern websites for small businesses, micro-businesses and sole traders in Slovakia, plus SEO and GEO so customers find you in Google and in AI answers. MADCOM, s. r. o., Veľká Lomnica.",
  navWeb="Websites &amp; SEO/GEO", navVentures="Ventures", navAbout="About", toTop="Back to top", navContact="Get in touch",
  pill="Veľká Lomnica · High Tatras",
  h1a="Websites that get your small business", h1b="found.",
  heroSub="Madcomm sets up simple, modern websites for small businesses, micro-businesses and sole traders in Slovakia, then helps them show up in Google and in AI answers.",
  ctaFree="Free consultation", ctaVentures="Our ventures", heroAlt="A turquoise mountain lake below rocky peaks in the High Tatras",
  aboutEyebrow="About Madcomm",
  aboutA="Madcomm is a small family company from Veľká Lomnica, under the High Tatras. It’s where Saša and {owner} run", aboutB="everything we do", aboutC=": Websites for small businesses and sole traders, product leadership, Tatra travel films and a creative shop.",
  webEyebrow="Websites &amp; SEO/GEO · {service}", webH2="What working with Saša looks like.", workAlt="Working on a website at a laptop",
  f1h="A website set up for you, start to finish.", f1p="Domain, design, text and Google Business profile. You tell us about your business; We handle the rest and keep it simple to update.",
  f2h="Found on Google, and in AI answers.", f2p="SEO gets you into search results. GEO makes sure tools like ChatGPT and Google’s AI can understand and recommend you too.",
  pkgH="Simple packages, no long contracts.", pkgHint="Prices exclude VAT. Pick one and it’s carried into the contact form.", choose="Choose →", chosen="Selected ✓",
  pk=[("web","Website","A clean one-to-five page site, mobile-ready, with your contact details and Google profile."),
      ("seo","Website + SEO","Everything in Website, plus local SEO: Keywords, reviews and listings, checked monthly."),
      ("geo","GEO add-on","Structured content and FAQs so AI assistants can find, trust and recommend you.")],
  venH2="Everything else we’re building.", vt=["Fractional product lead","Travel · YouTube","Etsy shop"],
  vd=["Senior product leadership for teams, without a full-time hire.","Films and guides that bring visitors to the High Tatras.","Saša’s own designs, available on Etsy."],
  ctaA="Let’s get your business", ctaSub="Book a free 20-minute call, in Slovak or English. Tell us a little about your business and pick a package if you already know.",
  fName="Your name", fEmail="Email", fPkg="Package", fMsg="About your business", fSend="Send",
  subject="Website enquiry", thanksH="Thank you!", thanksP="Your email app should have opened with your message. Just press send, and Saša will reply within a day.",
  other="SK", otherPath="/", otherLabel="Slovenčina"),
 "sk": dict(lang="sk", path="/", title="Madcomm – Weby a SEO/GEO pre malé firmy a živnostníkov na Slovensku",
  meta="Jednoduché, moderné weby pre malé firmy, mikropodniky a živnostníkov na Slovensku a SEO s GEO, aby vás zákazníci našli v Googli aj v odpovediach AI. MADCOM, s. r. o., Veľká Lomnica.",
  navWeb="Weby &amp; SEO/GEO", navVentures="Projekty", navAbout="O nás", toTop="Späť nahor", navContact="Kontakt",
  pill="Veľká Lomnica · Vysoké Tatry",
  h1a="Weby, vďaka ktorým vás zákazníci", h1b="nájdu.",
  heroSub="Madcomm pripravuje jednoduché, moderné weby pre malé firmy, mikropodniky a živnostníkov na Slovensku a pomáha im byť viditeľné v Googli aj v odpovediach AI.",
  ctaFree="Konzultácia zdarma", ctaVentures="Naše projekty", heroAlt="Tyrkysové horské pleso pod skalnatými štítmi Vysokých Tatier",
  aboutEyebrow="O Madcomm",
  aboutA="Sme malá rodinná firma z Veľkej Lomnice pod Vysokými Tatrami. Saša a {owner} tu spájajú", aboutB="všetko, čo robíme", aboutC=": Weby pre malé firmy a živnostníkov, produktové vedenie, filmy o Tatrách a kreatívny obchod.",
  webEyebrow="Weby &amp; SEO/GEO · {service}", webH2="Ako to funguje so Sašou.", workAlt="Práca na webe pri notebooku",
  f1h="Web pripravený od začiatku do konca.", f1p="Doména, dizajn, texty aj profil na Googli. Vy nám poviete o svojej firme, my sa postaráme o zvyšok a web bude jednoduchý na úpravy.",
  f2h="Nájdu vás v Googli aj v odpovediach AI.", f2p="SEO vás dostane do výsledkov vyhľadávania. GEO zabezpečí, že vás pochopia a odporučia aj nástroje ako ChatGPT či AI od Googlu.",
  pkgH="Jednoduché balíky, bez dlhých zmlúv.", pkgHint="Ceny sú uvedené bez DPH. Vyberte si balík a prenesie sa do kontaktného formulára.", choose="Vybrať →", chosen="Vybrané ✓",
  pk=[("web","Web","Čistý web s 1 až 5 stránkami, pripravený pre mobil, s kontaktmi a profilom na Googli."),
      ("seo","Web + SEO","Všetko z balíka Web a k tomu lokálne SEO: Kľúčové slová, recenzie a katalógy, s mesačnou kontrolou."),
      ("geo","GEO doplnok","Štruktúrovaný obsah a časté otázky, aby vás AI asistenti vedeli nájsť a odporučiť.")],
  venH2="Čo ešte budujeme.", vt=["Frakčný produktový líder","Cestovanie · YouTube","Obchod na Etsy"],
  vd=["Skúsené produktové vedenie pre tímy, bez prijatia na plný úväzok.","Filmy a tipy, ktoré privádzajú návštevníkov do Vysokých Tatier.","Sašine vlastné návrhy, dostupné na Etsy."],
  ctaA="Nech vás zákazníci", ctaSub="Bezplatný 20-minútový hovor, po slovensky alebo anglicky. Napíšte nám pár slov o firme a ak už viete, vyberte balík.",
  fName="Vaše meno", fEmail="E-mail", fPkg="Balík", fMsg="O vašej firme", fSend="Odoslať",
  subject="Dopyt na web", thanksH="Ďakujeme!", thanksP="Otvorila sa vám e-mailová aplikácia so správou. Stačí ju odoslať a Saša odpovie do jedného dňa.",
  other="EN", otherPath="/en/", otherLabel="English"),
}

VIMG = ["v-structuredflow.jpg", "v-slovakiawithlove.jpg", "v-sashacreative.jpg"]
VALT = {"en": ["Structured Flow homepage", "Slovakia with Love website on a laptop and phone", "An editable Canva template from Sasha Creative Design"],
        "sk": ["Domovská stránka Structured Flow", "Web Slovakia with Love na notebooku a mobile", "Upraviteľná šablóna Canva od Sasha Creative Design"]}
VENTURES = [("Structured Flow","https://structuredflow.io","structuredflow.io","#F2F3F0"),
            ("Slovakia with Love","https://slovakiawithlove.com","slovakiawithlove.com","#EEF3FF"),
            ("Sasha Creative Design","https://sashacreativedesign.etsy.com","sashacreativedesign.etsy.com","#FBEFE6")]

LOGO_SVG = '<svg aria-hidden="true" width="30" height="20" viewBox="0 0 30 20" fill="none" stroke="#2B59C3" stroke-width="2.4" stroke-linejoin="round"><path d="M1 19 L10 5 L15 12 L20 2 L29 19 Z"/></svg>'

def page(k):
    t = dict(COPY[k])
    fill = {"owner": CONFIG["owner"][k], "service": CONFIG["service"][k], "etsy": CONFIG["etsy_line"][k]}
    for key in ("aboutA", "webEyebrow"): t[key] = t[key].format(**fill)
    vd = [d.format(**fill) for d in t["vd"]]
    price = CONFIG["price"][k]
    pkgs = "\n".join(
        f'<button type="button" class="pkg card" data-id="{i}" aria-pressed="{str(i=="seo").lower()}"><span class="name">{n}</span><span class="desc">{d}</span><span class="meta">{price[i]} · <span class="off">{t["choose"]}</span><span class="on">{t["chosen"]}</span></span></button>'
        for i, n, d in t["pk"])
    opts = "".join(f'<option value="{i}"{" selected" if i=="seo" else ""}>{n}</option>' for i, n, _ in t["pk"])
    vens = "\n".join(
        f'<a class="venture card" href="{h}" target="_blank" rel="noopener" style="background:{bg}"><img class="v-img" src="/assets/img/{VIMG[n]}" width="800" height="450" loading="lazy" alt="{VALT[k][n]}"><span class="tag">{t["vt"][n]}</span><span class="name">{name}</span><span class="desc">{vd[n]}</span><span class="dom">{dom} ↗</span></a>'
        for n, (name, h, dom, bg) in enumerate(VENTURES))
    en_cur = ' aria-current="true"' if k == "en" else ""
    sk_cur = ' aria-current="true"' if k == "sk" else ""
    ld = ('{"@context":"https://schema.org","@type":"Organization","name":"MADCOM, s. r. o.","url":"https://madcomm.sk/",'
          '"address":{"@type":"PostalAddress","streetAddress":"Vysoká 2012/20","postalCode":"059 52","addressLocality":"Veľká Lomnica","addressCountry":"SK"},'
          '"identifier":"IČO 46 142 380"}')
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{html.escape(t['meta'])}">
<link rel="canonical" href="https://madcomm.sk{t['path']}">
<link rel="alternate" hreflang="sk" href="https://madcomm.sk/">
<link rel="alternate" hreflang="en" href="https://madcomm.sk/en/">
<link rel="alternate" hreflang="x-default" href="https://madcomm.sk/">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{html.escape(t['meta'])}">
<meta property="og:image" content="https://madcomm.sk/assets/img/tatras-hero.jpg">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400;9..144,500&family=Manrope:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/style.css?v=11">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="site-header" id="site-header"><div class="wrap">
<a class="logo" href="{t['path']}">{LOGO_SVG}madcomm</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu"><span></span><span></span></button>
<nav class="nav" id="site-nav" aria-label="Menu">
<a class="nl" href="#web">{t['navWeb']}</a>
<a class="nl" href="#ventures">{t['navVentures']}</a>
<a class="nl" href="#about">{t['navAbout']}</a>
<div class="lang" aria-label="Language"><a href="/en/" hreflang="en" lang="en"{en_cur}>EN</a><a href="/" hreflang="sk" lang="sk"{sk_cur}>SK</a></div>
<a class="btn btn-dark" href="#contact">{t['navContact']}</a>
</nav>
</div></header>

<main>
<section class="wrap hero" id="top">
<p class="pill">{t['pill']}</p>
<h1 class="sf">{t['h1a']} <span class="mk">{t['h1b']}</span></h1>
<p class="lead">{t['heroSub']}</p>
<div class="actions"><a class="btn btn-blue" href="#contact">{t['ctaFree']}</a><a class="btn btn-ghost" href="#ventures">{t['ctaVentures']}</a></div>
<img class="hero-img" src="/assets/img/tatras-hero.jpg" alt="{t['heroAlt']}" width="2000" height="1500">
</section>

<section class="wrap about" id="about">
<p class="eyebrow grey">{t['aboutEyebrow']}</p>
<h2 class="sf">{t['aboutA']} <span class="mk">{t['aboutB']}</span>{t['aboutC']}</h2>
</section>

<section class="service" id="web"><div class="wrap">
<div class="sec-head"><p class="eyebrow">{t['webEyebrow']}</p><h2 class="sf">{t['webH2']}</h2></div>
<div class="split">
<img src="/assets/img/at-work.jpg" alt="{t['workAlt']}" width="1600" height="1067" loading="lazy">
<div class="features"><div><h3>{t['f1h']}</h3><p>{t['f1p']}</p></div><div><h3>{t['f2h']}</h3><p>{t['f2p']}</p></div></div>
</div>
<div class="pkg-head"><h3>{t['pkgH']}</h3><p>{t['pkgHint']}</p></div>
<div class="grid3">
{pkgs}
</div>
</div></section>

<section class="wrap ventures" id="ventures">
<h2 class="sf">{t['venH2']}</h2>
<div class="grid3">
{vens}
</div>
</section>

<section class="wrap contact" id="contact">
<div class="contact-box">
<div><h2 class="sf">{t['ctaA']} <span style="color:var(--blue)">{t['h1b']}</span></h2><p>{t['ctaSub']}</p></div>
<div>
<form id="contact-form" data-to="{CONFIG['email']}" data-subject="{t['subject']}" data-pkg-label="{t['fPkg']}">
<label>{t['fName']}<input class="fi" name="name" type="text" autocomplete="name" required></label>
<label>{t['fEmail']}<input class="fi" name="email" type="email" autocomplete="email" required></label>
<label>{t['fPkg']}<select class="fi" id="f-pkg" name="package">{opts}</select></label>
<label>{t['fMsg']}<textarea class="fi" name="message" rows="3"></textarea></label>
<button class="btn btn-blue" type="submit">{t['fSend']}</button>
</form>
<div class="thanks" id="thanks" role="status"><p class="sf" style="font-size:32px">{t['thanksH']}</p><p>{t['thanksP']}</p></div>
</div>
</div>
<footer>
<p><strong>MADCOM, s. r. o.</strong> · Vysoká 2012/20, 059 52 Veľká Lomnica · IČO 46 142 380</p>
<p><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a> · © 2026 madcomm.sk</p>
</footer>
</section>
</main>
<a class="to-top" id="to-top" href="#top" aria-label="{t['toTop']}" title="{t['toTop']}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></a>
<script src="/assets/js/main.js?v=11" defer></script>
</body>
</html>
"""

(ROOT / "index.html").write_text(page("sk"), encoding="utf-8")
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en" / "index.html").write_text(page("en"), encoding="utf-8")
print("built index.html and en/index.html")
