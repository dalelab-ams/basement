#!/usr/bin/env python3
"""Builds index.html and host.html from one shared header, menu and footer.  Run: python3 build.py"""
IG = "https://www.instagram.com/basement.ams/"
DM = "https://ig.me/m/basement.ams"
RA = "https://ra.co/clubs/284845"
MAPS = "https://maps.google.com/?q=Basement+Leidseplein+19+Amsterdam"
ARROW = '<svg class="arrow" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1.5 10.5l9-9M3.5 1.5h7v7"/></svg>'
B = '<svg class="mark" viewBox="284 161 808 828" role="img" aria-label="Basement"><path d="M284 161H833A201.5 201.5 0 0 1 843 564C700 560 630 455 621 250H620C612 480 530 566 284 571ZM284 574C530 574 610 640 617.5 885H618.5C626 650 720 575 875 574A207.5 207.5 0 0 1 885 989H284Z"/></svg>'

# Upcoming nights. A card removes itself once `end` has passed.
EVENTS = [
 dict(end="2027-01-01T04:00:00+01:00", day="31", mon="Dec", short="Thu 31 Dec · New Year's Eve",
      when="Thursday 31 December · 23:00 to 04:00", title="New Year's Eve",
      text="Count down to 2027 under Leidseplein. House all night, line-up to be announced. 18+.",
      img="img/floor-2.webp", alt="Dancers on the Basement floor in red light", pos="50% 30%",
      url="https://ra.co/events/2608867", cta="Tickets from €20"),
 dict(end="2027-01-24T05:00:00+01:00", day="23", mon="Jan", short="Sat 23 Jan · She Moves First",
      when="Saturday 23 January · January Edition", title="She Moves First",
      text="Afro house, Latin house and tech house with KXAZANOVA, Diego Alviarez and Jhon Barrera. Ladies free all night.",
      img="img/smf-23-01.webp", alt="She Moves First flyer, 23 January 2027", pos="50% 50%",
      url="https://www.fourvenues.com/dale-reggaeton/JFB5", cta="Tickets"),
 dict(end="2027-01-31T05:00:00+01:00", day="30", mon="Jan", short="Sat 30 Jan · Marco Melissen",
      when="Saturday 30 January · from 22:00", title="Marco Melissen, All Night Long",
      text="One DJ, the whole night: house, disco, French house and club classics.",
      img="img/decks.webp", alt="The DJ booth at Basement", pos="50% 70%",
      url=RA, cta="More info"),
]

def page(title, desc, body, home=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0a0606">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://dalelab-ams.github.io/basement/img/og.jpg?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.png">
<link rel="preload" href="fonts/redhat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="top">
  <a href="{home or '#top'}" aria-label="Basement, home"><img class="word" src="img/wordmark.webp" alt="Basement" width="1788" height="167"></a>
  <nav aria-label="Main">
    <a class="l" href="{home}#events">Events</a>
    <a class="l" href="{home}#club">The Club</a>
    <a class="l" href="host.html">Host a night</a>
    <a class="btn btn--sm" href="{home}#events">Tickets{ARROW}</a>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
  </nav>
</header>
<div class="menu" id="menu">
  <a class="big" href="{home}#events">Events</a>
  <a class="big" href="{home}#club">The Club</a>
  <a class="big" href="host.html">Host a night</a>
  <a class="big" href="{IG}" target="_blank" rel="noopener">Instagram</a>
  <div class="foot label"><span>Leidseplein 19, Amsterdam</span><span>House &amp; Disco</span><span>18+</span></div>
</div>
{body}
<footer>
  <div class="fgrid">
    {B}
    <div>
      <p><strong>Basement Amsterdam</strong><br>Leidseplein 19, 1017 PS Amsterdam<br>Downstairs at Heineken Hoek</p>
    </div>
    <div class="links">
      <a href="{IG}" target="_blank" rel="noopener">Instagram{ARROW}</a>
      <a href="{RA}" target="_blank" rel="noopener">Resident Advisor{ARROW}</a>
      <a href="{MAPS}" target="_blank" rel="noopener">Directions{ARROW}</a>
      <a href="host.html">Host a night{ARROW}</a>
    </div>
  </div>
  <div class="legal"><span>© 2026 Basement Amsterdam</span><span>Website preview, not yet official</span><span>18+ · Valid ID required</span></div>
</footer>
<div class="cursor" aria-hidden="true"><span>Tickets</span></div>
<script src="script.js"></script>
</body>
</html>
'''

cards = "\n".join(f'''    <article class="card rv" data-end="{e['end']}" data-short="{e['short']}">
      <div class="ph"><img src="{e['img']}" alt="{e['alt']}" loading="lazy" style="object-position:{e['pos']}"><div class="date"><b>{e['day']}</b><span>{e['mon']}</span></div></div>
      <div class="tx">
        <p class="when">{e['when']}</p>
        <h3>{e['title']}</h3>
        <p>{e['text']}</p>
        <a class="btn btn--sm" href="{e['url']}" target="_blank" rel="noopener">{e['cta']}{ARROW}</a>
      </div>
    </article>''' for e in EVENTS)

tick = "".join(f"<span>{t}</span>" for t in ["The era of intimate nights","House &amp; Disco","Leidseplein 19","Amsterdam","220 people, one room"]*2)

index = f'''<div class="intro" aria-hidden="true">{B}</div>
<main id="top">
<section class="hero">
  <img class="poster" src="img/hero-wide.jpg" alt="" aria-hidden="true">
  <video muted loop playsinline preload="none" aria-hidden="true"></video>
  <div class="beams" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <div class="in">
    <button class="logo3d" aria-label="Spin the Basement logo">
      <span class="spin">
        <span class="bvid"></span>
        <svg class="edge" viewBox="284 161 808 828" aria-hidden="true"><path d="M284 161H833A201.5 201.5 0 0 1 843 564C700 560 630 455 621 250H620C612 480 530 566 284 571ZM284 574C530 574 610 640 617.5 885H618.5C626 650 720 575 875 574A207.5 207.5 0 0 1 885 989H284Z"/></svg>
        <svg class="starspin" viewBox="-50 -50 100 100" aria-hidden="true"><path d="M0-50C4-16 16-4 50 0 16 4 4 16 0 50-4 16-16 4-50 0-16-4-4-16 0-50Z"/></svg>
      </span>
    </button>
    <h1><img class="word" src="img/wordmark.webp" alt="Basement Amsterdam" width="1788" height="167"></h1>
    <p class="tag label">The era of intimate nights · House &amp; Disco</p>
    <a class="btn" href="#events">Tickets{ARROW}</a>
  </div>
  <a class="next label" href="#events">Next up<b></b></a>
</section>

<section class="sec cream" id="events">
  <div class="headrow">
    <div><p class="label">Programme</p><h2 class="h-xl split">Upcoming<br>events</h2></div>
    <a class="under" href="{RA}" target="_blank" rel="noopener">View all events{ARROW}</a>
  </div>
  <div class="cards">
{cards}
  </div>
  <p class="empty" hidden>New dates are on the way. Follow <a class="under" href="{IG}">@basement.ams</a> to hear first.</p>
</section>

<section class="portal" id="club">
  <div class="stick">
    <div class="rows" aria-hidden="true">
      <p class="row r1">Intimate nights · Intimate nights · Intimate nights · Intimate nights ·</p>
      <p class="row r2">House &amp; Disco · House &amp; Disco · House &amp; Disco · House &amp; Disco ·</p>
      <p class="row r3">Leidseplein 19 · Leidseplein 19 · Leidseplein 19 · Leidseplein 19 ·</p>
    </div>
    <div class="star"><img src="img/booth.webp" alt="A DJ playing under the Basement neon sign, the crowd in front of the booth"></div>
    <div class="in">
      <h2>The Club</h2>
      <div class="rule"></div>
      <p class="label">Leidseplein 19 — Amsterdam</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="about">
    <div class="rv">
      <h2 class="h-lg split">Electronic music,<br>back in the centre<br>of the city.</h2>
      <p class="lead" style="margin-top:28px">Basement is a small room under Leidseplein built for one thing: a good night on a good sound system. Quality doesn't have to be at the edge of town.</p>
      <p style="margin-top:1em;max-width:34em;opacity:.82">No VIP deck and no bottle parade. The booth is on the floor, the ceiling is low, and with 220 people the room is full. House and disco first, and the people who play here play long.</p>
    </div>
    <dl class="facts rv">
      <div><dt>Address</dt><dd>Leidseplein 19, 1017 PS<br><a href="{MAPS}" target="_blank" rel="noopener">Directions</a></dd></div>
      <div><dt>Where</dt><dd>Downstairs at Heineken Hoek</dd></div>
      <div><dt>Capacity</dt><dd data-count="220">220</dd></div>
      <div><dt>Sound</dt><dd>House &amp; Disco</dd></div>
      <div><dt>Entry</dt><dd>18+, valid ID</dd></div>
      <div><dt>Follow</dt><dd><a href="{IG}" target="_blank" rel="noopener">@basement.ams</a></dd></div>
    </dl>
  </div>
  <div class="grid">
    <figure data-par="-.10" class="g1 rv"><img src="img/floor-1.webp" alt="A dancer with her eyes closed in red light" loading="lazy"></figure>
    <figure data-par=".06" class="g2 rv"><img src="img/room.webp" alt="The empty room with red spotlights on the floor" loading="lazy"></figure>
    <figure data-par="-.07" class="g3 rv"><img src="img/bar.webp" alt="A bartender pouring a drink at the bar" loading="lazy"></figure>
    <figure data-par=".10" class="g4 rv"><img src="img/lights.webp" alt="The crowd under blue light tubes" loading="lazy"></figure>
    <figure data-par="-.05" class="g5 rv"><img src="img/sound.webp" alt="A speaker of the Basement sound system" loading="lazy" style="object-position:50% 70%"></figure>
    <figure data-par=".08" class="g5 rv"><img src="img/floor-3.webp" alt="Two friends hugging on the dance floor" loading="lazy" style="object-position:50% 40%"></figure>
    <figure data-par="-.06" class="g2 rv"><img src="img/cabinet.webp" alt="The Basement speaker cabinet lit from above" loading="lazy"></figure>
  </div>
</section>

<section class="sec cream">
  <div class="band rv">
    <div><p class="label" style="margin-bottom:14px">Promoters &amp; collectives</p><h2 class="h-xl split">Host your<br>night here</h2>
    <p class="lead" style="margin-top:24px">Got a concept that belongs in a 220-capacity room on Leidseplein? Tell us about it.</p></div>
    <a class="btn" href="host.html">How it works{ARROW}</a>
  </div>
</section>
</main>'''

host = f'''<main id="top">
<section class="phero">
  <img src="img/floor-2.webp" alt="" aria-hidden="true" style="object-position:50% 28%">
  <div class="in">
    <p class="label">Promoters, collectives &amp; labels</p>
    <h1 class="h-xl split now">Bring your night<br>to Leidseplein</h1>
    <p class="lead">Basement works with organisers who have a clear sound and a crowd that follows them. If that is you, we would like to hear your idea.</p>
  </div>
</section>

<section class="sec cream">
  <div class="headrow"><div><p class="label">What you get</p><h2 class="h-lg">A room that is full at 220</h2></div></div>
  <div class="three">
    <div class="rv"><p class="n">01</p><h3>The room</h3><p>One floor, a low ceiling and the booth at crowd height. 220 people is a sold-out night, so your first edition already looks and feels busy.</p></div>
    <div class="rv"><p class="n">02</p><h3>The set-up</h3><p>A club sound system, a Pioneer DJ booth and club lighting are in place. You bring the music and the people.</p></div>
    <div class="rv"><p class="n">03</p><h3>The location</h3><p>Leidseplein 19, downstairs at Heineken Hoek. Trams stop at the door and the square is busy every night of the week.</p></div>
  </div>
</section>

<section class="sec">
  <div class="pitch">
    <div class="rv">
      <h2 class="h-lg">Send us your pitch</h2>
      <p class="lead" style="margin-top:24px">A short message is enough to start. These five things help us answer quickly:</p>
      <ul>
        <li><b>1</b><span>Who you are and what you have organised before</span></li>
        <li><b>2</b><span>The concept and the music, in two or three lines</span></li>
        <li><b>3</b><span>The dates you have in mind</span></li>
        <li><b>4</b><span>How many people you expect and how you reach them</span></li>
        <li><b>5</b><span>Links: Instagram, earlier editions, mixes</span></li>
      </ul>
    </div>
    <div class="rv">
      <form id="pitch">
        <div><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
        <div><label for="f-brand">Organisation or brand</label><input id="f-brand" name="brand" required autocomplete="organization"></div>
        <div><label for="f-contact">Email or phone</label><input id="f-contact" name="contact" required></div>
        <div><label for="f-dates">Preferred dates</label><input id="f-dates" name="dates" placeholder="e.g. a Saturday in March"></div>
        <div class="full"><label for="f-music">Music</label><input id="f-music" name="music" placeholder="e.g. house, disco, afro house"></div>
        <div class="full"><label for="f-concept">Your concept</label><textarea id="f-concept" name="concept" required></textarea></div>
        <div class="full"><label for="f-links">Links</label><input id="f-links" name="links" placeholder="Instagram, aftermovie, mix"></div>
        <div class="full"><button class="btn" type="submit">Prepare my message{ARROW}</button></div>
        <p class="note full">Nothing is stored on this site. Your message is copied so you can paste it in a direct message to @basement.ams.</p>
      </form>
      <div class="done" role="status" style="margin-top:22px">
        <p><strong>Copied.</strong> Open Instagram and paste it in a message to us.</p>
        <pre style="white-space:pre-wrap;font:inherit;font-size:.9rem;opacity:.8;margin:12px 0 18px"></pre>
        <a class="btn btn--sm" href="{DM}" target="_blank" rel="noopener">Message @basement.ams{ARROW}</a>
      </div>
    </div>
  </div>
</section>
</main>'''

open("index.html","w").write(page("Basement Amsterdam · House & Disco at Leidseplein 19","Basement is an intimate 220-capacity club under Leidseplein in Amsterdam. House and disco, upcoming events and tickets.",index))
open("host.html","w").write(page("Host a night · Basement Amsterdam","Promoters, collectives and labels: bring your night to Basement, a 220-capacity club at Leidseplein 19, Amsterdam.",host,home="index.html"))
print("ok")
