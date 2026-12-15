#!/usr/bin/env python3
"""Writes the four public pages from the texts below.
Run `python3 src/build.py` after a change and commit the generated HTML too."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = (ROOT / "src/mark.svg").read_text()
V = "2"  # raise when site.css or site.js changes, so browsers fetch the new file
MAIL = "hallo@bisquebytes.pro"


def t(de, en):
    return f'<span data-lang="de">{de}</span><span data-lang="en">{en}</span>'


def link(page, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{page}" data-page="{page}">{text}</a>'


def mail(subject, text, cls="cta"):
    return f'<a class="{cls}" href="mailto:{MAIL}?subject={subject}">{text}</a>'


LOGO = '<svg aria-hidden="true"><use href="#bbMark"/></svg>'
ICON = {
    "card": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "box": '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "people": '<circle cx="9" cy="8" r="3"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.3"/><path d="M15.5 14.2c2.6-.3 4.5 1.3 5 4.3"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18M9 15l2 2 4-4"/>',
    "gift": '<rect x="3" y="10" width="18" height="11" rx="1.5"/><path d="M2 7h20v3H2zM12 7v14M12 7C10 2.5 6 3.5 7.5 7M12 7c2-4.5 6-3.5 4.5 0"/>',
    "photo": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "qr": '<rect x="4" y="4" width="6" height="6"/><rect x="14" y="4" width="6" height="6"/><rect x="4" y="14" width="6" height="6"/><path d="M14 14h2v2M20 14v2M14 20h2M20 20h-1v-1"/>',
    "bell": '<path d="M6 16v-5a6 6 0 0 1 12 0v5l2 2H4zM10 20.5a2 2 0 0 0 4 0"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16 9.5"/>',
    "cart": '<path d="M3 4h3l2.4 11h9.8L21 7H7"/><circle cx="10" cy="19.5" r="1.3"/><circle cx="17" cy="19.5" r="1.3"/>',
}


def icon(name, cls="ico"):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[name]}</svg></span>'


NAV = [
    ("index.html", t("Übersicht", "Overview")),
    ("kreativstudios.html", t("Für Kreativstudios", "For studios")),
    ("grosshaendler.html", t("Für Grosshändler", "For wholesalers")),
    ("app.html", t("Die App", "The app")),
]

FLOWS = [
    ("card", ("Finanz-Fluss", "Finance Flow"),
     ("Jede Zahlung – von der App-Buchung bis in die Buchhaltung.", "Every payment, from the booking in the app to the books."),
     [("Buchung &amp; Gutscheinkauf in der App", "Booking &amp; voucher purchase in the app"),
      ("Gutschein- &amp; Geschenk-Übertrag per App", "Vouchers &amp; gifts passed on in the app"),
      ("Kasse vor Ort (Karte, Mobile &amp; Bar)", "Till on site (card, mobile &amp; cash)"),
      ("Tagesabschluss", "Daily closing"),
      ("Automatisierte Buchhaltung &amp; Export", "Automated accounting &amp; export")]),
    ("box", ("Waren- &amp; Prozess-Fluss", "Goods &amp; Process Flow"),
     ("Jedes Material &amp; Kunstwerk – vom Grosshändler-Katalog bis zur Scan-Übergabe.", "Every material and artwork, from the wholesaler’s catalogue to the scan at handover."),
     [("Grosshändler-Katalog im System", "Wholesaler catalogue in the system"),
      ("Wareneingang &amp; Echtzeit-Lager", "Goods in &amp; real-time stock"),
      ("Kunstwerk-Erfassung &amp; QR-Laufzettel", "Artwork check-in &amp; QR tag"),
      ("Brennprozess (Glasiert &amp; Gebrannt)", "Kiln process (glazed &amp; fired)"),
      ("Abholregal &amp; Scan-Ausbuchung", "Pickup shelf &amp; scan-out")]),
    ("chat", ("Kommunikations-Fluss", "Communication Flow"),
     ("Die richtige Nachricht zur richtigen Zeit – vollautomatisch per App, Messenger &amp; Mail.", "The right message at the right time, automatically by app, messenger and email."),
     [("Buchungs- &amp; Gutschein&shy;bestätigung", "Booking &amp; voucher confirmation"),
      ("Termin-Erinnerung &amp; Geschenk-Info", "Appointment reminder &amp; gift notice"),
      ("Status: Glasiert &amp; Abholbereit", "Status: glazed &amp; ready for pickup"),
      ("Abhol-Erinnerung &amp; Feedback", "Pickup reminder &amp; feedback"),
      ("Wiederbesuchs-Impuls in der App", "Invitation to return in the app")]),
    ("people", ("Gäste- &amp; App-Fluss", "Guest &amp; App Flow"),
     ("Jeder Gast – von der Buchung bis zur Abholung alles in einer App.", "Every guest, from booking to pickup, all in one app."),
     [("Platz &amp; Workshop buchen (App)", "Book a seat or workshop (app)"),
      ("Gutscheine verwalten &amp; verschenken", "Manage &amp; give vouchers"),
      ("Check-in &amp; Kunstwerk-Erfassung", "Check-in &amp; artwork registration"),
      ("Brennstatus &amp; Abholschein", "Kiln status &amp; pickup slip"),
      ("QR-Abholung &amp; Neu-Buchung", "QR pickup &amp; next booking")]),
]


def flow(i):
    ic, name, text, steps = FLOWS[i]
    li = "\n".join(f"          <li>{t(*s)}</li>" for s in steps)
    return f"""      <article class="flowrow">
        <div class="flow-head">
          {icon(ic, "flow-ico")}
          <span class="flow-num">0{i + 1}</span>
          <h3>{t(*name)}</h3>
          <p>{t(*text)}</p>
        </div>
        <ol class="track">
{li}
        </ol>
      </article>"""


def section(title, lead, body, cls="", sid=""):
    a = (f' class="{cls}"' if cls else "") + (f' id="{sid}"' if sid else "")
    p = f'\n      <p class="section-lead">{lead}</p>' if lead else ""
    return f"""  <section{a}>
    <div class="wrap">
      <h2>{title}</h2>{p}
{body}
    </div>
  </section>
"""


def items(rows):
    return '      <div class="list">\n' + "\n".join(
        f"        <div>{icon(i)}<h3>{h}</h3><p>{p}</p></div>" for i, h, p in rows) + "\n      </div>"


def steps(rows):
    return '      <ol class="track">\n' + "\n".join(f"        <li><b>{h}</b>{p}</li>" for h, p in rows) + "\n      </ol>"


def ticks(rows):
    return '<ul class="ticks">' + "".join(f"<li>{r}</li>" for r in rows) + "</ul>"


def contact(title, text, subject, label):
    return f"""  <section class="contact" id="kontakt">
    <div class="wrap">
      {LOGO}
      <h2>{title}</h2>
      <p>{text}</p>
      {mail(subject, label)}
      <a class="mail" href="mailto:{MAIL}">{MAIL}</a>
    </div>
  </section>
"""


SHOWROOM = f"""  <section class="showroom">
    <div class="wrap">
      <h2>{t("Überzeugen Sie sich selbst", "See it for yourself")}</h2>
      <p>{t("Die Basis von Bisque &amp; Bytes läuft jeden Tag in unseren eigenen Studios in", "The core of Bisque &amp; Bytes runs every day in our own studios in")}
        <a href="https://www.crea.cafe/visit?cafe=hohenems" target="_blank" rel="noopener">Hohenems</a> {t("und", "and")}
        <a href="https://www.crea.cafe/visit?cafe=dornbirn" target="_blank" rel="noopener">Dornbirn</a>, Vorarlberg.
        {t("Besuchen Sie uns und sehen Sie das System im Einsatz.", "Visit us and see the system at work.")}</p>
    </div>
  </section>
"""


def page(fn, title, title_en, desc, kicker, h1, lead, actions, art, main):
    nav = "\n".join(
        f'        <a href="{f}" data-page="{f}"{" aria-current=" + chr(34) + "page" + chr(34) if f == fn else ""}>{n}</a>' for f, n in NAV)
    foot = "\n".join(f"      {link(f, n)}" for f, n in NAV)
    url = "https://bisquebytes.pro/" + ("" if fn == "index.html" else fn)
    html = f"""<!DOCTYPE html>
<html lang="de" data-title-en="{title_en}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://bisquebytes.pro/icon-512.png">
<meta name="theme-color" content="#22106a">
<link rel="icon" href="favicon.svg?v=2" type="image/svg+xml">
<link rel="icon" href="favicon-32.png?v=2" sizes="32x32" type="image/png">
<link rel="shortcut icon" href="favicon.ico?v=2">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<link rel="manifest" href="site.webmanifest">
<script>document.documentElement.className = 'js';</script>
<link rel="stylesheet" href="site.css?v={V}">
</head>
<body>
{MARK}<header>
  <div class="wrap">
    <div class="topbar">
      <a class="brand" href="index.html" data-page="index.html" aria-label="Bisque &amp; Bytes">
        {LOGO}
        <span class="brand-text"><span class="brand-name">Bisque &amp; Bytes</span><span class="brand-claim">Powering creativity.</span></span>
      </a>
      <nav class="nav" id="nav" aria-label="Navigation">
{nav}
      </nav>
      <div class="lang" role="group" aria-label="Sprache / Language">
        <button type="button" data-set-lang="de" aria-pressed="true">DE</button>
        <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
      </div>
      <button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav">{t("Menü", "Menu")}</button>
    </div>
    <div class="hero">
      <div>
        <p class="soon">{kicker}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
        <div class="actions">
          {actions}
        </div>
      </div>
      <div class="art" aria-hidden="true">
{art}
      </div>
    </div>
  </div>
</header>

<main>
{main}</main>

<footer>
  <div class="wrap">
    <span>© 2026 Bisque &amp; Bytes</span>
    <nav aria-label="Footer">
{foot}
      <a href="impressum.html">{t("Impressum", "Legal notice")}</a>
      <a href="datenschutz.html">{t("Datenschutz", "Privacy")}</a>
    </nav>
  </div>
</footer>
<script src="site.js?v={V}"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "7bf5cd47c0ba4b5bbfbaec0dc085c44b"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    (ROOT / fn).write_text(html)


# ---------------------------------------------------------------- hero views
def bar(de, en, right):
    return f'<div class="dv-bar">{LOGO}<span class="dv-title">{t(de, en)}</span><span class="dv-date">{right}</span></div>'


SAT = t("Sa, 19. Dez.", "Sat, 19 Dec")
BARS = "".join(f'<i style="height:{h}%"></i>' for h in (38, 52, 45, 61, 58, 86)) + '<i class="now" style="height:72%"></i>'
DASH = f"""        <div class="device">
          {bar("Heute im Studio", "Today in the studio", SAT)}
          <div class="kpis">
            <div><b>1.842</b>{t("Umsatz", "Revenue")}</div>
            <div><b>37</b>{t("Im Brennofen", "In the kiln")}</div>
            <div><b>58</b>{t("Nachrichten", "Messages")}</div>
            <div><b>24</b>{t("Gäste", "Guests")}</div>
          </div>
          <div class="dv-chart">{BARS}</div>
          <ul class="dv-list">
            <li><time>10:00</time>{t("Familie · 4 Plätze", "Family · 4 seats")}<em class="ok">{t("eingecheckt", "checked in")}</em></li>
            <li><time>14:00</time>{t("Kindergeburtstag · 8 Plätze", "Kids’ party · 8 seats")}<em>{t("bezahlt", "paid")}</em></li>
            <li><time>16:30</time>{t("Firmenevent · 12 Plätze", "Team event · 12 seats")}<em>{t("Anzahlung", "deposit")}</em></li>
          </ul>
        </div>
        <div class="note note-a"><b>{t("Glasiert &amp; abholbereit", "Glazed &amp; ready")}</b>{t("Ihre Tasse wartet in Regal B3.", "Your mug is waiting on shelf B3.")}</div>
        <div class="note note-b"><b>{t("Gutschein verkauft", "Gift voucher sold")}</b>{t("Um 22:41, das Studio war längst zu.", "At 22:41, long after closing time.")}</div>"""

PLAN = f"""        <div class="device">
          {bar("Tischplan", "Table plan", SAT)}
          <div class="plan">
            <span class="h"></span><span class="h">{t("Tisch", "Table")} 1</span><span class="h">{t("Tisch", "Table")} 2</span><span class="h">{t("Tisch", "Table")} 3</span><span class="h">{t("Tisch", "Table")} 4</span>
            <span class="t">10:00</span><span class="b">{t("Familie", "Family")}</span><span class="f"></span><span class="b w2">{t("Freundinnen · 5", "Friends · 5")}</span>
            <span class="t">12:00</span><span class="g w2">{t("Workshop · 8", "Workshop · 8")}</span><span class="b">{t("Paar", "Couple")}</span><span class="f"></span>
            <span class="t">14:00</span><span class="g w3">{t("Kindergeburtstag · 10", "Kids’ party · 10")}</span><span class="b">{t("Familie", "Family")}</span>
            <span class="t">16:30</span><span class="b w4">{t("Firmenevent · 16 Plätze", "Team event · 16 seats")}</span>
          </div>
        </div>"""

ORDER = f"""        <div class="device">
          {bar("Bestellvorschlag", "Suggested order", t("Mindestbestand erreicht", "Minimum stock reached"))}
          <ul class="dv-list">
            <li>{t("Tasse klassisch, Rohling", "Classic mug, bisque")}<em>{t("noch 6 · bestellen 48", "6 left · order 48")}</em></li>
            <li>{t("Teller 21 cm, Rohling", "Plate 21 cm, bisque")}<em>{t("noch 4 · bestellen 24", "4 left · order 24")}</em></li>
            <li>{t("Müslischale, Rohling", "Cereal bowl, bisque")}<em>{t("noch 9 · bestellen 24", "9 left · order 24")}</em></li>
            <li>{t("Glasur transparent, 5 l", "Clear glaze, 5 l")}<em>{t("noch 1 · bestellen 2", "1 left · order 2")}</em></li>
          </ul>
          <span class="dv-btn">{t("Beim Grosshändler bestellen", "Order from the wholesaler")}</span>
        </div>"""

# Decorative pattern only, not a readable code.
_cells = [(x, y) for y in range(13) for x in range(13) if (x * 7 + y * 11 + x * y) % 5 < 2
          and not (x < 5 and y < 5) and not (x > 7 and y < 5) and not (x < 5 and y > 7)]
QR = ('<svg class="qr" viewBox="0 0 13 13" fill="#22106a">' + "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for x, y in _cells)
      + "".join(f'<path fill-rule="evenodd" d="M{x} {y}h4v4h-4zM{x + .8} {y + .8}h2.4v2.4h-2.4z"/><rect x="{x + 1.4}" y="{y + 1.4}" width="1.2" height="1.2"/>' for x, y in ((0, 0), (9, 0), (0, 9))) + "</svg>")
PHONE = f"""        <div class="phone">
          <div class="dv-bar">{LOGO}<span class="dv-title">{t("Mein Kunstwerk", "My artwork")}</span></div>
          <h3>{t("Tasse mit Punkten", "Dotted mug")}</h3>
          <small>{t("Laufzettel", "Tag")} 0247</small>
          {QR}
          <ol class="prog">
            <li>{t("Erfasst mit Foto", "Registered with photo")}</li>
            <li>{t("Glasiert", "Glazed")}</li>
            <li>{t("Gebrannt", "Fired")}</li>
            <li>{t("Abholbereit", "Ready for pickup")}</li>
          </ol>
        </div>"""

SOON = t("Bald verfügbar · Deutschland &amp; Schweiz", "Coming soon · Germany &amp; Switzerland")
DEMO = "Bisque%20%26%20Bytes%20-%20Live-Demo"
PARTNER = "Bisque%20%26%20Bytes%20-%20Partnerprogramm"

# ---------------------------------------------------------------- overview
page("index.html",
     "Bisque &amp; Bytes – Das Betriebssystem für Kreativstudios &amp; Grosshändler",
     "Bisque &amp; Bytes – The operating system for creative studios &amp; wholesalers",
     "Buchung, Gutscheine, Kasse, Lager, Buchhaltung und Gäste-App in einer Plattform für Kreativstudios in Deutschland und der Schweiz, verbunden mit dem Grosshändler. Bald verfügbar.",
     SOON,
     t("Das komplette Betriebssystem für Kreativstudios – direkt verbunden mit dem Grosshändler.",
       "The complete operating system for creative studios, connected directly to the wholesaler."),
     t("Buchungssystem, Gutscheine, Kasse, Echtzeit-Lager, Buchhaltung und unsere Gäste- &amp; Brennofen-App in einer nahtlosen Plattform. Inklusive hinterlegtem Grosshändler-Katalog.",
       "Bookings, vouchers, till, real-time stock, accounting and our guest &amp; kiln app in one seamless platform. With the wholesaler’s catalogue built in."),
     link("kreativstudios.html", t("Für Kreativstudios", "For creative studios"), "cta") + "\n          "
     + link("grosshaendler.html", t("Partnerprogramm für Grosshändler", "Partner programme for wholesalers"), "more"),
     DASH,
     section(t("Ein System statt Zettelwirtschaft und Insellösungen", "One system instead of paper slips and separate tools"),
             t("Vier Flüsse halten ein Studio am Laufen. Von der ersten Online-Reservierung über den QR-Laufzettel im Brennprozess bis zur Nachbestellung beim Grosshändler greift jeder Schritt in den nächsten.",
               "Four flows keep a studio running. From the first online booking to the QR tag in the kiln and the reorder at the wholesaler, each step leads into the next."),
             "\n".join(flow(i) for i in range(4)), sid="flows")
     + section(t("Für Studios und für ihre Lieferanten", "For studios and for their suppliers"), "",
               f"""      <div class="two">
        <div>
          <h3>{t("Mehr Zeit für Gäste, kein Zettelchaos", "More time for guests, no paper chaos")}</h3>
          <p>{t("Ob Keramikmalen, Tufting, Leinwand-Workshops oder Manufaktur-Events: Tischbuchungen, Gutscheine, Kasse, Brennprozess und Lagerbestand in einem einzigen System.",
               "Pottery painting, tufting, canvas workshops or factory events: table bookings, vouchers, till, kiln process and stock in a single system.")}</p>
          {link("kreativstudios.html", t("Die Lösung für Kreativstudios", "The solution for creative studios"))}
        </div>
        <div>
          <h3>{t("Ihr Katalog als Standard im Studio-Alltag", "Your catalogue at the heart of the studio")}</h3>
          <p>{t("Wir hinterlegen Ihren Artikelstamm im System. Sinkt der Bestand im Studio, bestellt der Kunde mit einem Klick direkt bei Ihnen nach – ohne eigenen IT-Aufwand für Sie.",
               "We load your product range into the system. When stock runs low, the studio reorders from you with one click, with no IT work on your side.")}</p>
          {link("grosshaendler.html", t("Distributor werden", "Become a distributor"))}
        </div>
      </div>""", "tint")
     + SHOWROOM
     + contact(t("Bereit für den digitalen Studio-Alltag?", "Ready for the digital studio?"),
               t("Wir starten mit ausgewählten Pilot-Studios. Vereinbaren Sie eine unverbindliche Live-Demo von 20 Minuten oder erfahren Sie, wie Sie als Grosshändler Vertriebspartner werden.",
                 "We are starting with selected pilot studios. Book a free 20-minute live demo, or find out how to become a distribution partner as a wholesaler."),
               DEMO, t("Live-Demo vereinbaren", "Book a live demo")))

# ---------------------------------------------------------------- studios
page("kreativstudios.html",
     "Für Kreativstudios – Bisque &amp; Bytes", "For creative studios – Bisque &amp; Bytes",
     "Buchung, App, Kasse, Brennprozess, Buchhaltung und Grosshändler-Katalog in einem System für Kreativstudios in Deutschland und der Schweiz.",
     SOON,
     t("Das Betriebssystem für moderne Kreativstudios.", "The operating system for modern creative studios."),
     t("Buchung, App, Kasse, Brennprozess, Buchhaltung und der Grosshändler-Katalog in einem nahtlosen System.",
       "Bookings, app, till, kiln process, accounting and the wholesaler’s catalogue in one seamless system."),
     mail(DEMO, t("Live-Demo vereinbaren", "Book a live demo")) + f'\n          <a class="more" href="#flows">{t("Die 4 Flüsse entdecken", "See the 4 flows")}</a>',
     PLAN,
     f"""  <div class="strip">
    <div class="wrap">
      <div><b>{t("Deutschland &amp; Schweiz", "Germany &amp; Switzerland")}</b>{t("Entwickelt für die Anforderungen beider Länder", "Developed for the requirements of both countries")}</div>
      <div><b>{t("Cloud &amp; App", "Cloud &amp; app")}</b>{t("Im Studio, im Büro und auf dem Handy der Gäste", "In the studio, in the office and on your guests’ phones")}</div>
      <div><b>{t("Ihre Marke", "Your brand")}</b>{t("Eigene Studio-Webseite mit Buchung und Gutschein-Shop", "Your own studio website with bookings and voucher shop")}</div>
      <div><b>{t("Grosshändler-Katalog", "Wholesaler catalogue")}</b>{t("Artikel, Bilder und Preise direkt im System", "Products, pictures and prices in the system")}</div>
    </div>
  </div>
"""
     + section(t("Vier Flüsse. Ein durchgängiger Takt.", "Four flows. One steady rhythm."),
               t("Vom ersten Klick Ihres Gastes bis zur Nachbestellung beim Grosshändler greift alles ineinander.",
                 "From your guest’s first click to the reorder at the wholesaler, everything works together."),
               "\n".join(flow(i) for i in range(4)), sid="flows")
     + section(t("Ein System. Ein klarer Preis.", "One system. One clear price."), "",
               f"""      <div class="offer">
        <div>
          <p class="section-lead">{t("Voller Funktionsumfang für Ihr Studio, ohne Paket-Dschungel.", "The full feature set for your studio, without a jungle of packages.")}</p>
          <dl class="prices">
            <div><dt>{t("Laufender Betrieb", "Monthly price")}</dt><dd><b>{t("199 €", "€199")}</b> {t("pro Monat", "per month")}</dd><dd>{t("Alle vier Flüsse inklusive", "All four flows included")}</dd></div>
            <div><dt>{t("Einmaliges Onboarding", "One-off onboarding")}</dt><dd><b>{t("1.250 €", "€1,250")}</b></dd><dd>{t("Einrichtung, Grosshändler-Katalog und Team-Start", "Setup, wholesaler catalogue and team start")}</dd></div>
          </dl>
          <p class="fine">{t("Nettopreise für gewerbliche Kunden.", "Net prices for business customers.")}</p>
        </div>
        """ + ticks([
                   t("Gäste- &amp; Studio-App mit QR-Laufzettel für den Brennprozess", "Guest &amp; studio app with QR tags for the kiln process"),
                   t("Buchungssystem und Gutscheine zum Verschenken", "Booking system and vouchers to give away"),
                   t("Hinterlegter Grosshändler-Katalog mit 1-Klick-Nachbestellung", "Built-in wholesaler catalogue with one-click reordering"),
                   t("Kasse vor Ort und automatisierte Buchhaltung", "Till on site and automated accounting"),
                   t("Laufende Updates und persönlicher Support", "Regular updates and personal support")]) + "\n      </div>", "tint", "angebot")
     + SHOWROOM
     + contact(t("Sehen Sie Ihr Studio im System", "See your studio in the system"),
               t("In 20 Minuten zeigen wir Ihnen live, wie Buchung, Kasse, Brennofen und Abholung zusammenspielen. Unverbindlich und persönlich.",
                 "In 20 minutes we show you live how bookings, till, kiln and pickup work together. Personal and with no obligation."),
               DEMO, t("Persönliche Live-Demo vereinbaren", "Book a personal live demo")))

# ---------------------------------------------------------------- wholesalers
page("grosshaendler.html",
     "Für Grosshändler – Bisque &amp; Bytes", "For wholesalers – Bisque &amp; Bytes",
     "Das Partnerprogramm für Keramik- und Kreativ-Grosshändler: Ihr Katalog im System Ihrer Kunden-Studios, Nachbestellung mit einem Klick und Umsatzbeteiligung.",
     t("Bald verfügbar · Partnerprogramm", "Coming soon · Partner programme"),
     t("Machen Sie Ihren Katalog zum Betriebssystem Ihrer Kunden-Studios.", "Make your catalogue the operating system of your customers’ studios."),
     t("Wir hinterlegen Ihren kompletten Artikelstamm in Bisque &amp; Bytes. Braucht ein Studio Rohlinge oder Material, bestellt es mit einem Klick direkt bei Ihnen nach – und Sie verdienen an vermittelten Software-Lizenzen mit.",
       "We load your complete product range into Bisque &amp; Bytes. When a studio needs bisque or materials, it reorders from you with one click, and you earn a share of the software licences you refer."),
     mail(PARTNER, t("Partnergespräch vereinbaren", "Arrange a partner call")) + f'\n          <a class="more" href="#partner">{t("Partnermodell entdecken", "See the partner model")}</a>',
     ORDER,
     section(t("Stärkere Kundenbindung, grössere Warenkörbe, kein IT-Aufwand", "Closer customers, larger baskets, no IT work"),
             t("Mit Bisque &amp; Bytes wird Ihr Sortiment Teil des täglichen Studio-Ablaufs.", "With Bisque &amp; Bytes your range becomes part of the studio’s daily routine."),
             items([
                 ("box", t("Ihr Sortiment ist vorinstalliert", "Your range comes pre-installed"),
                  t("Artikelnummern, Produktbilder, Verpackungseinheiten und Einkaufspreise werden im System hinterlegt. Das Studio muss nichts abtippen.",
                    "Item numbers, product pictures, pack sizes and purchase prices are loaded into the system. The studio has nothing to type in.")),
                 ("cart", t("Nachbestellung mit einem Klick", "Reordering with one click"),
                  t("Wird Material über Kasse oder App verbraucht, erkennt das System den Bedarf und schlägt die Bestellung bei Ihnen vor.",
                    "When material is used through the till or the app, the system sees the need and suggests the order with you.")),
                 ("chat", t("Betreuung durch uns", "Support from us"),
                  t("Ihr Aussendienst muss keine technischen Fragen beantworten. Einrichtung, Katalog-Pflege und Studio-Support liegen bei Bisque &amp; Bytes.",
                    "Your sales team does not have to answer technical questions. Setup, catalogue maintenance and studio support stay with Bisque &amp; Bytes."))]), sid="vorteile")
     + section(t("So fliesst Ihr Katalog durch das Studio", "How your catalogue flows through the studio"),
               t("Vom Wareneingang über die Kunstwerk-Erfassung bis zur Übergabe bleibt Ihr Sortiment im System verknüpft.",
                 "From goods in to artwork check-in and handover, your range stays linked in the system."),
               steps([
                   (t("Katalog", "Catalogue"), t("Ihr Sortiment ist im System des Studios hinterlegt.", "Your range is stored in the studio’s system.")),
                   (t("Wareneingang", "Goods in"), t("Die Lieferung wird eingebucht, der Bestand stimmt in Echtzeit.", "The delivery is booked in and stock is right in real time.")),
                   (t("Verbrauch", "Use"), t("Jeder verkaufte Rohling wird vom Bestand abgezogen.", "Every piece sold is deducted from stock.")),
                   (t("Bedarf", "Need"), t("Beim Mindestbestand entsteht ein Bestellvorschlag.", "At minimum stock the system suggests an order.")),
                   (t("Nachbestellung", "Reorder"), t("Ein Klick, und die Bestellung geht an Sie.", "One click and the order goes to you."))]), "tint")
     + section(t("Zwei Wege zur Partnerschaft", "Two ways to become a partner"), "",
               f"""      <div class="two">
        <div>
          <h3>{t("Referral-Partner: empfehlen und mitverdienen", "Referral partner: recommend and earn")}</h3>
          <p>{t("Sie informieren Ihre Studio-Kunden über Beileger in Ihren Lieferungen, Ihren Newsletter oder Ihr B2B-Portal.", "You tell your studio customers through inserts in your deliveries, your newsletter or your B2B portal.")}</p>
          """ + ticks([t("Kein technischer Integrationsaufwand", "No technical integration"),
                       t("Laufende Umsatzbeteiligung auf vermittelte Studios", "Ongoing revenue share on referred studios"),
                       t("Fertige Info-Materialien von Bisque &amp; Bytes", "Ready-made information material from Bisque &amp; Bytes")]) + f"""
        </div>
        <div>
          <h3>{t("Integrations-Partner: Ihr Katalog fix im System", "Integration partner: your catalogue in the system")}</h3>
          <p>{t("Wir hinterlegen Ihren gesamten Produktkatalog als Standard-Sortiment, mit direkter Bestellanbindung.", "We load your whole product catalogue as the standard range, with direct ordering.")}</p>
          """ + ticks([t("Kundenbindung durch 1-Klick-Nachbestellung", "Customer loyalty through one-click reordering"),
                       t("Weniger Fehler bei der Bestellung", "Fewer ordering mistakes"),
                       t("Partnerkonditionen und Pilot-Programm", "Partner terms and pilot programme")]) + """
        </div>
      </div>""", sid="partner")
     + contact(t("Werden Sie Distributionspartner", "Become a distribution partner"),
               t("In 20 Minuten besprechen wir, wie wir Ihren Katalog integrieren und gemeinsam Ihre Kunden-Studios in Deutschland und der Schweiz digitalisieren.",
                 "In 20 minutes we discuss how to integrate your catalogue and digitise your customers’ studios in Germany and Switzerland together."),
               PARTNER, t("Partnergespräch vereinbaren", "Arrange a partner call")))

# ---------------------------------------------------------------- app
page("app.html",
     "Die Studio- &amp; Gäste-App – Bisque &amp; Bytes", "The studio &amp; guest app – Bisque &amp; Bytes",
     "Buchung, Gutscheine, QR-Laufzettel für den Brennofen, Status-Nachricht und Abholung per Scan: eine App für Gäste und Studio-Team.",
     SOON,
     t("Eine App für das gesamte Studio-Erlebnis.", "One app for the whole studio experience."),
     t("Von der Tischbuchung über verschenkte Gutscheine bis zum QR-Laufzettel im Brennofen: Unsere App verbindet Gäste und Studio-Team ohne Zettelwirtschaft.",
       "From table bookings and gifted vouchers to the QR tag in the kiln: our app connects guests and studio team without paper slips."),
     mail("Bisque%20%26%20Bytes%20-%20App-Demo", t("App-Demo anfordern", "Request an app demo")) + f'\n          <a class="more" href="#funktionen">{t("Alle Funktionen", "All features")}</a>',
     PHONE,
     section(t("Gebaut für den echten Alltag im Kreativstudio", "Built for real life in a creative studio"),
             t("Kein verlorenes Kunstwerk im Brennofen, keine abgetippten Telefonnummern und kein Suchen nach Papier-Gutscheinen.",
               "No artwork lost in the kiln, no phone numbers typed by hand and no searching for paper vouchers."),
             items([
                 ("cal", t("Tisch &amp; Workshop buchen", "Book tables &amp; workshops"),
                  t("Gäste buchen Malzeit, Gruppenplätze oder Workshops in der App und verwalten ihre Termine selbst.", "Guests book painting time, group seats or workshops in the app and manage their own appointments.")),
                 ("gift", t("Gutscheine verschenken", "Give vouchers"),
                  t("Gutscheine kaufen, speichern und mit einem Fingertipp an Freunde oder Familie weitergeben, samt Benachrichtigung.", "Buy and save vouchers and pass them on to friends or family with one tap, notification included.")),
                 ("photo", t("Kunstwerk erfassen", "Register artworks"),
                  t("Jedes Stück wird mit Foto, Gast und Artikel erfasst, damit nichts verwechselt wird.", "Every piece is registered with photo, guest and item, so nothing gets mixed up.")),
                 ("qr", t("QR-Laufzettel", "QR tag"),
                  t("Ein eigener QR-Code begleitet das Kunstwerk durch Glasur und Brand. Jeder Schritt ist sofort nachvollziehbar.", "Its own QR code follows the artwork through glazing and firing. Every step can be traced at once.")),
                 ("bell", t("„Glasiert &amp; Abholbereit“", "“Glazed &amp; ready for pickup”"),
                  t("Ist das Stück fertig gebrannt, genügt ein Scan: Der Gast erhält automatisch die Nachricht mit Foto.", "Once the piece is fired, one scan is enough: the guest automatically gets the message with a photo.")),
                 ("check", t("Übergabe per Scan", "Handover by scan"),
                  t("Bei der Abholung wird der digitale Abholschein gescannt und das Kunstwerk ausgebucht.", "At pickup the digital slip is scanned and the artwork is checked out."))]), sid="funktionen")
     + section(t("Der Weg eines Kunstwerks durch die App", "An artwork’s way through the app"), "",
               steps([
                   (t("Buchen &amp; Schenken", "Book &amp; give"), t("Platz reservieren oder Gutschein übertragen.", "Reserve a seat or pass on a voucher.")),
                   (t("Erfassen", "Register"), t("Kunstwerk fotografieren und QR-Laufzettel zuweisen.", "Photograph the artwork and assign a QR tag.")),
                   (t("Glasieren &amp; Brennen", "Glaze &amp; fire"), t("Status im Brennprozess per Scan aktualisieren.", "Update the kiln status by scan.")),
                   (t("Bescheid geben", "Notify"), t("Automatische Nachricht mit Foto an den Gast.", "Automatic message with photo to the guest.")),
                   (t("Abholen", "Pick up"), t("Übergabe per QR-Scan bestätigen und ausbuchen.", "Confirm the handover by QR scan and check out."))]), "tint")
     + contact(t("Erleben Sie den App-Ablauf live", "See the app live"),
               t("Vom QR-Laufzettel bis zur Nachricht „Glasiert &amp; Abholbereit“: Wir zeigen Ihnen den ganzen Weg in einer kurzen Demo.",
                 "From the QR tag to the “Glazed &amp; ready for pickup” message: we show you the whole journey in a short demo."),
               "Bisque%20%26%20Bytes%20-%20App-Demo", t("App-Demo anfordern", "Request an app demo")))
