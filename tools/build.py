#!/usr/bin/env python3
"""Builds the Sprinkle Me Silly site. Run from the repo root:  python3 tools/build.py
Page wording lives in this file; gallery, FAQ and privacy text live in tools/data.json."""
import json, re, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'tools', 'data.json'), encoding='utf-8'))
E = lambda s: html.escape(s, quote=True)
EMAIL, PHONE, SMS = 'hello@sprinklemesilly.com', '(901) 443-8913', 'sms:+19014438913'
FORM = 'https://www.dreamcakebuilder.com/request.html?shop=sprinklemesilly'

CATS = [('party-cakes', 'Party Cakes', 'Celebrate', 'PC'), ('sculpted-cakes', 'Sculpted Cakes', '3D cakes', 'SC'),
        ('cupcakes', 'Cupcakes', 'Tiny delights', 'CC'), ('wedding-cakes', 'Wedding Cakes', 'Elegant art', 'WC'),
        ('cake-pops', 'Cake Pops', 'On a stick', 'CP'), ('lollipops', 'Lollipop Designs', 'Sweet designs', 'LP'),
        ('cookies', 'Cookies', 'Baked treats', 'CK'), ('pretzels', 'Pretzel Designs', 'Twists & dips', 'PT'),
        ('rice-krispie-treats', 'RK Treats', 'More magic', 'RK'), ('misc-designs', 'Miscellaneous Designs', 'More magic', 'MD')]
NAV = [('portfolio.html', 'Cake Gallery'), ('flavor-shop.html', 'Flavor Shop'), ('about-heather.html', 'About'),
       ('faq.html', 'FAQs'), ('sweet-words.html', 'Reviews'), ('contact.html', 'Contact')]

SPRINKLES = '''<svg aria-hidden="true" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMid slice">
<rect x="60" y="40" width="34" height="5" rx="2.5" fill="#FFFFFF" transform="rotate(-20 77 45)"/><rect x="210" y="230" width="34" height="5" rx="2.5" fill="#C6A15B" transform="rotate(28 227 235)"/>
<rect x="150" y="130" width="34" height="5" rx="2.5" fill="#E3C27A" transform="rotate(60 167 135)"/><rect x="960" y="50" width="34" height="5" rx="2.5" fill="#E3C27A" transform="rotate(18 977 55)"/>
<rect x="1090" y="150" width="34" height="5" rx="2.5" fill="#FFFFFF" transform="rotate(-40 1107 155)"/><rect x="1000" y="240" width="34" height="5" rx="2.5" fill="#C6A15B" transform="rotate(8 1017 245)"/></svg>'''

LIGHTBOX = '''<dialog class="lb" aria-label="Larger photo"><img src="" alt="">
<div class="lb-bar"><button type="button" class="lb-prev">Previous</button><span class="lb-label"></span><button type="button" class="lb-next">Next</button></div>
<div class="lb-bar" style="justify-content:center"><button type="button" class="lb-close">Close</button></div></dialog>'''


def btn(href, label, kind='primary'):
    return f'<a class="btn btn-{kind}" href="{href}">{label}</a>'


def page(slug, body, current=None, extra_head=''):
    m = D['meta'].get(slug, {})
    title, desc = E(m.get('title') or 'Sprinkle Me Silly'), E(m.get('desc') or '')
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == current else ""}>{l}</a>' for h, l in NAV)
    canon = 'https://www.sprinklemesilly.com/' + ('' if slug == 'index' else slug + '.html')
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.sprinklemesilly.com/img/home-party.jpg">
<link rel="icon" href="img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@400;500&display=swap">
<link rel="stylesheet" href="css/site.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html"><img src="img/logo.png" alt="" width="52" height="52"><span><span class="brand-name">Sprinkle Me Silly</span><span class="brand-sub">Cakery</span></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="site-nav" id="site-nav" aria-label="Main">{nav}<a class="btn btn-primary" href="order.html">Order Request</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap cols">
<div class="contact"><h2>Say hey, y’all!</h2>
<a href="mailto:{EMAIL}">{EMAIL}</a><a href="{SMS}">Text {PHONE}</a>
<div class="social"><a href="https://www.facebook.com/sprinklemesillycakes/">Facebook</a><a href="https://www.instagram.com/sprinklemesillycakes/">Instagram</a><a href="https://pin.it/2Ybcwlsc0">Pinterest</a></div></div>
<nav aria-label="Footer"><h3>The Sweet Stuff</h3><a href="portfolio.html">Cake &amp; Treat Gallery</a><a href="sweet-words.html">Sweet Words | Reviews</a><a href="flavor-shop.html">Flavor Shop</a><a href="order.html">Order Request</a><a href="about-heather.html">Meet Heather</a></nav>
<nav aria-label="Ordering help"><h3>Good to Know</h3><a href="faq.html">FAQs</a><a href="contact.html">Contact</a><a href="order.html#before-you-order">Before You Order</a><a href="privacy-policy.html">Privacy Policy</a></nav>
</div>
<div class="wrap legal">© 2026 Sprinkle Me Silly · Serving the Memphis metro area &amp; Southaven, MS</div>
</footer>
{LIGHTBOX}
<script src="js/site.js" defer></script>
</body>
</html>
'''
    open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf-8').write(out)


def cta(h2, p, buttons):
    return f'<section class="cta">{SPRINKLES}<div class="wrap narrow stack center"><h2>{h2}</h2><p class="lead">{p}</p><div class="btn-row" style="justify-content:center">{buttons}</div></div></section>'


def hero(eyebrow, h1, paras, buttons, img=None, alt='', caption=''):
    ps = ''.join(f'<p class="lead">{p}</p>' for p in paras)
    media = f'<figure class="media" style="margin:0"><img src="img/{img}" alt="{E(alt)}">{f"<figcaption class=caption>{caption}</figcaption>" if caption else ""}</figure>' if img else ''
    return f'<section class="page-hero"><div class="wrap split"><div class="stack"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1>{ps}<div class="btn-row">{buttons}</div></div>{media}</div></section>'


# ---------------------------------------------------------------- Home
def home():
    body = f'''<section class="hero"><div class="wrap split">
<div class="stack"><p class="eyebrow">Southaven, Mississippi · Memphis area</p>
<h1>Custom cakes for <span class="accent">your celebration.</span></h1>
<p class="lead" style="max-width:520px">Handcrafted cakes for weddings, birthdays, and other moments worth celebrating.</p>
<div class="btn-row">{btn("order.html", "Request a Cake")}{btn("#featured-work", "Explore the Cakes", "ghost")}</div>
<p class="muted" style="font-family:var(--serif);font-style:italic;font-size:22px">Made by Heather</p></div>
<figure class="frame" style="margin:0"><a href="wedding-cakes.html"><img src="img/home-hero.jpg" alt="Blush wedding cake with pearl piping and pale roses"></a>
<figcaption>Pearl &amp; rose wedding cake · From the portfolio · WC007</figcaption></figure>
</div></section>

<section class="band"><div class="wrap facts">
<div><span class="num">From $185</span><p class="muted">Custom cakes start at $185. Your quote depends on size, design and time.</p></div>
<div><span class="num">14 days’ notice</span><p class="muted">Please send your request at least 14 days before your celebration.</p></div>
<div><span class="num">Southaven pickup</span><p class="muted">Pickup is by appointment in Southaven. Delivery is quoted with your order.</p></div>
</div></section>

<section class="section" id="featured-work"><div class="wrap">
<div class="section-head"><div class="stack"><p class="eyebrow">The portfolio</p><h2>Selected Work</h2></div><a class="text-link" href="portfolio.html">View the full gallery</a></div>
<div class="cards">
<a class="card" href="wedding-cakes.html"><img src="img/home-wedding.jpg" alt="Ivory and rose gold tiered wedding cake" loading="lazy"><div class="card-body"><h3>Wedding Cakes</h3></div></a>
<a class="card" href="party-cakes.html"><img src="img/home-party.jpg" alt="Handmade paint-party cake with bright frosting" loading="lazy"><div class="card-body"><h3>Celebration Cakes</h3></div></a>
<a class="card" href="sculpted-cakes.html"><img src="img/home-sculpted.jpg" alt="Custom sculpted cake from the Sprinkle Me Silly gallery" loading="lazy"><div class="card-body"><h3>Sculpted Cakes</h3></div></a>
</div></div></section>

<section class="band band-blush"><div class="wrap split" style="padding-top:48px;padding-bottom:48px">
<div class="stack" style="gap:8px"><p class="eyebrow">Flavor Shop</p><h2>Pick your happy flavor!</h2><p class="lead">From my tried-and-true cake favorites to fun marbled combinations and dreamy fillings, there is something sweet for every celebration.</p></div>
<div style="flex:0 1 auto">{btn("flavor-shop.html", "Explore Yummy Flavors")}</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><div class="stack"><p class="eyebrow">Customer reviews</p><h2>Kind Words</h2></div><a class="text-link" href="sweet-words.html">Read more reviews</a></div>
<div class="reviews">{review_tiles(3)}</div>
</div></section>

<section class="band"><div class="wrap split section">
<div class="media"><img src="img/heather-mixing.jpg" alt="Heather looking toward the camera while mixing cake batter" loading="lazy"></div>
<div class="stack"><p class="eyebrow">The artist behind the sprinkles</p><h2>Hey y’all, I’m Heather!</h2>
<p class="lead">I’m Heather Dean, the cake artist behind Sprinkle Me Silly Cakery. Cake artistry is my happy place. I love taking a little imagination, a whole lot of detail, and someone’s special idea and turning it into something worth celebrating.</p>
<a class="text-link" href="about-heather.html">Meet the cake artist</a></div>
</div></section>
''' + cta('Planning a celebration?', 'Custom cakes from $185 · At least 14 days’ notice', btn('order.html', 'Request a Cake', 'ghost'))
    page('index', body)


def review_tiles(n=None):
    r = D['reviews'][:n] if n else D['reviews']
    return ''.join(f'<button type="button" data-full="img/reviews/{i:02d}.jpg" data-label="Customer love note {i:02d}"><img src="img/reviews/{i:02d}.jpg" alt="Original customer review screenshot {i} from Sprinkle Me Silly’s Say What story highlight" loading="lazy"></button>' for i in range(1, len(r) + 1))


# ---------------------------------------------------------------- Galleries
def cat_nav(current):
    links = [('portfolio.html', 'All Categories')] + [(s + '.html', n) for s, n, _, _ in CATS]
    return '<nav class="cat-nav" aria-label="Gallery categories">' + ''.join(f'<a href="{h}"{" aria-current=page" if h == current else ""}>{l}</a>' for h, l in links) + '</nav>'


def portfolio():
    cards = ''.join(f'<a class="card wide" href="{s}.html"><img src="img/cover-{s}.jpg" alt="{E(n)}" loading="lazy"><div class="card-body"><h3>{E(n)}</h3><p>{E(t)} · Explore the collection</p></div></a>' for s, n, t, _ in CATS)
    body = f'''<section class="page-hero"><div class="wrap stack"><p class="eyebrow">See what I’ve created</p><h1>Big ideas. <span class="accent">Real cake magic.</span></h1>
<p class="lead narrow">Grab some inspiration and peek through my real cakes and treats! Pick a category and have a little fun exploring.</p>{cat_nav("portfolio.html")}</div></section>
<section class="section" style="padding-top:8px"><div class="wrap stack" style="gap:32px">
<div class="cards">{cards}</div>
<div class="note"><h3>A little note about handmade designs</h3><p class="muted" style="margin-top:8px">Every cake is handmade and uniquely created. While I’ll do my best to bring your inspiration to life, slight variations in colors, decorations, and overall design are normal. That’s part of what makes each creation special!</p></div>
</div></section>''' + cta('Have a favorite design?', 'Each photo in my galleries has a number (like PC025 or CP012). Add that reference to your Order Request.', btn('order.html', 'Order Request', 'ghost'))
    page('portfolio', body, 'portfolio.html')


def gallery(slug, name, prefix):
    g = D['galleries'][slug]
    figs = []
    for it in g['items']:
        title = it['title']
        if not title or re.fullmatch(r'[\d\s]+', title):
            title = re.sub(r'\s*#\d+$', '', it['label'])
        q = E((title + ' ' + it['ref'] + ' ' + it['label']).lower())
        figs.append(f'<figure class="g-item" data-ref="{it["ref"]}" data-q="{q}"><button class="g-zoom" type="button" data-full="img/g/{it["ref"]}.jpg" data-label="{it["ref"]} | {E(title)}" aria-label="View {E(title)}, reference {it["ref"]}, larger"><img src="img/g/t/{it["ref"]}.jpg" alt="{E(title)} - Sprinkle Me Silly photo" loading="lazy" width="480" height="480"></button><figcaption><strong>{E(title)}</strong><span class="g-ref">{E(it["label"])} ({it["ref"]})</span><button class="g-save" type="button" aria-pressed="false">Save</button></figcaption></figure>')
    first = g['items'][0]['ref']
    body = f'''<section class="page-hero"><div class="wrap stack"><p class="eyebrow">Sprinkle Me Silly portfolio</p><h1>{E(g["h1"])}</h1>
<p class="lead narrow">Browse my past cake and treat designs, and tap a picture to take a closer look.</p>{cat_nav(slug + ".html")}</div></section>
<section class="section" style="padding-top:8px"><div class="wrap">
<div class="note"><h3>See a design you love?</h3><p class="muted" style="margin-top:8px">Every photo has its own number! When you message me, just send the {prefix} number (like {first}) so I know exactly which one you mean. Tap Save on a photo to keep its number for your <a href="order.html">order request</a>.</p></div>
<div class="g-tools"><label class="skip" for="g-search">Search designs</label><input type="search" id="g-search" placeholder="Search a design name or photo number"><span class="muted">{len(figs)} designs</span></div>
<div class="picks-bar" role="status"><span class="picks-count"></span><a href="order.html#cake-picks">Use them in my Order Request</a></div>
<div class="gallery">{"".join(figs)}</div>
<p id="g-empty" class="lead" hidden style="margin-top:24px">No designs match your search.</p>
<div class="g-more"><button class="btn btn-ghost" id="g-more" type="button">Show 24 More Designs</button></div>
</div></section>''' + cta('Have a sweet idea?', 'Find a favorite design number, then send your ideas through my Order Request form.', btn('order.html', 'Order Request', 'ghost'))
    page(slug, body, 'portfolio.html')


# ---------------------------------------------------------------- Flavors
CLASSICS = [('Vanilla Wedding Cake', 'A fluffy, moist white vanilla cake.'), ('Chocolate Dream Cake', 'A classic, super-rich chocolate cake.'),
            ('Funky Fresh Strawberry', 'An insanely moist cake made with real strawberries.'), ('Vanilla Almond-tastic', 'Light, sweet, moist, and rich in almond flavor.'),
            ('Lemon-y Sunshine', 'Lemon cake made with freshly zested lemons.'), ('Red Velvet Blast', 'Moist, dense red velvet with a light chocolate flavor.'),
            ('Old Fashioned Butta\'', 'Old-fashioned, buttery golden yellow cake.'), ('Fiesta', 'A colorful vanilla cake bursting with fun.')]
MARBLED = [('Twisted Zebra', 'Vanilla Wedding Cake + Chocolate Dream Cake'), ('Crazy Tiger', 'Old Fashioned Butta\' + Chocolate Dream Cake'),
           ('Flippin\' Pink', 'Funky Fresh Strawberry + Vanilla Wedding Cake'), ('Flamingo Swirl', 'Funky Fresh Strawberry + Chocolate Dream Cake'),
           ('Rays of Sunshine', 'Lemon-y Sunshine + Vanilla Wedding Cake'), ('Flippin\' Pink Rays of Sunshine', 'Funky Fresh Strawberry + Lemon-y Sunshine')]
FILLINGS = ['Chocolate Ganache', 'White Chocolate Ganache', 'Strawberry Cream', 'Strawberry Compote', 'Fresh Strawberries', 'Cookie Dough', 'Cookies & Cream', 'Chocolate Hazelnut Spread', 'Chocolate Bavarian Cream', 'Cream Cheese']


def flavors():
    tiles = lambda xs: ''.join(f'<div class="tile"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in xs)
    checks = lambda xs: '<ul class="checks">' + ''.join(f'<li>{E(x)}</li>' for x in xs) + '</ul>'
    jump = '<nav class="cat-nav" aria-label="Flavor sections"><a href="#cake-flavors">Cake Flavors</a><a href="#marbled">Marbled</a><a href="#fillings">Fillings</a><a href="#cupcake-flavors">Cupcakes</a></nav>'
    body = hero('Sprinkle Me Silly · Southaven, MS', 'Pick your <span class="accent">happy flavor!</span>',
                ['From my tried-and-true cake favorites to fun marbled combinations and dreamy fillings, there is something sweet for every celebration.'],
                btn('order.html', 'Start a Cake Request') + jump, 'flavor-samples.jpg',
                'Real Sprinkle Me Silly cake flavor samples arranged in kraft window boxes, each showcasing different cake layers and fillings')
    body += f'''<section class="section band" id="cake-flavors"><div class="wrap stack" style="gap:28px">
<div class="stack" style="gap:8px"><p class="eyebrow">The sweet classics</p><h2>Silly Cake Flavors</h2><p class="lead narrow">My cakes are paired with homemade buttercream made from my own recipes. Most cakes include house vanilla buttercream, but you can request a different flavor.</p></div>
<div class="tiles">{tiles(CLASSICS)}</div>
<div class="split"><div class="stack"><p class="eyebrow">The inside is just as sweet</p><h3>Let’s talk layers!</h3><p class="muted">Here’s a peek at my soft golden cake with layers of pink and white filling. Because a pretty cake deserves a delicious inside, too!</p><p class="caption">Real Sprinkle Me Silly cake, photographed in my kitchen</p></div>
<figure class="media" style="margin:0"><img src="img/flavor-layers.jpg" alt="Four slices of golden cake with pink and white filling between the layers" loading="lazy"><figcaption class="caption">Golden cake with colorful layered fillings</figcaption></figure></div>
</div></section>
<section class="section" id="marbled"><div class="wrap stack" style="gap:28px">
<div class="stack" style="gap:8px"><p class="eyebrow">A little of this &amp; a little of that</p><h2>Get Marbled!</h2><p class="lead narrow">Why pick just one flavor? Each marble cake combines two delicious favorites swirled through the cake.</p><p class="pricing">Premium · $10 additional per tier</p></div>
<div class="tiles">{tiles(MARBLED)}</div>
<div class="split"><figure class="media" style="margin:0"><img src="img/flavor-marbled.jpg" alt="Slices of marbled chocolate and vanilla cake with creamy filling" loading="lazy"><figcaption class="caption">Marbled chocolate and vanilla cake slices</figcaption></figure>
<div class="stack"><p class="eyebrow">A little bit of both</p><h3>See that swirl?</h3><p class="muted">Chocolate and vanilla cake swirled together with creamy filling. One look at these slices and you’ll see why I love a marbled cake!</p><p class="caption">Two delicious cake flavors in every slice</p></div></div>
</div></section>
<section class="section band" id="fillings"><div class="wrap stack" style="gap:24px">
<div class="stack" style="gap:8px"><p class="eyebrow">Sweet extras</p><h2>Dreamy Fillings</h2><p class="lead">Make your cake even sweeter with one of my delicious fillings.</p><p class="pricing">Cakes · $10 per tier &nbsp;|&nbsp; Cupcakes · $10 per dozen</p></div>
{checks(FILLINGS)}
</div></section>
<section class="section" id="cupcake-flavors"><div class="wrap stack" style="gap:24px">
<div class="stack" style="gap:8px"><p class="eyebrow">Tiny cakes, big flavor</p><h2>Cupcake Flavors</h2><p class="lead">The classic cake flavors you love, in cupcake form!</p></div>
{checks([a for a, _ in CLASSICS[:7]])}
<div class="note stack" style="gap:10px"><p class="eyebrow">The Sprinkle Me Silly difference</p><h3>Made with a little extra love.</h3><p class="muted">All cakes get a ganache crumb coating for added stability, especially when fillings are involved.</p><p class="muted">For many custom cakes, I use my homemade modeling chocolate instead of fondant. For other designs, buttercream may be used.</p></div>
</div></section>
<section class="section band"><div class="wrap narrow stack"><p class="eyebrow">Before you order</p><h2>Good to Know</h2><p class="lead">Every cake is custom, so flavor and filling options may depend on your design.</p>
<ul class="prose" style="padding-left:22px;margin:0;gap:8px"><li>My cakes are not gluten-free and not nut-free.</li><li>Not all premium flavors or fillings are available for every cake design.</li><li>The listed premium $10 fee applies to one tier; additional tiers may incur additional charges.</li><li>All cakes have a ganache coating for structure and stability.</li></ul>
<p class="muted">For any allergies or dietary concerns, please contact me before placing your order.</p></div></section>'''
    body += cta('Let’s make something sweet!', 'Choose your favorites, browse my cake gallery for inspiration, and send your ideas through my Order Request form. Heather will review availability and prepare your personal quote.',
                btn('order.html', 'Order Request', 'ghost') + btn('portfolio.html', 'Browse My Cakes', 'ghost'))
    page('flavor-shop', body, 'flavor-shop.html')


# ---------------------------------------------------------------- About
def about():
    body = hero('The artist behind the sprinkles', 'Hey y’all, <span class="accent">I’m Heather!</span>',
                ['I’m Heather Dean, the cake artist behind Sprinkle Me Silly Cakery. Cake artistry is my happy place. I love taking a little imagination, a whole lot of detail, and someone’s special idea and turning it into something worth celebrating.',
                 'My story goes beyond the cakes. I’m also living life on dialysis and navigating a rare, terminal disease called calciphylaxis. Life looks different these days, but creating still gives me something that feels like me: color, purpose, and a little joy to share.'],
                btn('portfolio.html', 'See My Cake Art') + btn('contact.html', 'Say Hello', 'ghost'), 'heather-mixing.jpg',
                'Heather looking toward the camera while mixing cake batter', 'Nice to meet y’all!')
    body += '''<section class="section band"><div class="wrap stack" style="gap:40px">
<div class="stack narrow" style="gap:10px"><p class="eyebrow">A little more about me</p><h2>A little creativity. A whole lot of heart.</h2><p class="lead">The artistic side of cake has always had my heart. The colors, the tiny details, the moment an idea finally comes together. Whether a design is soft and elegant or bright and a little over the top, I want it to feel personal to the person celebrating.</p></div>
<div class="split"><div class="stack"><h3>The art is my favorite part.</h3>
<p class="muted">There’s something special about making a cake that feels like someone. Their favorite things, their personality, their big moment. That’s the part I love: turning those little pieces into a design that makes them smile.</p>
<p class="muted">These days, I take on a limited number of custom projects as my health and schedule allow. That time creating means so much to me, and I put my heart into the details.</p></div>
<figure class="media" style="margin:0"><img src="img/heather-sprinkles.jpg" alt="Heather adding colorful sprinkles to pink and ivory cupcakes" loading="lazy"><figcaption class="caption">A little sprinkle of my happy place.</figcaption></figure></div>
<div class="split"><figure class="media" style="margin:0"><video autoplay muted loop playsinline preload="metadata" aria-label="Silent behind-the-scenes video of cake frosting being mixed"><source src="media/behind-the-scenes.mp4" type="video/mp4"></video><figcaption class="caption">A little behind-the-scenes sweetness</figcaption></figure>
<div class="stack"><h3>The part you don’t see in the pictures.</h3>
<p class="muted">I’ve lived with kidney disease since I was a little girl, and dialysis is now part of my everyday reality. Being diagnosed with calciphylaxis brought another incredibly difficult chapter, filled with pain, uncertainty, and days when even the simplest things feel overwhelming.</p>
<p class="muted">I’m still learning how to make room for healing, rest, and the things I love. Some days, that means creating. Other days, it means giving myself permission to slow down. I want to be honest about both. My health affects what I can take on, but it hasn’t taken away the artist in me.</p></div></div>
<div class="split"><div class="note stack" style="gap:10px"><h4>A little understanding means a lot.</h4><p class="muted">If you’d like to understand more about this part of my life, these resources are a good place to start.</p>
<a class="text-link" href="https://www.mayoclinic.org/diseases-conditions/calciphylaxis/symptoms-causes/syc-20370559">Learn about calciphylaxis (Mayo Clinic)</a>
<a class="text-link" href="https://www.kidney.org/kidney-topics/becoming-living-donor">Learn about living kidney donation (National Kidney Foundation)</a></div>
<figure class="media" style="margin:0;max-width:420px"><img src="img/heather-journey.jpg" alt="Heather sharing a personal moment from her treatment journey" loading="lazy"><figcaption class="caption">One day at a time.</figcaption></figure></div>
</div></section>
<section class="section"><div class="wrap stack" style="gap:28px">
<div class="stack" style="gap:8px"><p class="eyebrow">A few of my creations</p><h2>Made by me, with imagination!</h2><p class="lead">Every design has its own personality. These are a few favorites from my real cake portfolio.</p></div>
<div class="cards">
<figure class="card" style="margin:0"><img src="img/home-sculpted.jpg" alt="Sculpted ocean adventure cake handmade by Heather at Sprinkle Me Silly" loading="lazy"><figcaption class="card-body"><h3>Sculpted ocean adventure cake</h3></figcaption></figure>
<figure class="card" style="margin:0"><img src="img/cover-wedding-cakes.jpg" alt="Elegant wedding cake handmade by Heather at Sprinkle Me Silly" loading="lazy"><figcaption class="card-body"><h3>Elegant wedding cake</h3></figcaption></figure>
<figure class="card" style="margin:0"><img src="img/cover-party-cakes.jpg" alt="Colorful dinosaur birthday cake handmade by Heather at Sprinkle Me Silly" loading="lazy"><figcaption class="card-body"><h3>Colorful dinosaur birthday cake</h3></figcaption></figure>
</div><div>''' + btn('portfolio.html', 'Explore the Full Portfolio', 'ghost') + '''</div></div></section>'''
    body += cta('Your kindness means more than you know.', 'Whether you’ve trusted me with a celebration, sent a kind message, or simply stopped by to look at my work, thank you. Your patience and support mean so much as I balance my health with something I love. I’m grateful for every chance to bring a little sweetness to someone’s life, including my own. Love, Heather',
                btn('order.html', 'Order Request', 'ghost') + btn('flavor-shop.html', 'Explore Cake Flavors', 'ghost'))
    page('about-heather', body, 'about-heather.html')


# ---------------------------------------------------------------- FAQ
def faq():
    jump = '<nav class="cat-nav" aria-label="FAQ topics">' + ''.join(f'<a href="#{g["id"]}">{g["h2"]} ({len(g["qs"])})</a>' for g in D['faq']) + '<a href="#cake-guides">Cake Care &amp; Serving Guides</a></nav>'
    groups = ''
    for g in D['faq']:
        qas = ''.join(f'<details class="qa"><summary>{E(q["q"])}</summary><div class="a">{q["a"].replace("<table>", "<div class=table-wrap><table>").replace("</table>", "</table></div>")}</div></details>' for q in g['qs'])
        groups += f'<section class="faq-group" id="{g["id"]}"><h2>{g["h2"]}</h2>{qas}</section>'
    body = f'''<section class="page-hero"><div class="wrap stack"><p class="eyebrow">The sweet little details</p><h1>Sweet answers, <span class="accent">minus the fuss!</span></h1>
<p class="lead narrow">Ordering a cake shouldn’t feel complicated. Here are the things y’all ask me most, all in one spot!</p>
<div class="btn-row">{btn("order.html", "Get a Cake Quote")}{btn("flavor-shop.html", "Explore Flavors", "ghost")}{btn("order.html#before-you-order", "Before You Order", "ghost")}</div></div></section>
<section class="section band" style="padding-top:40px"><div class="wrap narrow">
<label class="skip" for="faq-search">Search questions</label><input type="search" id="faq-search" placeholder="Search questions, policies, cake care..." style="margin-bottom:20px">
{jump}
{groups}
<p id="faq-empty" class="lead" hidden style="margin-top:32px">I couldn’t find that one! Try another word or message me with your question.</p>
<div class="note stack" style="gap:10px;margin-top:48px"><h3>A little planning, a sweeter celebration.</h3>
<p class="muted">Custom cake requests require at least 14 days’ notice. More notice is always welcome. Dates are confirmed by Heather and are not reserved by sending a request.</p>
<p class="muted">Pickup is by appointment in Southaven. The address is confirmed once your order has been paid.</p>
<p class="muted">Delivery is $35 within 20 miles of the studio, plus $2 for each additional mile beyond 20 miles, based on one-way distance. Heather confirms the distance, availability and fee with your quote.</p></div>
</div></section>
<section class="section" id="cake-guides"><div class="wrap narrow stack" style="gap:8px">
<p class="eyebrow">Keeping the magic intact</p><h2 style="margin-bottom:16px">Cake Care &amp; Serving Guides</h2>
<details class="qa"><summary>Slice, slice, hooray!</summary><div class="a"><h3>A little guide to every sweet slice.</h3>
<iframe class="guide-frame" src="cake-guides.html?kind=cutting" title="Interactive cake cutting and portions guide" loading="lazy"></iframe>
<p>Learn how to cut manageable strips, then portion each strip. Party pieces are approximately 1½″ × 2″; smaller pieces are 1″ × 2″. This is a cutting example, not a total serving count.</p></div></details>
<details class="qa"><summary>What’s holding it together?</summary><div class="a"><h3>A little care goes a long way.</h3>
<iframe class="guide-frame" src="cake-guides.html?kind=supports" title="Interactive tiered cake dowel and support guide" loading="lazy"></iframe>
<p>Gallery photos and Studio designs are inspiration. Every real cake is handmade, so colors, finishes and structural details may vary.</p>
<p>Tiered cakes may contain non-edible support straws and wooden dowels. Separate tiers carefully and remove all supports and non-edible decorations before serving. Heather will confirm the supports used in your cake.</p>
<p>Keep your cake level during transport, away from heat and direct sunlight. Follow the care and storage instructions supplied with your order.</p></div></details>
<details class="qa"><summary>Give your cake the spotlight</summary><div class="a"><h3>Give that cake a proper stage.</h3>
<img src="img/stand-guide.svg" alt="Cake on a board above a larger flat stand. Stand top should be at least 2 inches larger than the board." style="max-width:420px" loading="lazy">
<p>These are Heather’s usual board sizes; confirm your finished cake’s measurement before buying a stand.</p>
<div class="table-wrap"><table><caption>Board and minimum stand sizes</caption><thead><tr><th>Bottom tier</th><th>Board</th><th>Min. stand</th></tr></thead><tbody>
<tr><td>4″</td><td>6″</td><td>8″</td></tr><tr><td>6″</td><td>8″</td><td>10″</td></tr><tr><td>8″</td><td>10″</td><td>12″</td></tr><tr><td>10″</td><td>12″</td><td>14″</td></tr><tr><td>12″</td><td>12″</td><td>14″</td></tr><tr><td>14″</td><td>14″</td><td>16″</td></tr></tbody></table></div>
<p>Choose a sturdy, weight-rated stand with a flat usable top at least 2″ larger than the cake board.</p>
<p>Cake stands are optional, for display only. You do not need a stand to serve or enjoy your cake. Cake stands are not supplied.</p></div></details>
<p class="muted" style="margin-top:24px">These answers are a quick guide. For the most current booking, payment and cancellation details, please read <a href="order.html#before-you-order">Before You Order</a> and the information on your invoice.</p>
</div></section>''' + cta('I’m here to help!', 'For the fastest response, send me a text or email. Have a cake idea? Start with the Order Request form.',
                         btn(f'mailto:{EMAIL}', 'Email Heather', 'ghost') + btn(SMS, f'Text {PHONE}', 'ghost') + btn('order.html', 'Order Request', 'ghost'))
    page('faq', body, 'faq.html')


# ---------------------------------------------------------------- Reviews
def reviews():
    body = f'''<section class="page-hero"><div class="wrap stack"><p class="eyebrow">Real stories · Real happy customers</p><h1>Sweet <span class="accent">Words</span></h1>
<p class="lead narrow">A little love from y’all means the world to me!</p>
<p class="muted narrow">From big birthdays to unforgettable celebrations, every sweet message makes my day. These are actual customer shoutouts shared in my “Say What” Instagram highlight, just as they appeared.</p>
<div class="btn-row">{btn("#customer-notes", "Read the Sweet Notes")}{btn("portfolio.html", "See the Cake Gallery", "ghost")}</div></div></section>
<section class="section band" id="customer-notes"><div class="wrap">
<div class="section-head"><div class="stack"><p class="eyebrow">Straight from my customers</p><h2>The sweet stuff they said</h2><p class="muted">Tap any note to make it bigger and read the original message. {len(D["reviews"])} real screenshots.</p></div></div>
<div class="reviews">{review_tiles()}</div>
</div></section>''' + cta('Ready to make something sweet?', 'Custom cakes from $185 · At least 14 days’ notice', btn('order.html', 'Order Request', 'ghost') + btn('portfolio.html', 'Browse Cakes', 'ghost'))
    page('sweet-words', body, 'sweet-words.html')


# ---------------------------------------------------------------- Contact
def contact():
    body = hero('Sprinkle Me Silly · Southaven, MS', 'Let’s talk <span class="accent">sweet things!</span>',
                ['Hey y’all, it’s Heather! Have a question, need help with an existing order, or just want to say hello? You’re in the right place. I take on a limited number of cake projects when my schedule allows.',
                 'Need a custom cake quote? There’s a separate order request link for that, so your request doesn’t get lost in my messages!'],
                btn('#contact-options', 'Get in Touch') + btn('order.html', 'Request a Quote', 'ghost'), 'heather-studio.jpg',
                'Heather smiling in her cake studio, wearing a pink apron', 'Hi, I’m Heather!')
    body += f'''<section class="section band" id="contact-options"><div class="wrap stack" style="gap:28px">
<div class="stack" style="gap:8px"><p class="eyebrow">How can I help?</p><h2>Choose what works for you!</h2><p class="lead">Here’s the easiest way to reach me, depending on what you need.</p></div>
<div class="tiles">
<div class="tile"><span class="tag">General questions</span><h3>Just need to chat?</h3><p>For general questions, follow-ups, or anything that isn’t a new cake quote, feel free to send me an email or text. I aim to reply within 2 business days. Replies may take longer during my unavailable days.</p>
<div class="btn-row" style="margin-top:10px">{btn(f"mailto:{EMAIL}?subject=Hello%20Sprinkle%20Me%20Silly", "Email Heather")}{btn(SMS, f"Text {PHONE}", "ghost")}</div></div>
<div class="tile"><span class="tag">Order Request · Cakes &amp; Treats</span><h3>Want something sweet?</h3><p>For cake quotes, custom treat pricing, or checking your event date, please use my Order Request form. That’s how I track orders and availability, so it’s the best way to make sure I receive everything!</p>
<div class="btn-row" style="margin-top:10px">{btn("order.html", "Order Request")}</div><a class="text-link" href="portfolio.html">Browse past designs</a><a class="text-link" href="flavor-shop.html">Explore cake flavors</a></div>
</div>
<div class="tiles">
<div class="tile"><h3>Email me</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>For general questions and existing order communication.</p></div>
<div class="tile"><h3>Text me</h3><p><a href="{SMS}">{PHONE}</a></p><p>Text is a convenient way to reach me when I’m available.</p></div>
<div class="tile"><h3>My availability</h3><p>Based in Southaven, MS, serving the Memphis metro area.</p><p>Generally unavailable Sunday through Tuesday. Home-based hobby baker, not a full-time or walk-in bakery.</p></div>
</div></div></section>
<section class="section" id="send-message"><div class="wrap split" style="align-items:flex-start">
<div class="stack"><p class="eyebrow">Just a quick message?</p><h2>Drop me a little note!</h2>
<p class="muted">Have a question that isn’t about requesting a quote? You can fill this out and it will open your email app with the message ready to send.</p>
<p class="muted">For a new cake or treats order, please <a href="order.html">use my Order Request form</a> instead. My Order Request form helps you check your date and gives me the details I need for an accurate quote.</p>
<div class="note stack" style="gap:8px"><h4>A little heads-up!</h4><p class="muted">Sprinkle Me Silly is a hobby, not a full-time bakery. I take on a limited number of custom cake projects when my schedule allows. I’m generally unavailable Sunday through Tuesday, so replies may take a little extra time.</p></div></div>
<form class="msg"><h3>Send Heather a message</h3>
<label>Your name *<input type="text" name="name" required placeholder="Your name" autocomplete="name"></label>
<label>Your email *<input type="email" name="email" required placeholder="you@example.com" autocomplete="email"></label>
<label>What’s this about?<select name="topic"><option>General question</option><option>Question about an existing order</option><option>Something else</option></select></label>
<label>Your message *<textarea name="message" required placeholder="Hey Heather! I wanted to ask..."></textarea></label>
<div class="btn-row"><button class="btn btn-primary" type="submit">Open Email to Send</button><button class="btn btn-ghost" type="button" id="msg-copy">Copy My Message</button></div>
<p class="status" role="status"></p>
<p class="muted" style="font-size:15px">This opens your email app with your message filled in. Your message is not sent automatically; you’ll need to press Send in your email app. If your device doesn’t open an email app, tap “Copy My Message” and paste it into a new email to <a href="mailto:{EMAIL}">{EMAIL}</a> directly.</p></form>
</div></section>''' + cta('Let’s make it sweet!', 'Browse my work, find a favorite design number, then submit your Order Request through the ordering link. I can’t wait to see what you have in mind!',
                         btn('order.html', 'Request a Cake Quote', 'ghost') + btn('portfolio.html', 'Explore My Portfolio', 'ghost'))
    page('contact', body, 'contact.html')


# ---------------------------------------------------------------- Order
POLICIES = [('Requests & availability', 'Submitting this form does not book or reserve your date. I’ll personally review your request and aim to reply within 2 business days to confirm availability.'),
            ('Your confirmed pickup window', 'Please arrive during your confirmed pickup window. Orders not collected within that window are forfeited, including all payments made. If you’re running late, contact Heather before your pickup window ends.'),
            ('Payments', 'Payment is due when you receive your invoice. Your order isn’t confirmed until I’ve approved your date and received the required payment. Unpaid invoices don’t reserve a date.'),
            ('If you need to cancel', 'Payments for customer cancellations are nonrefundable. Instead, the amount you’ve paid will be credited to your Sprinkle Me Silly account for a future order, subject to availability. Credits expire 1 year from the date they’re issued.'),
            ('If I have to cancel', 'I receive dialysis and manage a serious ongoing health condition. I plan carefully, but an unexpected health emergency, illness or severe weather may mean I cannot complete an order. If I have to cancel, you’ll be offered a full refund or a credit valid for 1 year. I’ll contact you as soon as possible. Thank you for understanding.'),
            ('Food allergies', 'My home kitchen is not allergen-free. Products may contain or come into contact with milk, eggs, peanuts, tree nuts, soy, and wheat. Tell me about any allergies before ordering; I can’t guarantee allergen-free treats.'),
            ('Handmade cake designs', 'Every cake is handmade and uniquely created. While I’ll do my best to bring your inspiration to life, slight variations in colors, decorations, and overall design are normal. That’s part of what makes each creation special! Have a favorite design? Each photo in my <a href="portfolio.html">cake and treat galleries</a> has a number (like PC025 or CP012). Add that reference to your Order Request wherever you can include design details, or share the number when you message me!')]


def order():
    pol = ''.join(f'<h4>{E(a)}</h4><p>{b}</p>' for a, b in POLICIES)
    body = hero('Order Request', 'Request a <span class="accent">Cake</span>',
                ['Custom cakes from $185 · At least 14 days’ notice', 'A request doesn’t reserve your date. I aim to reply within 2 business days.'],
                btn('#cake-enquiry', 'Start My Request') + btn('#before-you-order', 'Before You Order', 'ghost'), 'heather-flower.jpg',
                'Heather creating a delicate pink sugar flower in her cake studio')
    body += f'''<section class="section band" style="padding:40px 0"><div class="wrap narrow">
<details class="qa" id="before-you-order"><summary>Before you order</summary><div class="a">
<h3>Before I get this cake party started!</h3>
<p>Thank you for supporting my little cake hobby! Sprinkle Me Silly isn’t a full-time bakery. I’m a hobby baker who takes on a limited number of custom projects when my schedule allows. Please read these important details before sending your Order Request.</p>
{pol}
<p>Thanks for understanding and trusting me with your celebration! Love, Heather</p></div></details>
<details class="qa" id="cake-picks"><summary>View your Cake Picks</summary><div class="a">
<p>Paste saved image numbers into “Tell us about your cake.” <a href="portfolio.html">Browse the Cake Gallery</a></p>
<label for="picks-box" style="font-weight:500;color:var(--ink)">Image numbers for your request</label>
<textarea id="picks-box" readonly placeholder="Your saved image numbers will appear here." style="min-height:80px"></textarea>
<div class="btn-row"><button class="btn btn-primary" type="button" id="picks-copy">Copy Image Numbers</button><button class="btn btn-ghost" type="button" id="picks-clear">Clear</button></div>
<p class="status" id="picks-status" role="status"></p></div></details>
</div></section>
<section class="section" id="cake-enquiry" style="padding-top:40px"><div class="wrap narrow">
<div id="dcb-order-embed"><script src="https://www.dreamcakebuilder.com/embed.js" data-shop="sprinklemesilly" data-type="full" crossorigin="anonymous" async></script></div>
<p class="muted" style="margin-top:16px">Form not loading? <a href="{FORM}">Open the order form directly</a>.</p>
</div></section>'''
    page('order', body)


def privacy():
    body = f'''<section class="page-hero"><div class="wrap stack"><p class="eyebrow">A little care behind the cakes</p><h1>Privacy Policy</h1><p class="lead">Your celebration details deserve care, too.</p></div></section>
<section class="section band" style="padding-top:40px"><div class="wrap narrow prose">{D["privacy"]}</div></section>'''
    page('privacy-policy', body)


home(); portfolio(); flavors(); about(); faq(); reviews(); contact(); order(); privacy()
for s, n, t, p in CATS:
    gallery(s, n, p)
print('built')
