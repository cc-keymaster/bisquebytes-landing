#!/usr/bin/env python3
"""Writes the four public pages from the texts below.
The German text is Urs's drafts of 16 Dec 2026 word for word.
Only the mail address differs: the domains in the drafts are not registered.
Run `python3 src/build.py` after a change and commit the generated HTML too."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = (ROOT / "src/mark.svg").read_text()
V = "5"  # raise when site.css or site.js changes, so browsers fetch the new file
MAIL = "hallo@bisquebytes.pro"


def t(de, en):
    return f'<span data-lang="de">{de}</span><span data-lang="en">{en}</span>'


def link(page, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{page}" data-page="{page}">{text}</a>'


def mail(subject, text, cls="btn btn-primary"):
    return f'<a class="{cls}" href="mailto:{MAIL}?subject={subject}">{text}</a>'


def jump(anchor, text, cls):
    return f'<a class="{cls}" href="#{anchor}">{text}</a>'


LOGO = '<svg aria-hidden="true"><use href="#bbMark"/></svg>'
ICON = {
    "card": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "box": '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "people": '<circle cx="9" cy="8" r="3"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.3"/><path d="M15.5 14.2c2.6-.3 4.5 1.3 5 4.3"/>',
}
NAV = [
    ("index.html", t("Übersicht", "Overview")),
    ("kreativstudios.html", t("Für Kreativstudios", "For studios")),
    ("grosshaendler.html", t("Für Grosshändler", "For wholesalers")),
    ("app.html", t("Die App", "The app")),
]
NAV_STUDIO = [
    ("index.html", t("Übersicht", "Overview")),
    ("kreativstudios.html", t("Kreativstudios", "Studios")),
    ("app.html", t("App", "App")),
    ("grosshaendler.html", t("Grosshändler", "Wholesalers")),
]

# The picture of the four flows: (icon, name, text, steps)
FLOWS = [
    ("card", ("Finanz-Fluss", "Finance Flow"),
     ("Jede Zahlung – von der App-Buchung bis in die Buchhaltung.", "Every payment, from the booking in the app to the books."),
     [("Buchung &amp; Gutscheinkauf in der App", "Booking &amp; voucher purchase in the app"),
      ("Gutschein- &amp; Geschenk-Übertrag per App", "Vouchers &amp; gifts passed on in the app"),
      ("Kasse vor Ort (Karte, Mobile &amp; Bar)", "Till on site (card, mobile &amp; cash)"),
      ("Rechtssicherer Tagesabschluss", "Legally compliant daily closing"),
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


def flowrow(i):
    """One line of the flow picture, drawn in HTML so it can be translated and read on phones."""
    ic, name, text, steps = FLOWS[i]
    li = "\n".join(f"            <li>{t(*s)}</li>" for s in steps)
    return f"""        <div class="flowrow">
          <div class="flow-head">
            <span class="flow-ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[ic]}</svg></span>
            <span class="flow-no">0{i + 1}</span>
            <b>{t(*name)}</b>
            <p>{t(*text)}</p>
          </div>
          <ol class="track">
{li}
          </ol>
        </div>"""


FLOW_PICTURE = '      <div class="flow-visual">\n' + "\n".join(flowrow(i) for i in range(4)) + "\n      </div>"


def flow_card(num, title, rows):
    li = "\n".join(f"            <li>{t(*r)}</li>" for r in rows)
    return f"""        <div class="flow-card">
          <span class="card-num">{num}</span>
          <h3>{title}</h3>
          <ul class="flow-steps">
{li}
          </ul>
        </div>"""


def card(num, title, text, extra="", cls=""):
    return f"""        <div class="card{cls}">
          <span class="card-num">{num}</span>
          <h3>{title}</h3>
          <p>{text}</p>{extra}
        </div>"""


def grid(n, cards):
    return f'      <div class="grid-{n}">\n' + "\n".join(cards) + "\n      </div>"


def section(eyebrow, title, lead, body, white=False, sid=""):
    a = (' class="bg-white"' if white else "") + (f' id="{sid}"' if sid else "")
    p = f"\n        <p>{lead}</p>" if lead else ""
    return f"""  <section{a}>
    <div class="container">
      <div class="section-header">
        <div class="section-eyebrow">{eyebrow}</div>
        <h2>{title}</h2>{p}
      </div>
{body}
    </div>
  </section>
"""


def cta_box(title, text, button, white=False):
    return f"""  <section{' class="bg-white"' if white else ""} id="kontakt">
    <div class="container">
      <div class="cta-box">
        <h2>{title}</h2>
        <p>{text}</p>
        {button}
      </div>
    </div>
  </section>
"""


def hero(badge, h1, lead, actions, center=False):
    return f"""  <div class="hero{' center' if center else ''}">
    <div class="container">
      <span class="badge">{badge}</span>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="hero-actions">
        {actions[0]}
        {actions[1]}
      </div>
    </div>
  </div>
"""


CLAIM = t("Die All-in-One Plattform für Kreativstudios und Grosshändler in Deutschland und der Schweiz.",
          "The all-in-one platform for creative studios and wholesalers in Germany and Switzerland.")


LEGAL = f'<a href="datenschutz.html">{t("Datenschutz", "Privacy")}</a> · <a href="impressum.html">{t("Impressum", "Legal notice")}</a>'


def page(fn, title, title_en, desc, main):
    studio = fn == "kreativstudios.html"
    button = jump("preis", "Live-Demo", "btn btn-primary") if studio else jump("kontakt", t("Demo anfragen", "Request a demo"), "btn btn-primary")
    nav = "\n".join(
        f'        <a href="{f}" data-page="{f}"{" aria-current=" + chr(34) + "page" + chr(34) if f == fn else ""}>{n}</a>' for f, n in (NAV_STUDIO if studio else NAV))
    foot = "\n".join(f"        {link(f, n)}" for f, n in NAV)
    if studio:
        footer = f"""    <p class="footer-line"><strong>Bisque &amp; Bytes</strong> · {t("Das Betriebssystem für Kreativstudios weltweit", "The operating system for creative studios worldwide")} · <a href="mailto:{MAIL}">{MAIL}</a></p>
    <p class="footer-line legal">{LEGAL}</p>"""
    else:
        footer = f"""    <div class="footer-inner">
      <div>
        <strong>Bisque &amp; Bytes</strong>
        <p>{CLAIM}</p>
      </div>
      <nav class="footer-links" aria-label="Footer">
{foot}
      </nav>
    </div>
    <div class="footer-base">
      <span>© 2026 Bisque &amp; Bytes – {t("Deutschland &amp; Schweiz", "Germany &amp; Switzerland")}</span>
      <span>{LEGAL} · {t("AGB", "Terms")}</span>
    </div>"""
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
  <div class="container nav-inner">
    <a class="brand" href="index.html" data-page="index.html" aria-label="Bisque &amp; Bytes">
      {LOGO}
      <span class="brand-text"><span class="brand-name">Bisque &amp; Bytes</span><span class="brand-claim">Powering creativity.</span></span>
    </a>
    <nav class="nav" id="nav" aria-label="Navigation">
{nav}
        {button}
    </nav>
    <div class="lang" role="group" aria-label="Sprache / Language">
      <button type="button" data-set-lang="de" aria-pressed="true">DE</button>
      <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
    </div>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav">{t("Menü", "Menu")}</button>
  </div>
</header>

<main>
{main}</main>

<footer>
  <div class="container">
{footer}
  </div>
</footer>
<script src="site.js?v={V}"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "7bf5cd47c0ba4b5bbfbaec0dc085c44b"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    (ROOT / fn).write_text(html)


DEMO = "Live-Demo%20Kreativstudio"
APPDEMO = "Bisque%20%26%20Bytes%20-%20App-Demo"
PARTNER = "Bisque%20%26%20Bytes%20-%20Partnerprogramm"

# ---------------------------------------------------------------- overview
page("index.html",
     "Bisque &amp; Bytes | Das Betriebssystem für Kreativstudios &amp; Grosshändler",
     "Bisque &amp; Bytes | The operating system for creative studios &amp; wholesalers",
     "Buchung, Gutscheine, Kasse, Lager, Buchhaltung und Gäste-App in einer Plattform für Kreativstudios in Deutschland und der Schweiz, verbunden mit dem Grosshändler.",
     hero(t("Für Deutschland &amp; die Schweiz", "For Germany &amp; Switzerland"),
          t("Das komplette Betriebssystem für Kreativstudios – direkt verbunden mit dem Grosshändler.",
            "The complete operating system for creative studios, connected directly to the wholesaler."),
          t("Buchungssystem, Gutscheine, Kasse, Echtzeit-Lager, Buchhaltung und unsere Gäste- &amp; Brennofen-App in einer nahtlosen Plattform. Inklusive vorinstalliertem Grosshändler-Katalog.",
            "Bookings, vouchers, till, real-time stock, accounting and our guest &amp; kiln app in one seamless platform. With the wholesaler’s catalogue pre-installed."),
          (link("kreativstudios.html", t("Lösung für Kreativstudios entdecken", "Discover the studio solution"), "btn btn-primary"),
           link("grosshaendler.html", t("Partnerprogramm für Grosshändler", "Partner programme for wholesalers"), "btn btn-ghost")))
     + section(t("Vier vernetzte Prozesse", "Four connected processes"),
               t("Ein System statt Zettelwirtschaft und Insellösungen", "One system instead of paper slips and separate tools"),
               t("Von der ersten Online-Reservierung über den QR-Laufzettel im Brennprozess bis zur 1-Klick-Nachbestellung beim Grosshändler greift jeder Schritt automatisch ineinander.",
                 "From the first online booking and the QR tag in the kiln to the one-click reorder at the wholesaler, every step connects automatically."),
               FLOW_PICTURE, white=True)
     + section(t("Zwei Zielgruppen, ein Ökosystem", "Two audiences, one ecosystem"),
               t("Massgeschneidert für Studios und Lieferanten", "Made to measure for studios and suppliers"), "",
               grid(2, [
                   card(t("FÜR KREATIVSTUDIOS", "FOR CREATIVE STUDIOS"),
                        t("Mehr Zeit für Gäste, null Zettelchaos", "More time for guests, zero paper chaos"),
                        t("Ob Keramikmalen, Tufting, Leinwand-Workshops oder Manufaktur-Events: Verwalten Sie Tischbuchungen, Gutscheine, Kasse, Brennprozess und Lagerbestand in einem einzigen System.",
                          "Pottery painting, tufting, canvas workshops or factory events: manage table bookings, vouchers, till, kiln process and stock in a single system."),
                        "\n          " + link("kreativstudios.html", t("Alle Studio-Module ansehen →", "See all studio modules →"), "btn btn-outline")),
                   card(t("FÜR GROSSHÄNDLER", "FOR WHOLESALERS"),
                        t("Ihr Katalog als Standard im Studio-Alltag", "Your catalogue as the standard in the studio"),
                        t("Ihr kompletter Artikelstamm ist im System vorinstalliert. Sinkt der Bestand im Studio, bestellt der Kunde mit einem Klick direkt bei Ihnen nach – ohne eigenen IT-Aufwand für Sie.",
                          "Your complete product range is pre-installed in the system. When stock runs low, the studio reorders from you with one click, with no IT work on your side."),
                        "\n          " + link("grosshaendler.html", t("Distributor werden →", "Become a distributor →"), "btn btn-outline"))]))
     + cta_box(t("Bereit für den digitalen Studio-Alltag?", "Ready for the digital studio?"),
               t("Vereinbaren Sie eine unverbindliche 20-minütige Live-Demo für Ihr Kreativstudio oder erfahren Sie, wie Sie als Grosshändler Vertriebspartner werden.",
                 "Book a free 20-minute live demo for your studio, or find out how to become a distribution partner as a wholesaler."),
               mail(DEMO, t("Live-Demo vereinbaren", "Book a live demo")), white=True))

# ---------------------------------------------------------------- studios
STRIP = [
    (("Global Ready", "Global ready"), ("Einsatzbereit in jedem Land &amp; jeder Zeitzone", "Ready for every country &amp; time zone")),
    (("Multi-Currency &amp; Tax", "Multi-currency &amp; tax"), ("Lokale Währungen, Steuersätze &amp; Zahlungsarten", "Local currencies, tax rates &amp; payment methods")),
    (("Mehrsprachig", "Multilingual"), ("Studio-Oberfläche &amp; Gäste-App international nutzbar", "Studio screens &amp; guest app for international use")),
    (("Grosshändler-Sync", "Wholesaler sync"), ("Kataloge direkt im System hinterlegt", "Catalogues stored right in the system")),
]
CARDS = [
    (("01 · FINANZ-FLUSS", "01 · FINANCE FLOW"), ("Zahlung &amp; Buchhaltung", "Payment &amp; accounting"), [
        ("Buchung &amp; Gutscheinkauf in der App", "Booking &amp; voucher purchase in the app"),
        ("Gutschein- &amp; Geschenk-Übertrag per App", "Vouchers &amp; gifts passed on in the app"),
        ("Kasse vor Ort (Karte, Mobile &amp; Bar)", "Till on site (card, mobile &amp; cash)"),
        ("Rechtssicherer Tagesabschluss", "Legally compliant daily closing"),
        ("Automatisierte Buchhaltung &amp; Export", "Automated accounting &amp; export")]),
    (("02 · WAREN- &amp; PROZESS-FLUSS", "02 · GOODS &amp; PROCESS FLOW"), ("Katalog bis Übergabe", "Catalogue to handover"), [
        ("Grosshändler-Katalog im System (1-Klick-Order)", "Wholesaler catalogue in the system (1-click order)"),
        ("Wareneingang &amp; Echtzeit-Lager", "Goods in &amp; real-time stock"),
        ("Kunstwerk-Erfassung &amp; QR-Laufzettel (App)", "Artwork check-in &amp; QR tag (app)"),
        ("Brennprozess-Tracking (Glasiert &amp; Gebrannt)", "Kiln tracking (glazed &amp; fired)"),
        ("Abholregal &amp; Scan-Ausbuchung (App)", "Pickup shelf &amp; scan-out (app)")]),
    (("03 · KOMMUNIKATIONS-FLUSS", "03 · COMMUNICATION FLOW"), ("Automatisierte Impulse", "Automated messages"), [
        ("Buchungs- &amp; Gutscheinbestätigung", "Booking &amp; voucher confirmation"),
        ("Termin-Erinnerung &amp; Geschenk-Info", "Appointment reminder &amp; gift notice"),
        ("Status: „Glasiert &amp; Abholbereit“ (mit Foto)", "Status: “Glazed &amp; ready for pickup” (with photo)"),
        ("Abhol-Erinnerung &amp; Studio-Feedback", "Pickup reminder &amp; studio feedback"),
        ("Wiederbesuchs-Impuls in der App", "Invitation to return in the app")]),
    (("04 · GÄSTE- &amp; APP-FLUSS", "04 · GUEST &amp; APP FLOW"), ("Erlebnis in einer App", "The experience in one app"), [
        ("Platz oder Workshop buchen (App &amp; Web)", "Book a seat or workshop (app &amp; web)"),
        ("Gutscheine verwalten &amp; verschenken (App)", "Manage &amp; give vouchers (app)"),
        ("Check-in &amp; Kunstwerk-Erfassung vor Ort", "Check-in &amp; artwork registration on site"),
        ("Brennstatus verfolgen &amp; Abholschein erhalten", "Follow the kiln status &amp; get the pickup slip"),
        ("Kunstwerk abholen (QR-Scan) &amp; neu buchen", "Collect the artwork (QR scan) &amp; book again")]),
]
INCLUDED = [
    ("Weltweit einsatzbereit (Multi-Currency &amp; Tax)", "Ready worldwide (multi-currency &amp; tax)"),
    ("Gäste- &amp; Studio-App inkl. QR-Brennprozess", "Guest &amp; studio app incl. QR kiln process"),
    ("Buchungssystem &amp; Geschenk-Gutschein-Übertrag", "Booking system &amp; gift voucher transfer"),
    ("Vorinstallierter Grosshändler-Katalog (1-Klick-Order)", "Pre-installed wholesaler catalogue (1-click order)"),
    ("Kasse vor Ort &amp; automatisierte Buchhaltung", "Till on site &amp; automated accounting"),
    ("Laufende Updates &amp; persönlicher Support", "Regular updates &amp; personal support"),
]
strip = "\n".join(f"      <div><strong>{t(*a)}</strong><span>{t(*b)}</span></div>" for a, b in STRIP)
included = "\n".join(f"          <li>{t(*r)}</li>" for r in INCLUDED)
page("kreativstudios.html",
     "Bisque &amp; Bytes – Das Betriebssystem für Kreativstudios weltweit", "Bisque &amp; Bytes – The operating system for creative studios worldwide",
     "Buchung, App, Kasse, Brennprozess, Buchhaltung und der komplette Grosshändler-Katalog in einem nahtlosen System für Kreativstudios.",
     hero(t("Weltweit einsatzbereit · Cloud &amp; App", "Ready worldwide · Cloud &amp; app"),
          t("Das Betriebssystem für moderne Kreativstudios.", "The operating system for modern creative studios."),
          t("Buchung, App, Kasse, Brennprozess, Buchhaltung und der komplette Grosshändler-Katalog in einem nahtlosen System – bereit für jeden Standort weltweit.",
            "Bookings, app, till, kiln process, accounting and the complete wholesaler catalogue in one seamless system, ready for any location worldwide."),
          (jump("preis", t("Studio starten", "Start your studio"), "btn btn-primary"),
           jump("flows", t("Die 4 Flows entdecken", "Discover the 4 flows"), "btn btn-ghost")), center=True)
     + f"""  <div class="global-strip">
    <div class="container">
{strip}
    </div>
  </div>
  <section id="flows">
    <div class="container">
      <div class="section-header center">
        <h2>{t("Vier Flows. Ein durchgängiger Takt.", "Four flows. One steady rhythm.")}</h2>
        <p>{t("Vom ersten Klick deines Gastes bis zur automatischen Nachbestellung beim Grosshändler greift alles ineinander.",
              "From your guest’s first click to the automatic reorder at the wholesaler, everything works together.")}</p>
      </div>
""" + FLOW_PICTURE + "\n" + grid(4, [flow_card(t(*n), t(*h), r) for n, h, r in CARDS]) + f"""
    </div>
  </section>
  <section class="pricing" id="preis">
    <div class="pricing-inner">
      <h2>{t("Ein System. Ein klarer Preis.", "One system. One clear price.")}</h2>
      <p>{t("Voller Funktionsumfang für dein Studio – weltweit skalierbar, ohne Paket-Dschungel.", "The full feature set for your studio, scalable worldwide, without a jungle of packages.")}</p>
      <div class="price-card">
        <div class="price-split">
          <div class="price-box">
            <span class="price-label">{t("Einmaliges Onboarding", "One-off onboarding")}</span>
            <div class="price-value">{t("1.250", "1,250")}</div>
            <span class="price-sub">{t("Komplett-Setup, Grosshändler-Katalog &amp; Team-Start", "Complete setup, wholesaler catalogue &amp; team start")}</span>
          </div>
          <div class="price-box">
            <span class="price-label">{t("Laufender Betrieb", "Monthly price")}</span>
            <div class="price-value">199 <small>{t("/ Monat", "/ month")}</small></div>
            <span class="price-sub">{t("All-Inclusive Flatrate für alle 4 Flows", "All-inclusive flat rate for all 4 flows")}</span>
          </div>
        </div>
        <ul class="included-list">
{included}
        </ul>
        {mail(DEMO, t("Persönliche Live-Demo vereinbaren", "Book a personal live demo"))}
      </div>
    </div>
  </section>
""")

# ---------------------------------------------------------------- app
APP = [
    (("01 · BUCHUNGSSYSTEM", "01 · BOOKINGS"), ("Tisch &amp; Workshop direkt in der App", "Tables &amp; workshops right in the app"),
     ("Gäste buchen ihre Malzeit, Gruppenplätze oder Workshops direkt über die App und verwalten ihre Termine selbstständig.",
      "Guests book painting time, group seats or workshops in the app and manage their own appointments.")),
    (("02 · GUTSCHEINE &amp; GESCHENKE", "02 · VOUCHERS &amp; GIFTS"), ("Gutschein- &amp; Geschenk-Übertrag", "Passing on vouchers &amp; gifts"),
     ("Gutscheine kaufen, speichern und mit einem Fingertipp direkt in der App an Freunde oder Familie verschenken – inklusive digitaler Benachrichtigung.",
      "Buy and save vouchers and give them to friends or family with one tap in the app, digital notification included.")),
    (("03 · KUNSTWERK-ERFASSUNG", "03 · ARTWORK CHECK-IN"), ("Foto &amp; Material beim Check-in", "Photo &amp; material at check-in"),
     ("Jedes gestaltete Stück wird mit Foto, Gastdaten und Artikel aus dem Grosshändler-Katalog erfasst – für 100 % Verwechslungsschutz.",
      "Every piece is registered with photo, guest details and item from the wholesaler’s catalogue, for 100% protection against mix-ups.")),
    (("04 · BRENNPROZESS", "04 · KILN PROCESS"), ("QR-Code Laufzettel", "QR code tag"),
     ("Ein individueller QR-Laufzettel begleitet das Kunstwerk durch Schrühbrand, Glasur und Glasurbrand – jeder Schritt ist sofort nachvollziehbar.",
      "An individual QR tag follows the artwork through bisque firing, glazing and glaze firing. Every step can be traced at once.")),
    (("05 · STATUS-UPDATE", "05 · STATUS UPDATE"), ("„Glasiert &amp; Abholbereit“", "“Glazed &amp; ready for pickup”"),
     ("Sobald das Kunstwerk fertig gebrannt ist, genügt ein Scan: Der Gast erhält automatisch die Nachricht „Glasiert &amp; Abholbereit“ samt Foto.",
      "Once the artwork is fired, one scan is enough: the guest automatically gets the message “Glazed &amp; ready for pickup” with a photo.")),
    (("06 · ÜBERGABE", "06 · HANDOVER"), ("Scan-Ausbuchung bei Abholung", "Scan-out at pickup"),
     ("Bei der Abholung im Studio wird der digitale Abholschein gescannt und das Kunstwerk sauber als abgeholt aus dem System ausgebucht.",
      "At pickup the digital slip is scanned and the artwork is checked out of the system as collected.")),
]
STEPS = [
    (("Buchen &amp; Schenken", "Book &amp; give"), ("Platz reservieren oder Gutschein in der App übertragen.", "Reserve a seat or pass on a voucher in the app.")),
    (("Erfassen &amp; QR-Code", "Register &amp; QR code"), ("Kunstwerk fotografieren und QR-Laufzettel zuweisen.", "Photograph the artwork and assign a QR tag.")),
    (("Brennen &amp; Glasieren", "Fire &amp; glaze"), ("Status im Brennprozess per Scan aktualisieren.", "Update the kiln status by scan.")),
    (("Abholbereit-Info", "Ready message"), ("Automatische Nachricht mit Foto an den Gast.", "Automatic message with photo to the guest.")),
    (("Scan &amp; Ausbuchen", "Scan &amp; check out"), ("Übergabe per QR-Scan bestätigen und ausbuchen.", "Confirm the handover by QR scan and check out.")),
]
step_list = '      <div class="step-list">\n' + "\n".join(
    f'        <div class="step-item"><span class="step-no">{t("Schritt", "Step")} {i}</span><h3>{t(*h)}</h3><p>{t(*p)}</p></div>' for i, (h, p) in enumerate(STEPS, 1)) + "\n      </div>"
page("app.html",
     "Die Studio- &amp; Gäste-App | Bisque &amp; Bytes", "The studio &amp; guest app | Bisque &amp; Bytes",
     "Buchung, Gutscheine, QR-Laufzettel für den Brennofen, Status-Nachricht und Abholung per Scan: eine App für Gäste und Studio-Team.",
     hero(t("Buchung · Gutscheine · Brennprozess · Abholung", "Bookings · Vouchers · Kiln process · Pickup"),
          t("Eine App für das gesamte Studio-Erlebnis.", "One app for the whole studio experience."),
          t("Vom Tisch-Buchungssystem über den Gutschein- und Geschenk-Übertrag bis zum QR-Laufzettel im Brennofen: Unsere App verbindet Gäste und Studio-Team ohne Zettelwirtschaft.",
            "From table bookings and gifted vouchers to the QR tag in the kiln: our app connects guests and studio team without paper slips."),
          (jump("funktionen", t("Alle App-Funktionen entdecken", "Discover all app features"), "btn btn-primary"),
           link("kreativstudios.html", t("Zur Komplettlösung", "See the complete solution"), "btn btn-ghost")))
     + section(t("Sechs Kernfunktionen in einer App", "Six core features in one app"),
               t("Gebaut für den echten Alltag im Kreativstudio", "Built for real life in a creative studio"),
               t("Kein verlorenes Kunstwerk mehr im Brennofen, keine abgetippten Telefonnummern und kein Suchen nach Papier-Gutscheinen.",
                 "No more artwork lost in the kiln, no phone numbers typed by hand and no searching for paper vouchers."),
               grid(3, [card(t(*a), t(*b), t(*c)) for a, b, c in APP]), white=True, sid="funktionen")
     + section(t("Schritt für Schritt", "Step by step"), t("Der Weg eines Kunstwerks durch die App", "An artwork’s way through the app"), "", step_list)
     + cta_box(t("Testen Sie den App-Ablauf live", "Try the app live"),
               t("Erleben Sie vom QR-Laufzettel bis zur Statusmeldung „Glasiert &amp; Abholbereit“, wie viel Zeit Ihr Team jeden Tag spart.",
                 "From the QR tag to the “Glazed &amp; ready for pickup” message: see how much time your team saves every day."),
               mail(APPDEMO, t("App-Demo anfordern", "Request an app demo")), white=True))

# ---------------------------------------------------------------- wholesalers
def checks(rows):
    return '\n          <ul class="feature-list">' + "".join(f"<li>{t(*r)}</li>" for r in rows) + "</ul>"


page("grosshaendler.html",
     "Für Grosshändler &amp; Distributoren | Bisque &amp; Bytes", "For wholesalers &amp; distributors | Bisque &amp; Bytes",
     "Das Partnerprogramm für Grosshändler: Ihr Katalog im System Ihrer Kunden-Studios, Nachbestellung mit einem Klick und Betreuung durch uns.",
     hero(t("Partnerprogramm für Grosshändler", "Partner programme for wholesalers"),
          t("Machen Sie Ihren Katalog zum Betriebssystem Ihrer Kunden-Studios.", "Make your catalogue the operating system of your customers’ studios."),
          t("Ihr kompletter Artikelstamm ist in Bisque &amp; Bytes fixfertig erfasst. Wenn ein Studio Rohlinge oder Material verbraucht, bestellt es mit einem Klick direkt bei Ihnen nach – und Sie verdienen zusätzlich an jeder Software-Lizenz mit.",
            "Your complete product range is ready to use in Bisque &amp; Bytes. When a studio uses up bisque or materials, it reorders from you with one click, and you also earn on every software licence."),
          (jump("vorteile", t("Partnermodell entdecken", "Discover the partner model"), "btn btn-primary"),
           jump("kontakt", t("Gespräch mit der Geschäftsführung", "Talk to the management"), "btn btn-ghost")))
     + section(t("Warum Grosshändler auf Bisque &amp; Bytes setzen", "Why wholesalers choose Bisque &amp; Bytes"),
               t("Stärkere Kundenbindung, grössere Warenkörbe, null IT-Aufwand", "Closer customers, larger baskets, zero IT work"),
               t("Kreativstudios wechseln Lieferanten oft nur, weil Bestellprozesse umständlich sind. Mit Bisque &amp; Bytes verankern Sie Ihr Sortiment tief im täglichen Studio-Ablauf.",
                 "Studios often change supplier only because ordering is awkward. With Bisque &amp; Bytes your range becomes a firm part of the studio’s daily routine."),
               grid(3, [
                   card(t("01 · KATALOG-INTEGRATION", "01 · CATALOGUE INTEGRATION"), t("Ihr Sortiment ist vorinstalliert", "Your range comes pre-installed"),
                        t("Artikelnummern, Produktbilder, Verpackungseinheiten und Einkaufspreise Ihres Sortiments sind bereits im System hinterlegt. Das Studio muss nichts abtippen.",
                          "Item numbers, product pictures, pack sizes and purchase prices of your range are already in the system. The studio has nothing to type in.")),
                   card(t("02 · 1-KLICK-NACHBESTELLUNG", "02 · ONE-CLICK REORDERING"), t("Automatisierte Bestellvorschläge", "Automated order suggestions"),
                        t("Sobald im Studio Material über Kasse oder App verbraucht wird, erkennt das System den Bedarf und übermittelt die Nachbestellung direkt an Sie.",
                          "As soon as material is used through the till or the app, the system sees the need and sends the reorder straight to you.")),
                   card(t("03 · KEIN SUPPORT-AUFWAND", "03 · NO SUPPORT WORK"), t("100 % Betreuung durch uns", "100% support from us"),
                        t("Ihr Aussendienst muss keine technischen Fragen beantworten. Einrichtung, Katalog-Pflege und laufender Studio-Support liegen komplett bei Bisque &amp; Bytes.",
                          "Your sales team does not have to answer technical questions. Setup, catalogue maintenance and ongoing studio support are handled entirely by Bisque &amp; Bytes."))]),
               white=True, sid="vorteile")
     + section(t("Der Waren- &amp; Prozess-Fluss", "The goods &amp; process flow"),
               t("So fliesst Ihr Katalog durch das gesamte Studio", "How your catalogue flows through the whole studio"),
               t("Vom Wareneingang über die Kunstwerk-Erfassung bis zur Nachbestellung bleibt Ihr Sortiment durchgehend im System verknüpft.",
                 "From goods in to artwork check-in and reordering, your range stays linked in the system throughout."),
               FLOW_PICTURE)
     + section(t("Zwei Wege zur Partnerschaft", "Two ways to a partnership"),
               t("Einfacher Start als Distributor in DE &amp; CH", "An easy start as a distributor in Germany &amp; Switzerland"), "",
               grid(2, [
                   card(t("STUFE 1 · REFERRAL-PARTNER", "LEVEL 1 · REFERRAL PARTNER"), t("Empfehlen &amp; mitverdienen", "Recommend &amp; earn"),
                        t("Sie informieren Ihre Studio-Kunden über Beileger in Ihren Lieferungen, Ihren Newsletter oder Ihr B2B-Portal.",
                          "You inform your studio customers through inserts in your deliveries, your newsletter or your B2B portal."),
                        checks([("Null technischer Integrationsaufwand", "Zero technical integration work"),
                                ("Laufende Umsatzbeteiligung auf vermittelte Studios", "Ongoing revenue share on the studios you refer"),
                                ("Fertige Info-Materialien von Bisque &amp; Bytes", "Ready-made information material from Bisque &amp; Bytes")])),
                   card(t("STUFE 2 · INTEGRATIONS-PARTNER", "LEVEL 2 · INTEGRATION PARTNER"), t("Ihr Katalog fix im System", "Your catalogue built into the system"),
                    t("Wir hinterlegen Ihren gesamten Produktkatalog als Standard-Sortiment inklusive direkter Bestellanbindung.",
                      "We load your whole product catalogue as the standard range, including direct ordering."),
                    checks([("Maximale Kundenbindung durch 1-Klick-Nachbestellung", "Maximum customer loyalty through one-click reordering"),
                            ("Höhere Bestellfrequenz &amp; weniger Bestellfehler", "More frequent orders &amp; fewer ordering mistakes"),
                            ("Attraktive Partnerkonditionen &amp; Pilot-Programm", "Attractive partner terms &amp; pilot programme")]), " featured")]), white=True)
     + cta_box(t("Werden Sie offizieller Distributionspartner", "Become an official distribution partner"),
               t("Lassen Sie uns in 20 Minuten besprechen, wie wir Ihren Katalog integrieren und gemeinsam Ihre Kunden-Studios in Deutschland und der Schweiz digitalisieren.",
                 "Let’s discuss in 20 minutes how we integrate your catalogue and digitise your customers’ studios in Germany and Switzerland together."),
               mail(PARTNER, t("Partnergespräch vereinbaren", "Arrange a partner call"))))
