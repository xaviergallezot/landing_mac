# -*- coding: utf-8 -*-
"""Construit la landing /stages/ à partir de tools/landing_template.html
(copie figée de l'ancienne landing /jpo/ : /jpo/ peut évoluer sans casser /stages/)."""
import re, base64, json, datetime
TODAY = datetime.date.today().isoformat()

import os as _os
HERE = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
SRC = _os.path.join(HERE, "tools", "landing_template.html")
DST = _os.path.join(HERE, "dist", "stages", "index.html")
IMG = _os.path.join(HERE, "assets", "img") + "/"
SITE = "https://www.methodacting.fr/"

s = open(SRC, encoding="utf-8").read()

def cut(s, start, end):
    a = s.index(start); b = s.index(end, a)
    return s[:a] + s[b:], s[a:b]

def sub1(s, old, new, label=""):
    assert s.count(old) == 1, (label or old[:60], s.count(old))
    return s.replace(old, new)

# ---------- 1. HEAD : SEO ----------
s = sub1(s, "<title>Method Acting Center — Devenez acteur · Journées Portes Ouvertes à Paris</title>",
         "<title>Stages d'acting à Paris — Week-end &amp; intensifs · Method Acting Center</title>")
s = re.sub(r'<meta name="description" content="[^"]*">',
           '<meta name="description" content="Vous voulez devenir acteur ? Découvrez la Méthode (Stanislavski / Actors Studio) lors d\'un stage week-end ou intensif au Method Acting Center, Paris 13ᵉ. Prochain stage d\'acting : 14 &amp; 15 novembre 2026.">\n'
           '  <link rel="canonical" href="https://www.methodacting.fr/stages/">\n'
           '  <meta name="robots" content="index, follow">\n'
           '  <meta property="og:type" content="website">\n'
           '  <meta property="og:url" content="https://www.methodacting.fr/stages/">\n'
           '  <meta property="og:title" content="Stages d\'acting à Paris — Method Acting Center">\n'
           '  <meta property="og:description" content="Un week-end pour vivre la Méthode. Prochain stage d\'acting : 14 &amp; 15 novembre 2026, Paris 13ᵉ.">\n'
           '  <!-- Google Ads / Tag Manager : collez ici votre balise globale (gtag.js ou GTM). Les envois de formulaire réussis déclenchent dataLayer.push({event:"stage_form_success"}) et gtag("event","generate_lead") si gtag est présent. -->',
           s, count=1)

# Balises héritées de /jpo/ retirées (une seule canonical / un seul jeu Open Graph, ceux de /stages/)
s, n = re.subn(r'  <link rel="canonical" href="https://www.methodacting.fr/jpo/">\n  <meta name="robots"[^>]*>\n(  <meta property="og:(type|site_name|locale)"[^>]*>\n)*  <meta property="og:url"[^>]*>\n  <meta property="og:title"[^>]*>\n  <meta property="og:description"[^>]*>\n', "", s, count=1)
assert n == 1, "head jpo"
s = s.replace('content="https://www.methodacting.fr/uploads/actrice-emotion-stage-initiation-method-acting-center.jpg"', 'content="https://www.methodacting.fr/uploads/tournage-equipe-terrasse-acteurs-method-acting-center.jpg"', 1)
assert s.count('rel="canonical"') == 1 and s.count('property="og:url"') == 1

# ---------- 2. Bandeau cours d'essai retiré, header conservé (sticky) ----------
s = re.sub(r'  <div class="topbar">\n  <div class="annce">.*?</div>\n', '  <div class="topbar">\n', s, count=1, flags=re.S)
assert 'class="annce"' not in s

# ---------- 3. Navigation ----------
nav_old = re.search(r'      <nav style="display: flex; align-items: center; gap: 26px">.*?</nav>', s, re.S).group(0)
link = lambda href, txt: f'        <a href="{href}" class="nav-link" style="font-family: \'Oswald\', sans-serif; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #6B655C; text-decoration: none" style-hover="color: #14120F">{txt}</a>'
nav_new = ('      <nav style="display: flex; align-items: center; gap: 26px">\n'
           + link("#methode", "La Méthode") + "\n" + link("#stages", "Stages week-end") + "\n" + link("#intensifs", "Intensifs") + "\n" + link("#avis", "Avis") + "\n"
           + '        <a href="#reservation" class="nav-cta">Réserver un stage</a>\n      </nav>')
s = s.replace(nav_old, nav_new)

# ---------- 4. Hero : CTA + encart « stage à la une » ----------
# Encart du hero : à actualiser ici pour le prochain événement (masqué automatiquement après `end`).
HERO_EVENT = dict(
    end="2027-01-10",
    tag="Stage à la une &middot; 9 &amp; 10 janvier 2027",
    title="Stage intensif d'hiver",
    lines=["16 h pour poser les bases de la Méthode.", "Ouvert à tous &middot; Sans engagement."],
    cta="Découvrir ce stage", href="#stage-une",
)
# Précédent encart (stage d'écriture des 7 & 8 novembre 2026), à réutiliser pour une prochaine session :
# tag="Stage à la une &middot; 7 &amp; 8 novembre 2026", title="Scénario, réalisation &amp; direction d'acteurs",
# lines=["À Paris ou en ligne, où que vous soyez.", "Deux jours pour apprendre à donner vie à vos histoires."]
m = re.search(r'(<div class="hero-actions"[^>]*>).*?\n          </div>\n        </div>', s, re.S)
assert m
btn = "font-family: 'Oswald', sans-serif; font-size: 16px; letter-spacing: 2px; text-transform: uppercase; font-weight: 600; text-decoration: none; padding: 19px 36px; border-radius: 999px; text-align: center; transition: transform .15s ease, background .15s ease, border-color .15s ease"
he = HERO_EVENT
hero_actions = (m.group(1) + "\n"
    f'          <a href="#stages" style="{btn}; background: #E0261F; color: #FFFFFF" style-hover="background: #14120F; color: #FFFFFF; transform: translateY(-2px)">Découvrir nos stages</a>\n'
    f'          <a href="#methode" style="{btn}; background: transparent; color: #14120F; padding: 18px 36px; border: 1px solid rgba(20,18,15,0.3)" style-hover="border-color: #14120F; color: #14120F; transform: translateY(-2px)">Comprendre la Méthode</a>\n'
    f'          <!-- encart événement : modifiez HERO_EVENT dans tools/build_landing_stages.py ; masqué automatiquement après le {he["end"]} -->\n'
    f'          <aside class="hero-event" data-end="{he["end"]}">\n'
    f'            <span class="hero-event-tag">{he["tag"]}</span>\n'
    f'            <strong class="hero-event-title">{he["title"]}</strong>\n'
    + "".join(f'            <p>{t}</p>\n' for t in he["lines"]) +
    f'            <a class="hero-event-cta" href="{he["href"]}">{he["cta"]} &rarr;</a>\n'
    '          </aside>\n'
    '        </div>')
s = s[:m.start()] + hero_actions + s[m.end():]

# ---------- 5. Sections à retirer / déplacer ----------
s, marquee_old = cut(s, "  <!-- ============ MARQUEE ============ -->", "  <!-- ============ PAR OU COMMENCER ============ -->")
s, _ = cut(s, "  <!-- ============ PAR OU COMMENCER ============ -->", "  <!-- ============ TALENT / METHODE ============ -->")
s, _ = cut(s, "  <!-- ============ JOURNEES PORTES OUVERTES (refonte) ============ -->", "  <!-- ============ NOS ACTEURS TOURNENT (carrousel continu) ============ -->")
s, films = cut(s, "  <!-- ============ NOS ACTEURS TOURNENT (carrousel continu) ============ -->", "  <!-- ============ AVIS (carrousel) ============ -->")
s, avis = cut(s, "  <!-- ============ AVIS (carrousel) ============ -->", "  <!-- ============ FAQ ============ -->")
s, _ = cut(s, "  <!-- ============ FAQ ============ -->", "  <!-- ============ FOOTER (identique au site) ============ -->")

# Avis : titre (apostrophe typographique)
avis = re.sub(r'<h2 style="([^"]*)">Ils sont venus d&eacute;couvrir la M&eacute;thode\.<br><span style="color: #E0261F">Voici ce qu&rsquo;ils en disent\.</span></h2>',
              lambda mm: f'<h2 style="{mm.group(1)}">Ils ont tenté <span style="color: #E0261F">l’expérience.</span></h2>', avis, count=1)
assert "Ils ont tenté" in avis and "l\\'exp" not in avis
avis = avis.replace('padding: 100px 24px 40px;', 'padding: 56px 24px 40px;', 1)
# Films : phrase ajoutée
FILMS_LINE = '<p data-reveal style="font-size: 18px; line-height: 1.7; color: #14120F; margin: 0; max-width: 74ch; font-weight: 500">Retrouvez nos élèves et anciens élèves à l\'affiche de productions cinématographiques et audiovisuelles.</p>'
films = re.sub(r'(<p data-reveal style="font-size: 18px; line-height: 1.7; color: #6B655C; margin: 0; max-width: 74ch">.*?</p>)',
               lambda mm: mm.group(1) + "\n      " + FILMS_LINE, films, count=1, flags=re.S)
assert "à l'affiche" in films and "l\\'affiche" not in films
assert "Retrouvez nos élèves" in films
films = films.replace('padding: 100px 24px 40px;', 'padding: 40px 24px 40px;', 1)

# ---------- 6. Données des sessions (à mettre à jour ici) ----------
# end : date ISO après laquelle la session est masquée automatiquement (carte, case du formulaire).
# level : n'afficher qu'un niveau confirmé par l'école (laisser vide sinon).
SESSIONS = {
 "sc": dict(name="Scénario, réalisation & direction d'acteurs", date="7 & 8 novembre 2026", end="2026-11-08",
            duration="2 jours", place="Paris 13ᵉ ou à distance", price="dès 160 €", level="", kind="Stage week-end",
            hook="De l'idée à l'écran, apprenez à donner vie à vos histoires.",
            desc="Pendant deux jours, découvrez des techniques concrètes pour développer votre inspiration, construire des personnages captivants et transformer vos idées en récits. Explorez également les fondamentaux de la réalisation et de la direction d'acteurs pour donner vie à votre vision.",
            benefits_label="Ce que vous allez apprendre",
            benefits=["Développer votre créativité et trouver l'inspiration grâce à des outils d'écriture concrets.",
                      "Construire des histoires et des personnages qui suscitent l'intérêt et l'émotion.",
                      "Donner vie à votre vision en découvrant les bases de la mise en scène et de la direction d'acteurs."],
            online=("Vous n'habitez pas en région parisienne&nbsp;?",
                    "Bonne nouvelle : vous pouvez aussi participer à ce stage à distance ! Grâce à des outils et supports dédiés, découvrez et expérimentez les techniques d'écriture et de création du Method Acting Center depuis chez vous.",
                    "Présentiel à Paris ou participation en ligne, au choix."),
            feat_photo="tournage-equipe-terrasse-acteurs-method-acting-center.jpg", feat_pos="80% 50%",
            feat_alt="Tournage en extérieur : équipe et acteurs d'un projet du Method Acting Center"),
 "b":  dict(name="Actors Studio B — Approche d'une scène", date="14 & 15 novembre 2026", end="2026-11-15",
            duration="2 jours", place="Paris 13ᵉ", price="dès 160 €", level="Tous niveaux · Sans prérequis", kind="Stage week-end",
            feat_photo="scene-theatre-tension-acteurs-method-acting-center.jpg", feat_pos="50% 45%",
            feat_alt="Scène de tension jouée par deux élèves acteurs du Method Acting Center",
            hook="Donnez vie à un personnage. Faites exister une scène.",
            desc="Passez de la technique à l'interprétation. Pendant deux jours, apprenez à utiliser les outils de la Méthode pour construire une scène, développer votre relation au partenaire et donner davantage de justesse à votre jeu.",
            benefits_label="Ce que vous allez apprendre",
            benefits=["Construire une scène en comprenant ses enjeux et les intentions de votre personnage.",
                      "Développer votre écoute et votre réactivité pour créer une véritable connexion avec votre partenaire.",
                      "Donner de la justesse à votre interprétation en mettant vos émotions au service de la scène."],
            reassure=("Accessible à tous les niveaux, sans prérequis.",
                      "Que vous découvriez la Méthode ou souhaitiez approfondir votre pratique, nos coaches adaptent leur accompagnement à votre expérience et à votre progression.")),
 "cam":dict(name="Acting Caméra", date="20 & 21 février 2027", end="2027-02-21",
            duration="2 jours", place="Paris 13ᵉ", price="Tarif sur demande", level="", kind="Stage week-end",
            hook="Apprenez à jouer juste, même quand la caméra capte tout.",
            desc="Face à la caméra, chaque détail compte. Pendant deux jours, découvrez les spécificités du jeu à l'image, apprenez à adapter votre interprétation au cadrage et explorez comment transmettre des émotions authentiques avec naturel et précision.",
            benefits_label="Ce que vous allez apprendre",
            benefits=["Adapter votre jeu à la caméra en comprenant les exigences du cadrage et les nuances de l'interprétation à l'écran.",
                      "Gagner en naturel et en justesse pour transmettre des émotions authentiques, même dans les plans les plus rapprochés.",
                      "Développer votre aisance face à l'objectif et apprendre à mobiliser vos outils d'acteur dans les conditions du tournage."]),
 "hiv":dict(name="Stage intensif d'hiver", date="9 & 10 janvier 2027", end="2027-01-10",
            duration="2 jours · 16 h", place="Paris 13ᵉ", price="230 €", level="Ouvert à tous · Sans engagement", kind="Stage intensif",
            feat_photo="tournage-exterieur-foret-acteurs-method-acting-center.jpg", feat_pos="50% 40%",
            feat_alt="Deux acteurs en tournage en extérieur, en forêt, pendant un stage du Method Acting Center",
            hook="Deux jours pour poser les bases de la Méthode.",
            desc="Pendant deux jours (16 h, 2 × 8 h), découvrez les bases de la Méthode et le travail de scène. Ce stage rattrape aussi la semaine intensive de début d'année pour celles et ceux qui rejoignent la formation Acting en janvier.",
            benefits_label="Ce que vous allez expérimenter",
            benefits=["Explorer vos émotions pour nourrir votre interprétation et gagner en authenticité.",
                      "Construire une scène avec votre partenaire, du travail préparatoire jusqu'à l'interprétation.",
                      "Comprendre le sous-texte et découvrir comment donner plusieurs sens à une même réplique."],
            reassure=("Ouvert à tous, sans engagement.",
                      "Vous pouvez suivre ce stage seul, sans vous inscrire à la formation sur l'année.")),
 "hiv2":dict(name="Stage intensif de rattrapage", date="16 & 17 janvier 2027", end="2027-01-17",
            duration="2 jours · 16 h", place="Paris 13ᵉ", price="230 €", level="Ouvert à tous · Sans engagement", kind="Stage intensif",
            hook="Deux jours pour rattraper le premier trimestre.",
            desc="Pendant deux jours (16 h), retravaillez les notions du premier trimestre de la formation Acting : exploration, backstory et scènes 1. Il permet de rejoindre la formation en janvier, et reste ouvert à tous, sans engagement sur l'année.",
            benefits_label="Au programme",
            benefits=["Exploration, backstory et scènes 1 : les notions travaillées au premier trimestre.",
                      "16 h sur le week-end, avec les coaches du Method Acting Center.",
                      "Réservable seul, ou avec le stage intensif d'hiver des 9 & 10 janvier."]),
 "pri":dict(name="Stage intensif de printemps", date="16, 17 & 18 avril 2027", end="2027-04-18",
            duration="3 jours", place="Paris 13ᵉ", price="Tarif sur demande", level="", kind="Stage intensif",
            hook="3 jours pour donner plus de profondeur à votre jeu.",
            desc="Profitez de trois jours d'immersion pour approfondir votre pratique du jeu d'acteur. À travers des exercices d'exploration émotionnelle et de travail de scène, développez votre créativité, votre spontanéité et votre capacité à donner vie à un personnage, accompagné par les coaches du Method Acting Center.",
            benefits_label="Ce que vous allez expérimenter",
            benefits=["Explorer votre palette émotionnelle pour enrichir votre interprétation.",
                      "Approfondir le travail de scène en développant votre écoute, votre imagination et votre relation au partenaire.",
                      "Gagner en liberté et en justesse grâce à une pratique intensive et aux retours des coaches."]),
}
def h(t): return t.replace("&", "&amp;")
def value(k):
    d = SESSIONS[k]; return f'{d["name"]} ({d["date"]})'
def esc_attr(t): return t.replace("&", "&amp;").replace('"', "&quot;")
def cta(k, label="Je m'inscris au stage", cls="jpo-cta"):
    return f'<a href="#reservation" class="{cls}" data-stage="{esc_attr(value(k))}">{label} &rarr;</a>'

def lis(items): return "".join(f"<li>{i}</li>" for i in items)

PHOTOS = {"sc": "tournage-equipe-terrasse-acteurs-method-acting-center.jpg", "b": "scene-de-bar-acteur-tournage-method-acting-center.jpg", "cam": "retour-camera-tournage-exterieur-actrices-method-acting-center.jpg", "hiv": "tournage-exterieur-foret-acteurs-method-acting-center.jpg", "hiv2": "actrice-emotion-forte-method-acting-center.jpg", "pri": "direction-acteurs-stage-scenario-realisation-method-acting-center.jpg"}

def meta_chips(d):
    lvl = f'<span class="stage-level">{h(d["level"])}</span>' if d.get("level") else ""
    return (f'<div class="stage-meta"><span>{h(d["date"])} &middot; {d["duration"]}</span><span>{d["place"]}</span>'
            f'<span class="stage-price">{d["price"]}</span>{lvl}</div>')

def accordion(k, dark=False):
    d = SESSIONS[k]
    side = (f'\n          <div class="stage-side" aria-hidden="true"><img src="/uploads/{PHOTOS[k]}" alt="" loading="lazy"></div>' if dark else "")
    photo = ("" if dark else f'\n              <div class="stage-photo"><img src="/uploads/{PHOTOS[k]}" alt="{h(d["name"])} — Method Acting Center" loading="lazy"></div>')
    reassure = ""
    if d.get("reassure"):
        reassure = f'<div class="stage-reassure"><strong>{d["reassure"][0]}</strong><p>{d["reassure"][1]}</p></div>'
    return f'''        <!-- session {k} : {h(d["date"])} — masquée automatiquement après le {d["end"]} ; données dans SESSIONS -->
        <div class="jpo-card stage-card{' stage-card--dark' if dark else ''}" data-end="{d["end"]}" id="stage-{k}">{side}
          <button class="jpo-head stage-head" type="button" aria-expanded="false" aria-controls="panel-{k}">
            <div class="stage-head-main">
              <span class="stage-kind">{d["kind"]}</span>
              <h3 class="stage-title">{h(d["name"])}</h3>
              <p class="stage-hook">{d["hook"]}</p>
              {meta_chips(d)}
            </div>
            <span class="jpo-plus" aria-hidden="true">+</span>
          </button>
          <div class="jpo-panel" id="panel-{k}">
            <div class="jpo-panel-inner stage-panel">
              <div class="stage-panel-text">
                <p class="stage-desc">{d["desc"]}</p>
                <div class="jpo-field"><span class="jpo-label">{d["benefits_label"]}</span><ul class="stage-list">{lis(d["benefits"])}</ul></div>
                {reassure}
                <div class="jpo-field"><span class="jpo-label">Informations pratiques</span><p>Method Acting Center, 93 avenue d'Italie, {d["place"]} &middot; {h(d["date"])} &middot; {d["duration"]} &middot; {d["price"]}. Les horaires précis et les modalités vous sont confirmés par email après votre demande.</p></div>
                {cta(k)}
              </div>{photo}
            </div>
          </div>
        </div>
'''

# ---------- Stage à la une : changer FEATURED pour mettre un autre stage en avant ----------
FEATURED = "hiv"
WEEKEND = ["sc", "b", "cam"]          # ordre des stages week-end ; les sessions passées sont retirées au build

def featured(k):
    d = SESSIONS[k]
    online = ""
    if d.get("online"):
        t, txt, mode = d["online"]
        online = (f'\n          <div class="feat-online">\n            <span class="feat-online-icon" aria-hidden="true">&#9673;</span>\n            <div>\n'
                  f'              <strong>{t}</strong>\n              <p>{txt}</p>\n              <span class="feat-online-mode">{mode}</span>\n            </div>\n          </div>')
    reassure = (f'\n          <div class="stage-reassure"><strong>{d["reassure"][0]}</strong><p>{d["reassure"][1]}</p></div>' if d.get("reassure") else "")
    level = (f'\n          <span class="stage-level feat-level">{h(d["level"])}</span>' if d.get("level") else "")
    return (f'''      <!-- ======================================================================
           STAGE À LA UNE — {h(d["name"])} (FEATURED = "{k}").
           Masqué automatiquement après le {d["end"]} (data-end). Textes et dates : SESSIONS["{k}"].
           ====================================================================== -->
      <article class="feat" data-reveal data-end="{d["end"]}" id="stage-une">
        <div class="feat-media">
          <img src="/uploads/{d["feat_photo"]}" alt="{d["feat_alt"]}" style="object-position: {d["feat_pos"]}">
          <span class="feat-date">{h(d["date"])}</span>
        </div>
        <div class="feat-body">
          <span class="feat-tag">Stage à la une</span>
          <h3>{h(d["name"])}</h3>
          <p class="feat-hook">{d["hook"]}</p>{level}
          <div class="feat-meta">
            <div><span>Dates</span><strong>{h(d["date"])}</strong></div>
            <div><span>Durée</span><strong>{d["duration"]}</strong></div>
            <div><span>Lieu</span><strong>{d["place"]}</strong></div>
            <div><span>Tarif</span><strong class="feat-price">{d["price"]}</strong></div>
          </div>
          <p class="feat-desc">{d["desc"]}</p>
          <div class="jpo-field"><span class="jpo-label">{d["benefits_label"]}</span>
            <ul class="stage-list">{lis(d["benefits"])}</ul>
          </div>{reassure}{online}
          {cta(k, cls="feat-cta")}
        </div>
      </article>
      <!-- ====================== fin STAGE À LA UNE ====================== -->
''')

UPCOMING = [k for k in WEEKEND if SESSIONS[k]["end"] >= TODAY]
ONLINE_OFFER = any(SESSIONS[k].get("online") for k in UPCOMING)
d = SESSIONS[FEATURED]
SECTIONS = f'''  <!-- ============ STAGES : INTRODUCTION + STAGE À LA UNE + STAGES WEEK-END ============ -->
  <section id="stages" data-screen-label="Stages" style="background: #F7F4EE; border-radius: 40px 40px 0 0; margin-top: -40px; position: relative">
    <div style="max-width: 1200px; margin: 0 auto; padding: 100px 24px 80px; display: flex; flex-direction: column; gap: 48px">
      <div data-reveal style="display: flex; flex-direction: column; gap: 22px; max-width: 70ch">
        <div style="display: flex; align-items: center; gap: 12px">
          <span style="width: 40px; height: 2px; background: #E0261F; display: inline-block"></span>
          <span style="font-family: 'Oswald', sans-serif; font-size: 14px; letter-spacing: 3px; text-transform: uppercase; color: #6B655C">Nos stages &middot; Paris 13ᵉ{" et en ligne" if ONLINE_OFFER else ""}</span>
        </div>
        <h2 style="font-family: 'Oswald', sans-serif; font-weight: 700; font-size: clamp(40px, 5vw, 76px); text-transform: uppercase; line-height: 0.98; margin: 0">La Méthode ne se comprend pas seulement. <span style="color: #E0261F">Elle se vit.</span></h2>
        <p style="margin: 0; font-size: 19px; line-height: 1.75; color: #3B362F">Découvrez nos stages pratiques. Que vous souhaitiez faire vos premiers pas dans le jeu d'acteur, approfondir votre technique ou explorer l'écriture et la réalisation, chaque stage est une occasion d'expérimenter, de créer et de progresser.</p>
      </div>

      <div style="display: flex; flex-direction: column; gap: 16px">
{featured(FEATURED)}
      <!-- ============ STAGES WEEK-END (accordéons) ============ -->
      <div id="weekend" data-reveal style="display: flex; flex-direction: column; gap: 16px">
{"".join(accordion(k) for k in UPCOMING if k != FEATURED)}      </div>
      </div>
    </div>
  </section>

  <!-- ============ STAGES INTENSIFS ============ -->
  <section id="intensifs" data-screen-label="Stages intensifs" style="background: #FFFFFF; border-top: 1px solid #EEE9DF">
    <div style="max-width: 1200px; margin: 0 auto; padding: 90px 24px 90px; display: flex; flex-direction: column; gap: 32px">
      <div data-reveal style="display: flex; flex-direction: column; gap: 18px; max-width: 70ch">
        <div style="display: flex; align-items: center; gap: 12px">
          <span style="width: 40px; height: 2px; background: #E0261F; display: inline-block"></span>
          <span style="font-family: 'Oswald', sans-serif; font-size: 14px; letter-spacing: 3px; text-transform: uppercase; color: #6B655C">Stages intensifs</span>
        </div>
        <h2 style="font-family: 'Oswald', sans-serif; font-weight: 700; font-size: clamp(36px, 4.6vw, 68px); text-transform: uppercase; line-height: 1.0; margin: 0">Plus de temps pour explorer.<br><span style="color: #E0261F">Plus de liberté pour jouer.</span></h2>
        <p style="margin: 0; font-size: 18px; line-height: 1.75; color: #3B362F">Profitez des vacances pour vous immerger dans la pratique du jeu d'acteur. Pendant plusieurs jours, approfondissez votre technique, explorez de nouvelles facettes de votre jeu et progressez à votre rythme, accompagnés par les coaches du Method Acting Center.</p>
      </div>
      <div data-reveal style="display: flex; flex-direction: column; gap: 16px">
{"".join(accordion(k, dark=True) for k in ("hiv", "hiv2", "pri") if k != FEATURED)}      </div>
    </div>
  </section>

  <!-- ============ POURQUOI LE METHOD ACTING CENTER ============ -->
  <section id="pourquoi" data-screen-label="Pourquoi" style="background: #F7F4EE">
    <div style="max-width: 1200px; margin: 0 auto; padding: 100px 24px 48px; display: flex; flex-direction: column; gap: 40px">
      <div data-reveal style="display: flex; flex-direction: column; gap: 18px; max-width: 70ch">
        <div style="display: flex; align-items: center; gap: 12px">
          <span style="width: 40px; height: 2px; background: #E0261F; display: inline-block"></span>
          <span style="font-family: 'Oswald', sans-serif; font-size: 14px; letter-spacing: 3px; text-transform: uppercase; color: #6B655C">Pourquoi le Method Acting Center&nbsp;?</span>
        </div>
        <h2 style="font-family: 'Oswald', sans-serif; font-weight: 700; font-size: clamp(36px, 4.6vw, 68px); text-transform: uppercase; line-height: 1.0; margin: 0">Une Méthode exigeante.<br><span style="color: #E0261F">Un cadre pour oser.</span></h2>
        <p style="margin: 0; font-size: 18px; line-height: 1.75; color: #3B362F">Au Method Acting Center, apprendre à jouer, c'est aussi apprendre à explorer, à expérimenter et à prendre des risques. Nos coaches vous accompagnent dans un environnement à la fois bienveillant et exigeant, où chacun peut progresser à son rythme.</p>
      </div>
      <div class="why-grid">
        <div class="why-card" data-reveal><span class="why-num">01</span><div><h3>Une Méthode concrète, éprouvée depuis plus de 25 ans</h3><p>Inspirée de Stanislavski et de l'Actors Studio, notre Méthode vous apprend à ressentir et à jouer vrai grâce à des outils concrets, enrichis depuis 1999.</p></div></div>
        <div class="why-card" data-reveal><span class="why-num">02</span><div><h3>Des coaches en activité</h3><p>Acteurs et professionnels en activité, nos coaches transmettent une expérience concrète des plateaux, castings et tournages.</p></div></div>
        <div class="why-card" data-reveal><span class="why-num">03</span><div><h3>Un cadre bienveillant et exigeant</h3><p>Un environnement où vous pouvez expérimenter, vous tromper et progresser grâce à un accompagnement personnalisé et des retours constructifs.</p></div></div>
        <div class="why-card" data-reveal><span class="why-num">04</span><div><h3>Une véritable communauté de création</h3><p>Acteurs, scénaristes et réalisateurs se rencontrent et collaborent autour de projets communs, au-delà des cours.</p></div></div>
      </div>
    </div>
  </section>

  <!-- ============ BANDEAU ANIMÉ (déplacé sous « Pourquoi ») ============ -->
  <div class="mq" data-screen-label="Marquee" aria-hidden="true">
    <div class="mq-track">
      <span class="mq-group"><span>Déclencher</span><span>Maîtriser</span><span>Reproduire</span><span class="mq-hl">Jouer vrai</span><span>Méthode Stanislavski</span></span>
      <span class="mq-group"><span>Déclencher</span><span>Maîtriser</span><span>Reproduire</span><span class="mq-hl">Jouer vrai</span><span>Méthode Stanislavski</span></span>
    </div>
  </div>

'''

def pick(k):
    d = SESSIONS[k]
    return (f'            <!-- session {k} — masquée automatiquement après le {d["end"]} -->\n'
            f'            <label class="stage-pick" data-end="{d["end"]}"><input type="checkbox" name="stage" data-key="{k}" value="{esc_attr(value(k))}" data-date="{esc_attr(d["date"])}" data-price="{d["price"]}">'
            f'<span><strong>{h(d["name"])}</strong><small>{d["kind"]} &middot; {h(d["date"])} &middot; {d["price"]}</small></span></label>\n')

FORMAT_SC = f'''            <!-- choix du format, visible seulement quand le stage d'écriture est coché -->
            <div class="sc-format" id="sc-format" data-end="{SESSIONS["sc"]["end"]}" style="display:none">
              <fieldset>
                <legend>Comment souhaitez-vous participer&nbsp;?</legend>
                <label class="fmt"><input type="radio" name="format_sc" value="En présentiel — Paris 13ᵉ"><span>En présentiel &mdash; Paris 13ᵉ</span></label>
                <label class="fmt"><input type="radio" name="format_sc" value="À distance — En ligne"><span>À distance &mdash; En ligne</span></label>
              </fieldset>
            </div>
'''

input_css = "font-family: 'Archivo', sans-serif; font-size: 16px; background: #F7F4EE; border: 1px solid #EEE9DF; border-radius: 12px; color: #14120F; padding: 14px 16px; outline: none; box-sizing: border-box; width: 100%"
lab = "display: flex; flex-direction: column; gap: 8px; font-family: 'Oswald', sans-serif; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #6B655C"
source_select = re.search(r'<select name="source"[^>]*>.*?</select>', s, re.S)
source_select = source_select.group(0) if source_select else ''
if not source_select:
    source_select = re.search(r'<select name="source"[^>]*>.*?</select>', open(SRC, encoding="utf-8").read(), re.S).group(0)

FORM = f'''  <!-- ============ RÉSERVATION ============ -->
  <section id="reservation" data-screen-label="Reservation" style="background: #F7F4EE; color: #14120F; border-radius: 40px 40px 0 0; border-top: 1px solid #EEE9DF">
    <div style="max-width: 1200px; margin: 0 auto; padding: 100px 24px 100px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 56px; align-items: start">
      <div data-reveal style="display: flex; flex-direction: column; gap: 24px">
        <div style="display: flex; align-items: center; gap: 12px">
          <span style="width: 40px; height: 2px; background: #E0261F; display: inline-block"></span>
          <span style="font-family: 'Oswald', sans-serif; font-size: 14px; letter-spacing: 3px; text-transform: uppercase; color: #6B655C">À vous de jouer</span>
        </div>
        <h2 style="font-family: 'Oswald', sans-serif; font-weight: 700; font-size: clamp(42px, 5.5vw, 72px); text-transform: uppercase; line-height: 0.98; margin: 0">Réservez votre <span style="color: #E0261F">stage.</span></h2>
        <p style="font-size: 18px; line-height: 1.7; color: #6B655C; margin: 0; max-width: 48ch">Choisissez le stage qui vous correspond et envoyez votre demande de réservation. L'équipe du Method Acting Center vous confirmera votre place et les modalités pratiques par email.</p>
        <ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px; font-size: 16px; color: #14120F">
          <li style="display: flex; gap: 12px; align-items: baseline"><span style="color: #E0261F; font-weight: 700">&#10003;</span><span>Stages accessibles aux débutants comme aux profils expérimentés, selon le programme.</span></li>
          <li style="display: flex; gap: 12px; align-items: baseline"><span style="color: #E0261F; font-weight: 700">&#10003;</span><span>Des coaches en activité pour vous accompagner.</span></li>
          <li style="display: flex; gap: 12px; align-items: baseline"><span style="color: #E0261F; font-weight: 700">&#10003;</span><span>Des exercices pratiques pour progresser à votre rythme.</span></li>
        </ul>
        <div style="font-size: 15px; line-height: 1.7; color: #6B655C">Une question avant de réserver&nbsp;? <a href="tel:+33607414125" style="color: #14120F; text-decoration: none; font-weight: 600">+33 6 07 41 41 25</a> &middot; <a href="mailto:contact@methodacting.fr" style="color: #14120F; text-decoration: none; font-weight: 600">contact@methodacting.fr</a> &middot; <a href="https://wa.me/qr/TPPR3BYKF55FD1" target="_blank" rel="noopener" style="color: #14120F; text-decoration: none; font-weight: 600">WhatsApp</a></div>
        <div style="width: 100%; aspect-ratio: 16 / 9; border-radius: 20px; overflow: hidden; margin-top: 12px"><img data-img="contact_scene" alt="Deux acteurs en travail de scène, noir et blanc" style="width: 100%; height: 100%; object-fit: cover; display: block"></div>
      </div>
      <div data-reveal>
        <form id="stages-form" novalidate style="background: #FFFFFF; border: 1px solid #EEE9DF; border-radius: 28px; padding: clamp(28px, 4vw, 48px); display: flex; flex-direction: column; gap: 22px">
          <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true" style="position: absolute; left: -9999px; width: 0; height: 0; opacity: 0">
          <div style="display: flex; flex-direction: column; gap: 12px">
            <span style="font-family: 'Oswald', sans-serif; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #6B655C">Les stages qui m'intéressent <span style="text-transform: none; letter-spacing: 0; color: #6B655C">(un ou plusieurs)</span></span>
            <div id="stage-list" style="display: flex; flex-direction: column; gap: 10px">
{pick("sc")}{FORMAT_SC}{pick("b")}{pick("cam")}{pick("hiv")}{pick("hiv2")}{pick("pri")}            </div>
            <div id="stages-recap" class="book-recap">Aucun stage sélectionné pour l'instant.</div>
          </div>
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr)); gap: 22px">
            <label style="{lab}">Prénom<input name="prenom" type="text" required placeholder="Votre prénom" style="{input_css}"></label>
            <label style="{lab}">Nom<input name="nom" type="text" required placeholder="Votre nom" style="{input_css}"></label>
          </div>
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr)); gap: 22px">
            <label style="{lab}">Email<input name="email" type="email" autocomplete="email" placeholder="vous@exemple.fr" style="{input_css}"></label>
            <label style="{lab}">Téléphone<input name="telephone" type="tel" autocomplete="tel" placeholder="06 12 34 56 78" style="{input_css}"></label>
          </div>
          <label style="{lab}">Message <span style="text-transform: none; letter-spacing: 0; color: #6B655C">(facultatif)</span><textarea name="message" rows="3" placeholder="Votre expérience, une question…" style="{input_css}; resize: vertical"></textarea></label>
          <label style="{lab}">Comment avez-vous connu Method Acting Center&nbsp;?
            {source_select}
          </label>
          <button type="submit" style="font-family: 'Oswald', sans-serif; font-size: 17px; letter-spacing: 2px; text-transform: uppercase; font-weight: 600; background: #E0261F; color: #FFFFFF; border: none; cursor: pointer; padding: 19px 0; border-radius: 999px; transition: background .15s ease, transform .15s ease" style-hover="background: #14120F; transform: translateY(-2px)">Réserver mon stage</button>
          <p style="margin: 0; font-size: 13px; color: #6B655C; line-height: 1.5">En envoyant ce formulaire, vous acceptez d’être recontacté(e) par Method Acting Center. Vos données ne seront jamais partagées.</p>
        </form>
        <div id="stages-success" style="display:none">
          <div style="background: #FFFFFF; border: 1px solid #E0261F; border-radius: 28px; padding: 64px 48px; display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center">
            <span style="font-family: 'Oswald', sans-serif; font-size: 56px; color: #E0261F; line-height: 1">&#10003;</span>
            <h3 style="font-family: 'Oswald', sans-serif; font-size: 28px; text-transform: uppercase; margin: 0">Demande envoyée&nbsp;!</h3>
            <p id="stages-success-recap" style="margin: 0; font-size: 16px; color: #6B655C; max-width: 42ch; line-height: 1.6">Merci&nbsp;! L'équipe du Method Acting Center vous confirme votre place et les modalités pratiques par email.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ COURS D'ESSAI GRATUIT ============ -->
  <section id="essai" data-screen-label="Cours d'essai" style="background: #0B0A0A; color: #F4F1EC">
    <div style="max-width: 1000px; margin: 0 auto; padding: 100px 24px 120px; display: flex; flex-direction: column; align-items: center; gap: 26px; width: 100%; text-align: center">
      <div data-reveal style="display: flex; align-items: center; gap: 12px">
        <span style="width: 40px; height: 2px; background: #E0261F; display: inline-block"></span>
        <span style="font-family: 'Oswald', sans-serif; font-size: 14px; letter-spacing: 3px; text-transform: uppercase; color: #B7B0A6">Une autre façon de commencer</span>
      </div>
      <h2 data-reveal style="font-family: 'Oswald', sans-serif; font-weight: 700; font-size: clamp(38px, 5.2vw, 76px); text-transform: uppercase; line-height: 1.0; margin: 0">Pas encore prêt<br>à réserver <span style="color: transparent; -webkit-text-stroke: 1.5px #E0261F">un stage&nbsp;?</span></h2>
      <p data-reveal style="margin: 0; font-size: 19px; line-height: 1.7; color: #B7B0A6; max-width: 56ch">Commencez par un cours d'essai gratuit. Intégrez un atelier aux côtés des élèves du Method Acting Center, découvrez la Méthode en conditions réelles et faites-vous votre propre idée, sans engagement.</p>
      <div data-reveal style="display: flex; gap: 14px 28px; flex-wrap: wrap; justify-content: center; font-family: 'Oswald', sans-serif; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; color: #F4F1EC">
        <span>&#10003; Gratuit</span><span>&#10003; Sans engagement</span><span>&#10003; 2 cours d'essai offerts</span>
      </div>
      <a data-reveal href="{SITE}cours-essai.html#reservation" style="font-family: 'Oswald', sans-serif; font-size: 17px; letter-spacing: 2px; text-transform: uppercase; font-weight: 600; background: #E0261F; color: #FFFFFF; text-decoration: none; padding: 21px 44px; border-radius: 999px; display: inline-block; margin-top: 8px; transition: transform .15s ease, background .15s ease" style-hover="background: #F4F1EC; color: #0B0A0A; transform: translateY(-2px)">Réserver mon cours d'essai</a>
    </div>
  </section>

'''

# Assemblage : … Méthode | SECTIONS | avis | films | FORM | footer
footer_marker = "  <!-- ============ FOOTER (identique au site) ============ -->"
s = s.replace(footer_marker, SECTIONS + avis + films + FORM + footer_marker, 1)

# ---------- 7. CSS ----------
CSS = '''
  /* ===== Landing stages ===== */
  #mac-landing .stage-list { list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:9px; }
  #mac-landing .stage-list li { position:relative; padding-left:24px; font-size:15.5px; line-height:1.55; color:#3B362F; }
  #mac-landing .stage-list li::before { content:"\\2713"; position:absolute; left:0; top:0; color:#E0261F; font-weight:700; }
  /* hero : encart « stage à la une » */
  #mac-landing .hero-event { display:flex; flex-direction:column; gap:6px; background:#FFFFFF; border:1px solid rgba(224,38,31,0.45); border-left:4px solid #E0261F; border-radius:16px; padding:16px 18px; max-width:380px; box-shadow:0 14px 30px rgba(224,38,31,0.08); }
  #mac-landing .hero-event-tag { font-family:'Oswald',sans-serif; font-size:11.5px; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; color:#E0261F; }
  #mac-landing .hero-event-title { font-family:'Oswald',sans-serif; font-size:19px; text-transform:uppercase; font-weight:700; line-height:1.15; color:#14120F; }
  #mac-landing .hero-event p { margin:0; font-size:14.5px; line-height:1.5; color:#3B362F; }
  #mac-landing .hero-event-cta { align-self:flex-start; margin-top:6px; font-family:'Oswald',sans-serif; font-size:13px; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; color:#E0261F; text-decoration:none; border-bottom:2px solid #E0261F; padding:4px 0 2px; }
  #mac-landing .hero-event-cta:hover { color:#14120F; border-color:#14120F; }
  /* stage à la une : photo réduite, texte prioritaire */
  #mac-landing .feat { display:grid; grid-template-columns:minmax(0,3fr) minmax(0,8fr); background:#FFFFFF; border:1px solid rgba(224,38,31,0.45); border-radius:28px; overflow:hidden; box-shadow:0 30px 60px rgba(224,38,31,0.10); }
  #mac-landing .feat-media { position:relative; min-height:300px; background:#14120F; }
  #mac-landing .feat-media img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; display:block; }
  #mac-landing .feat-date { position:absolute; top:20px; left:20px; background:#E0261F; color:#FFFFFF; font-family:'Oswald',sans-serif; font-size:13px; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; padding:10px 16px; border-radius:999px; box-shadow:0 10px 24px rgba(20,18,15,0.18); }
  #mac-landing .feat-body { padding:clamp(26px,3.6vw,46px); display:flex; flex-direction:column; gap:18px; min-width:0; }
  #mac-landing .feat-tag { align-self:flex-start; font-family:'Oswald',sans-serif; font-size:11px; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; color:#E0261F; background:rgba(224,38,31,0.08); padding:7px 12px; border-radius:999px; }
  #mac-landing .feat-body h3 { font-family:'Oswald',sans-serif; font-weight:700; font-size:clamp(26px,2.8vw,38px); text-transform:uppercase; line-height:1.04; margin:0; }
  #mac-landing .feat-level { align-self:flex-start; margin-top:-4px; }
  #mac-landing .feat-hook { margin:-6px 0 0; font-family:'Oswald',sans-serif; font-size:clamp(18px,1.8vw,22px); font-weight:500; color:#E0261F; line-height:1.3; }
  #mac-landing .feat-desc { margin:0; font-size:16.5px; line-height:1.7; color:#3B362F; }
  #mac-landing .feat-meta { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px 20px; padding:16px 0; border-top:1px solid #EEE9DF; border-bottom:1px solid #EEE9DF; }
  #mac-landing .feat-meta div { display:flex; flex-direction:column; gap:4px; min-width:0; }
  #mac-landing .feat-meta span { font-family:'Oswald',sans-serif; font-size:11px; letter-spacing:1.5px; text-transform:uppercase; color:#6B655C; }
  #mac-landing .feat-meta strong { font-size:15px; color:#14120F; font-weight:600; line-height:1.3; }
  #mac-landing .feat-meta .feat-price { font-family:'Oswald',sans-serif; font-size:22px; color:#E0261F; font-weight:700; }
  #mac-landing .feat-online { display:grid; grid-template-columns:auto 1fr; gap:14px; background:#14120F; color:#F4F1EC; border-radius:18px; padding:20px 22px; }
  #mac-landing .feat-online-icon { color:#E0261F; font-size:22px; line-height:1.2; }
  #mac-landing .feat-online strong { display:block; font-family:'Oswald',sans-serif; font-size:18px; text-transform:uppercase; letter-spacing:.5px; line-height:1.2; margin-bottom:6px; }
  #mac-landing .feat-online p { margin:0 0 10px; font-size:15px; line-height:1.6; color:#D9D3CA; }
  #mac-landing .feat-online-mode { display:inline-block; font-family:'Oswald',sans-serif; font-size:12px; letter-spacing:1.3px; text-transform:uppercase; font-weight:600; color:#FFFFFF; background:#E0261F; padding:7px 12px; border-radius:999px; }
  #mac-landing .feat-cta { align-self:flex-start; font-family:'Oswald',sans-serif; font-size:16px; letter-spacing:2px; text-transform:uppercase; font-weight:600; background:#E0261F; color:#FFFFFF; text-decoration:none; padding:18px 34px; border-radius:999px; transition:background .15s ease, transform .15s ease; }
  #mac-landing .feat-cta:hover { background:#14120F; color:#FFFFFF; transform:translateY(-2px); }
  /* accordéons stages : carte fermée compacte */
  #mac-landing .stage-head { align-items:flex-start; padding:24px 30px; }
  #mac-landing .stage-head-main { flex:1; display:flex; flex-direction:column; gap:7px; min-width:0; }
  #mac-landing .stage-kind { font-family:'Oswald',sans-serif; font-size:11px; letter-spacing:1.5px; text-transform:uppercase; font-weight:600; color:#E0261F; }
  #mac-landing .stage-title { font-family:'Oswald',sans-serif; font-size:clamp(20px,2.2vw,27px); text-transform:uppercase; font-weight:600; color:#14120F; margin:0; line-height:1.12; }
  #mac-landing .stage-hook { margin:0; font-size:16px; line-height:1.5; color:#3B362F; }
  #mac-landing .stage-meta { display:flex; flex-wrap:wrap; align-items:center; gap:6px 18px; margin-top:2px; font-family:'Oswald',sans-serif; font-size:13px; letter-spacing:1.2px; text-transform:uppercase; color:#6B655C; }
  #mac-landing .stage-price { color:#E0261F; font-weight:700; }
  #mac-landing .stage-level { font-size:11.5px; letter-spacing:1.2px; color:#14120F; background:rgba(224,38,31,0.10); border:1px solid rgba(224,38,31,0.35); padding:5px 10px; border-radius:999px; }
  #mac-landing .stage-card.open .jpo-panel { max-height:1600px; }
  /* carte ouverte : texte + photo réduite */
  #mac-landing .stage-card .jpo-panel-inner.stage-panel { padding:0 30px 30px; display:grid; grid-template-columns:minmax(0,1fr) 260px; gap:28px; align-items:start; }
  #mac-landing .stage-panel-text { display:flex; flex-direction:column; gap:18px; min-width:0; }
  #mac-landing .stage-desc { margin:0; font-size:16px; line-height:1.7; color:#3B362F; max-width:70ch; }
  #mac-landing .stage-photo { aspect-ratio:4/3; border-radius:14px; overflow:hidden; background:#14120F; }
  #mac-landing .stage-photo img { width:100%; height:100%; object-fit:cover; display:block; }
  #mac-landing .stage-reassure { background:#F7F4EE; border-left:3px solid #E0261F; border-radius:10px; padding:14px 16px; }
  #mac-landing .stage-reassure strong { display:block; font-size:15px; color:#14120F; margin-bottom:4px; }
  #mac-landing .stage-reassure p { margin:0; font-size:14.5px; line-height:1.6; color:#6B655C; }
  #mac-landing .stage-card .jpo-field p { max-width:70ch; }
  #mac-landing [data-end].is-expired { display:none !important; }
  /* respiration entre le carrousel du hero et « Ce n'est pas le talent » */
  #mac-landing #methode { margin-top:clamp(48px,6vw,88px); }
  /* intensifs : photo latérale pleine hauteur à l'ouverture (disposition de la carte à la une) */
  #mac-landing .stage-card--dark { display:grid; grid-template-columns:0fr minmax(0,1fr); transition:grid-template-columns .35s ease, box-shadow .2s ease, border-color .2s ease; }
  #mac-landing .stage-card--dark.open { grid-template-columns:minmax(0,3fr) minmax(0,8fr); }
  #mac-landing .stage-card--dark > .stage-side { grid-column:1; grid-row:1 / span 2; position:relative; min-width:0; overflow:hidden; background:#0B0A0A; }
  #mac-landing .stage-card--dark > .stage-side img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; display:block; }
  #mac-landing .stage-card--dark > .jpo-head { grid-column:2; grid-row:1; }
  #mac-landing .stage-card--dark > .jpo-panel { grid-column:2; grid-row:2; }
  #mac-landing .stage-card--dark .jpo-panel-inner.stage-panel { grid-template-columns:minmax(0,1fr); }
  /* intensifs : variante sombre */
  #mac-landing .stage-card--dark { background:#14120F; border-color:#2A2622; }
  #mac-landing .stage-card--dark.open { border-color:rgba(224,38,31,0.55); box-shadow:0 24px 48px rgba(20,18,15,0.25); }
  #mac-landing .stage-card--dark .stage-title { color:#FFFFFF; }
  #mac-landing .stage-card--dark .stage-hook, #mac-landing .stage-card--dark .stage-desc { color:#E6E0D6; }
  #mac-landing .stage-card--dark .stage-meta { color:#C9C2B8; }
  #mac-landing .stage-card--dark .stage-price { color:#FF5A4F; }
  #mac-landing .stage-card--dark .stage-kind { color:#FF5A4F; }
  #mac-landing .stage-card--dark .jpo-plus { color:#FF5A4F; }
  #mac-landing .stage-card--dark .jpo-label { color:#FF5A4F; }
  #mac-landing .stage-card--dark .stage-list li { color:#E6E0D6; }
  #mac-landing .stage-card--dark .stage-list li::before { color:#FF5A4F; }
  #mac-landing .stage-card--dark .jpo-field p { color:#C9C2B8; }
  #mac-landing .stage-card--dark .jpo-cta { background:#E0261F; }
  #mac-landing .stage-card--dark .jpo-cta:hover { background:#FFFFFF; color:#14120F; }
  #mac-landing .stage-card--dark .jpo-head:focus-visible, #mac-landing .stage-head:focus-visible { outline:2px solid #E0261F; outline-offset:-4px; border-radius:18px; }
  /* pourquoi : 2 × 2 */
  #mac-landing .why-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:18px; }
  #mac-landing .why-card { background:#FFFFFF; border:1px solid #EEE9DF; border-radius:20px; padding:24px 28px; display:grid; grid-template-columns:clamp(46px,4.2vw,58px) 1fr; gap:18px; align-items:start; transition:transform .2s ease, box-shadow .2s ease, border-color .2s ease; }
  #mac-landing .why-card:hover { transform:translateY(-4px); box-shadow:0 20px 40px rgba(20,18,15,0.08); border-color:rgba(224,38,31,0.3); }
  #mac-landing .why-num { font-family:'Oswald',sans-serif; font-size:clamp(32px,3.2vw,44px); font-weight:700; color:transparent; -webkit-text-stroke:1.5px #E0261F; line-height:1; }
  #mac-landing .why-card h3 { font-family:'Oswald',sans-serif; font-size:20px; text-transform:uppercase; margin:0 0 6px; line-height:1.15; }
  #mac-landing .why-card p { margin:0; font-size:15.5px; line-height:1.6; color:#6B655C; }
  /* bandeau animé */
  #mac-landing .mq { overflow:hidden; background:#F7F4EE; padding:8px 0 0; white-space:nowrap; }
  #mac-landing .mq-track { display:flex; width:max-content; animation:mac-marquee 30s linear infinite; will-change:transform; }
  #mac-landing .mq-group { display:flex; flex:0 0 auto; }
  #mac-landing .mq-group span { font-family:'Oswald',sans-serif; font-size:clamp(34px,4.6vw,68px); letter-spacing:3px; text-transform:uppercase; font-weight:600; color:transparent; -webkit-text-stroke:1px #14120F; padding-right:.85em; line-height:1.15; }
  #mac-landing .mq-group .mq-hl { color:#E0261F; -webkit-text-stroke:0; }
  @media (prefers-reduced-motion: reduce){ #mac-landing .mq-track { animation:none; } }
  /* formulaire : cases à cocher stages */
  #mac-landing .stage-pick { display:flex; align-items:flex-start; gap:12px; cursor:pointer; background:#F7F4EE; border:1px solid #EEE9DF; border-left:3px solid #E0261F; border-radius:12px; padding:13px 14px; transition:background .15s ease, box-shadow .15s ease; }
  #mac-landing .stage-pick:hover { background:#FFFFFF; }
  #mac-landing .stage-pick input { margin:3px 0 0; width:20px; height:20px; accent-color:#E0261F; flex:0 0 auto; }
  #mac-landing .stage-pick > span { display:flex; flex-direction:column; gap:2px; min-width:0; }
  #mac-landing .stage-pick strong { font-family:'Oswald',sans-serif; font-size:15px; letter-spacing:.3px; color:#14120F; font-weight:600; line-height:1.25; }
  #mac-landing .stage-pick small { font-size:12.5px; color:#6B655C; line-height:1.4; }
  #mac-landing .stage-pick:has(input:checked) { background:#FFFFFF; box-shadow:0 0 0 2px #E0261F; }
  #mac-landing .stage-pick.is-prefilled { box-shadow:0 0 0 3px rgba(224,38,31,0.35); }
  #mac-landing .sc-format { margin:-2px 0 4px 18px; }
  #mac-landing .sc-format fieldset { margin:0; border:1px solid #EEE9DF; border-radius:12px; padding:12px 14px 14px; display:flex; flex-wrap:wrap; gap:10px; background:#FFFFFF; }
  #mac-landing .sc-format legend { padding:0 6px; font-family:'Oswald',sans-serif; font-size:13px; letter-spacing:1.5px; text-transform:uppercase; color:#14120F; font-weight:600; }
  #mac-landing .sc-format .fmt { flex:1 1 200px; display:flex; align-items:center; gap:10px; cursor:pointer; border:1px solid #EEE9DF; border-radius:10px; padding:12px 14px; font-size:15px; color:#14120F; background:#F7F4EE; min-height:48px; }
  #mac-landing .sc-format .fmt input { width:20px; height:20px; margin:0; accent-color:#E0261F; flex:0 0 auto; }
  #mac-landing .sc-format .fmt:has(input:checked) { background:#FFFFFF; box-shadow:0 0 0 2px #E0261F; border-color:transparent; }
  #mac-landing .sc-format.is-error fieldset { border-color:#E0261F; background:rgba(224,38,31,0.06); }
  @media (max-width:900px){ #mac-landing .feat { grid-template-columns:1fr; } #mac-landing .feat-media { min-height:0; aspect-ratio:16/7; } #mac-landing .feat-meta { grid-template-columns:repeat(2,minmax(0,1fr)); } }
  @media (max-width:760px){ #mac-landing .stage-card--dark, #mac-landing .stage-card--dark.open { grid-template-columns:minmax(0,1fr); } #mac-landing .stage-card--dark > .stage-side { grid-column:1; grid-row:2; height:0; transition:height .35s ease; } #mac-landing .stage-card--dark.open > .stage-side { height:auto; aspect-ratio:16/7; } #mac-landing .stage-card--dark > .jpo-head { grid-column:1; } #mac-landing .stage-card--dark > .jpo-panel { grid-column:1; grid-row:3; } #mac-landing .stage-card--dark .jpo-panel-inner.stage-panel { padding-top:22px; } #mac-landing .why-grid { grid-template-columns:1fr; } #mac-landing .stage-card .jpo-panel-inner.stage-panel { grid-template-columns:1fr; } #mac-landing .stage-photo { order:-1; aspect-ratio:16/8; max-height:220px; } }
  @media (max-width:640px){ #mac-landing .stage-head { padding:20px 18px; } #mac-landing .stage-card .jpo-panel-inner.stage-panel { padding:0 18px 24px; } #mac-landing .hero-event { max-width:none; padding:14px 16px; } #mac-landing .feat-online { padding:18px; } #mac-landing .sc-format { margin-left:0; } }
  /* footer : couleurs harmonisées (cette page uniquement ; #mac-landing a l'emportait et colorait tout en rouge) */
  #mac-landing .site-footer h4 { color:#FFFFFF; }
  #mac-landing .site-footer a { color:#DAD4CB; }
  #mac-landing .site-footer a:hover { color:#E0261F; }
  #mac-landing .site-footer a[aria-current="page"] { color:#E0261F; }
  #mac-landing .site-footer a.brand, #mac-landing .site-footer a.brand:hover { color:#E0261F; }
  #mac-landing .site-footer .footer-alt { border-color:rgba(244,241,236,0.45); }
  #mac-landing .site-footer .footer-alt:hover { background:#E0261F; border-color:#E0261F; color:#FFFFFF !important; }
  #mac-landing a:focus-visible, #mac-landing button:focus-visible, #mac-landing input:focus-visible, #mac-landing select:focus-visible, #mac-landing textarea:focus-visible { outline:2px solid #E0261F; outline-offset:3px; border-radius:4px; }
  /* zones tactiles : points des carrousels et liens de contact */
  #mac-landing .rev-dot, #mac-landing #hero-dots button { position:relative; }
  #mac-landing .rev-dot::after, #mac-landing #hero-dots button::after { content:""; position:absolute; inset:-14px -6px; }
  #mac-landing #reservation a[href^="tel:"], #mac-landing #reservation a[href^="mailto:"], #mac-landing #reservation a[href*="wa.me"] { display:inline-block; padding:8px 0; }
'''
s = s.replace("\n</style>", CSS + "</style>", 1)

# ---------- 8. JS : avis, données JPO retirées, formulaire stages ----------
reviews = [
 {"quote": "Après deux premiers stages (exploration et scenes) chez Method Acting Center en 2023, je me suis de nouveau inscrit cette année pour le stage d’hiver. Encore une fois cette année j’ai été très satisfait des cours dispensés. Les profs sont vraiment investis et passionés, les ateliers sont instructifs et organisés autour d’une méthode précise qui me semble maintenant indispensable pour mon jeu. Je sens que j’ai progressé pendant ces 4 jours et je compte me réinscrire dès que possible à un stage / classe d’été / etc. Encore merci à l’équipe pédagogique et merci aux autres comédiens qui étaient là pendant ce stage. Note : Si vous pouviez monter une antenne à Barcelone ou y organiser des stages comme celui-ci ce serait top :) Bonne continuation !", "name": "Antoine Ppr", "date": "2024", "link": "https://share.google/Yygbq9L4y0KN0ncDx"},
 {"quote": "Ecole de formation qui prend tous les participants de là où ils en sont pour les faire progresser dans la bienveillance. L'écoute est mutuelle et la qualité des stages donne envie de poursuivre. J'ai pu faire plusieurs stages week-end avec plaisir. L'école semble en pleine évolution en proposant des nouveautés, à suivre !", "name": "Anne-Sophie Cotroneo", "date": "2018", "link": "https://share.google/2PnWeEdpYnzOIe3rJ"},
 {"quote": "J'ai participé à plusieurs stages pour découvrir la \"méthode\" et cela m'a beaucoup apporté. Je recommande ces stages de weekend à tous ceux, tous niveaux confondus, qui auraient envie de dépasser leurs limites et faire une nouvelle expérience ! Très bonne ambiance instaurée par des coachs vraiment bienveillants et exigeants. Et une équipe administrative à l'écoute et réactive. Je m'y suis tellement bien sentie, qu'après avoir participé ponctuellement aux stages, j'ai suivi des cours à l'année.", "name": "Celine Larmoyer", "date": "2020", "link": "https://share.google/rQzMyyBFP2Y4O1Voz"},
]
js_rev = "  var REVIEWS = [\n" + ",\n".join("    " + json.dumps(r, ensure_ascii=False) for r in reviews) + "\n  ];"
s, n = re.subn(r"  var REVIEWS = \[\n.*?\n  \];", lambda m: js_rev, s, count=1, flags=re.S); assert n == 1
s, n = re.subn(r"  var ATELIERS = \[\n.*?\n  \];\n", "", s, count=1, flags=re.S); assert n == 1
s, n = re.subn(r"  var PROGRAM = \[\n.*?\n  \];\n", "", s, count=1, flags=re.S); assert n == 1
s, n = re.subn(r"  function initJpo\(\)\{.*?\n  \}\n", lambda mm: """  function initJpo(){
    var cards=[].slice.call(ROOT.querySelectorAll(".jpo-card"));
    cards.forEach(function(card){
      var head=card.querySelector(".jpo-head"); if(!head) return;
      head.addEventListener("click",function(){
        var isOpen=card.classList.contains("open"), top0=head.getBoundingClientRect().top, t0=Date.now();
        cards.forEach(function(c){ if(c!==card){ c.classList.remove("open"); var h=c.querySelector(".jpo-head"); if(h) h.setAttribute("aria-expanded","false"); } });
        card.classList.toggle("open", !isOpen); head.setAttribute("aria-expanded", String(!isOpen));
        (function hold(){ var d=head.getBoundingClientRect().top-top0; if(Math.abs(d)>1) window.scrollTo({top:window.pageYOffset+d, behavior:"instant"}); if(Date.now()-t0<500) requestAnimationFrame(hold); })();
      });
    });
  }
""", s, count=1, flags=re.S); assert n == 1
s = sub1(s, "initProgram(); initJpo(); initReviews(); initBooking(); initAnchors(); initMobileCta(); }",
            "initExpired(); initJpo(); initReviews(); initStagesForm(); initAnchors(); }", "init line")

JS = r'''
  /* ============================================================
     SESSIONS EXPIRÉES — tout élément [data-end="AAAA-MM-JJ"] (stage à la une,
     carte dépliable, case du formulaire) est masqué automatiquement une fois
     la date passée. Supprimez le bloc HTML pour le retirer définitivement.
     ============================================================ */
  function initExpired(){
    var today=new Date(); today.setHours(0,0,0,0);
    ROOT.querySelectorAll("[data-end]").forEach(function(el){
      var d=new Date(el.getAttribute("data-end")+"T23:59:59");
      if(d<today) el.classList.add("is-expired");
    });
  }

  /* ============================================================
     FORMULAIRE STAGES — sélection multiple, récapitulatif, pré-cochage
     depuis les boutons « Je m'inscris au stage », envoi Web3Forms,
     conversion Google Ads (dataLayer / gtag).
     ============================================================ */
  function initStagesForm(){
    var form=document.getElementById("stages-form"), ok=document.getElementById("stages-success"),
        recap=document.getElementById("stages-recap"), successRecap=document.getElementById("stages-success-recap");
    if(!form) return;
    var boxes=[].slice.call(form.querySelectorAll('input[name="stage"]'));
    function available(){ return boxes.filter(function(b){ var row=b.closest("[data-end]"); return !(row&&row.classList.contains("is-expired")); }); }
    var fmtBox=document.getElementById("sc-format");
    var scBox=boxes.filter(function(b){ return b.getAttribute("data-key")==="sc"; })[0];
    function scOn(){ return !!(scBox && scBox.checked && available().indexOf(scBox)>=0); }
    function scFormat(){ var r=form.querySelector('input[name="format_sc"]:checked'); return r?r.value:""; }
    function syncFormat(){
      if(!fmtBox) return;
      if(scOn()){ fmtBox.style.display=""; }
      else { fmtBox.style.display="none"; fmtBox.classList.remove("is-error"); [].slice.call(fmtBox.querySelectorAll("input")).forEach(function(r){ r.checked=false; }); }
    }
    function chosen(){ return available().filter(function(b){return b.checked;}).map(function(b){ var isSc=b.getAttribute("data-key")==="sc"; return {key:b.getAttribute("data-key")||"", name:b.value.replace(/\s*\([^)]*\)\s*$/,""), date:b.getAttribute("data-date")||"", price:b.getAttribute("data-price")||"", format:isSc?scFormat():""}; }); }
    function updateRecap(){
      syncFormat();
      var ch=chosen();
      if(!ch.length){ recap.className="book-recap"; recap.textContent="Aucun stage sélectionné pour l’instant."; return; }
      recap.className="book-recap active";
      recap.innerHTML=ch.length+" stage"+(ch.length>1?"s":"")+" : "+ch.map(function(c){ return "<strong>"+esc(c.name)+"</strong> ("+esc(c.date)+(c.price?" · "+esc(c.price):"")+(c.key==="sc"?" · "+(c.format?esc(c.format):"format à choisir"):"")+")"; }).join(" · ");
    }
    boxes.forEach(function(b){ b.addEventListener("change",updateRecap); });
    if(fmtBox) [].slice.call(fmtBox.querySelectorAll("input")).forEach(function(r){ r.addEventListener("change",function(){ fmtBox.classList.remove("is-error"); updateRecap(); }); });
    updateRecap();

    /* pré-cochage : boutons [data-stage] (sans décocher les autres) + ?stage=sc,b,cam,hiv,hiv2,pri à l'arrivée */
    var tmp=document.createElement("textarea");
    function norm(t){ tmp.innerHTML=t; return tmp.value.replace(/\s+/g," ").trim(); }
    function tick(box, ms){
      if(!box) return;
      box.checked=true; updateRecap();
      var row=box.closest(".stage-pick"); if(row){ row.classList.add("is-prefilled"); setTimeout(function(){ row.classList.remove("is-prefilled"); }, ms||2500); }
    }
    ROOT.querySelectorAll("[data-stage]").forEach(function(btn){
      btn.addEventListener("click",function(){
        var want=norm(btn.getAttribute("data-stage"));
        tick(boxes.filter(function(b){ return norm(b.value)===want; })[0]);
      });
    });
    try{
      var STAGE_NAMES=__STAGE_NAMES__;
      var q=new URLSearchParams(location.search).get("stage");
      if(q){ q.toLowerCase().split(",").forEach(function(key){ var kw=STAGE_NAMES[key.trim()]||""; if(kw) tick(boxes.filter(function(b){ return norm(b.value).indexOf(norm(kw))===0; })[0],4000); }); }
    }catch(e){}


    /* ---- champs obligatoires communs : prénom + nom, et email ou téléphone ---- */
    function checkIdentity(form){
      function el(n){ return form.querySelector('[name="'+n+'"]'); }
      function val(n){ var e=el(n); return e?String(e.value||"").trim():""; }
      var bad=[], msgs=[];
      var miss=[];
      if(!val("prenom")){ bad.push(el("prenom")); miss.push("votre prénom"); }
      if(!val("nom")){ bad.push(el("nom")); miss.push("votre nom"); }
      if(miss.length) msgs.push(miss.join(" et "));
      var email=val("email"), tel=val("telephone");
      if(!email && !tel){ bad.push(el("email"), el("telephone")); msgs.push("un email ou un numéro de téléphone"); }
      else {
        if(email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)){ bad.push(el("email")); msgs.push("un email valide"); }
        if(tel && tel.replace(/\D/g,"").length<9){ bad.push(el("telephone")); msgs.push("un numéro de téléphone valide"); }
      }
      var warn=form.querySelector(".field-warn");
      if(!warn){
        warn=document.createElement("div"); warn.className="field-warn"; warn.style.cssText="font-size:14px;line-height:1.5;color:#14120F;padding:12px 14px;border:1px solid #E0261F;border-radius:12px;background:rgba(224,38,31,.10)"; warn.setAttribute("role","alert");
        var telEl=el("telephone"), row=telEl&&(telEl.closest(".field-2")||telEl.parentNode.parentNode);
        if(row&&row.parentNode) row.parentNode.insertBefore(warn,row.nextSibling); else form.insertBefore(warn,form.firstChild);
      }
      [].slice.call(form.querySelectorAll(".is-invalid")).forEach(function(i){ i.classList.remove("is-invalid"); i.removeAttribute("aria-invalid"); i.style.borderColor="#EEE9DF"; });
      if(!bad.length){ warn.style.display="none"; return true; }
      bad.forEach(function(i){ if(!i) return; i.classList.add("is-invalid"); i.setAttribute("aria-invalid","true"); i.style.borderColor="#E0261F";
        i.addEventListener("input",function h(){ i.classList.remove("is-invalid"); i.removeAttribute("aria-invalid"); i.style.borderColor="#EEE9DF"; i.removeEventListener("input",h); }); });
      warn.textContent="Pour vous recontacter, merci d’indiquer "+msgs.join(", ")+".";
      warn.style.display="";
      warn.scrollIntoView({behavior:"smooth",block:"center"});
      var first=bad.filter(Boolean)[0]; if(first) try{ first.focus({preventScroll:true}); }catch(e){ first.focus(); }
      return false;
    }
    function field(n){ var el=form.querySelector('[name="'+n+'"]'); return el?String(el.value||"").trim():""; }
    function campaign(){
      try{
        var p=new URLSearchParams(location.search), keys=["gclid","gbraid","wbraid","utm_source","utm_medium","utm_campaign","utm_term","utm_content"], out=[];
        keys.forEach(function(k){ if(p.get(k)) out.push(k+"="+p.get(k)); });
        return out.length?out.join(" | "):"";
      }catch(e){ return ""; }
    }
    function track(ch){
      try{
        window.dataLayer=window.dataLayer||[];
        window.dataLayer.push({event:"stage_form_success", stages:ch.map(function(c){return c.name;}), stage_count:ch.length, format_ecriture:scOn()?scFormat():""});
        if(typeof window.gtag==="function"){ window.gtag("event","generate_lead",{event_category:"stages",event_label:ch.map(function(c){return c.name;}).join(" | "),value:ch.length}); }
      }catch(e){}
    }
    function showSuccess(ch){
      if(successRecap){ successRecap.innerHTML="Merci&nbsp;! Nous avons bien reçu votre demande pour "+ch.length+" stage"+(ch.length>1?"s":"")+" : "+ch.map(function(c){return "<strong>"+esc(c.name)+"</strong>"+(c.format?" ("+esc(c.format)+")":"");}).join(", ")+". L’équipe du Method Acting Center vous confirme votre place et les modalités pratiques par email."; }
      form.style.display="none"; ok.style.display=""; ok.scrollIntoView({behavior:"smooth",block:"center"});
      track(ch);
    }
    form.addEventListener("submit",function(e){
      e.preventDefault();
      var ch=chosen();
      if(!ch.length){ recap.className="book-recap warn"; recap.textContent="Cochez au moins un stage avant d’envoyer."; recap.scrollIntoView({behavior:"smooth",block:"center"}); return; }
      if(scOn() && !scFormat()){
        fmtBox.classList.add("is-error");
        recap.className="book-recap warn"; recap.textContent="Pour le stage Scénario, réalisation & direction d’acteurs, indiquez si vous participez en présentiel ou à distance.";
        fmtBox.scrollIntoView({behavior:"smooth",block:"center"}); var r0=fmtBox.querySelector("input"); if(r0) try{ r0.focus({preventScroll:true}); }catch(e){}
        return;
      }
      if(!checkIdentity(form)) return;
      var btn=form.querySelector('button[type="submit"]'), btnLabel=btn?btn.innerHTML:"";
      var name=(field("prenom")+" "+field("nom")).trim()||"sans nom";
      var payload={
        access_key: WEB3FORMS_KEY,
        subject: "Réservation stage — "+name,
        from_name: "Stages · Method Acting Center (landing)",
        "Prénom": field("prenom"), "Nom": field("nom"), "Email": field("email"), "Téléphone": field("telephone")||"—",
        "Stages": ch.map(function(c){ return "• "+c.name+" — "+c.date+(c.price?" — "+c.price:"")+(c.format?" — "+c.format:""); }).join("\n"),
        "Format (stage d'écriture)": scOn()?scFormat():"—",
        "Message": field("message")||"—",
        "Comment nous a connus": field("source")||"—",
        "Campagne": campaign()||"—",
        "Page": location.href,
        botcheck: (function(){ var b=form.querySelector('[name="botcheck"]'); return b?b.checked:false; })()
      };
      if(!WEB3FORMS_KEY){ if(window.console)console.warn("Web3Forms: clé manquante, aucun email envoyé."); showSuccess(ch); return; }
      if(btn){ btn.disabled=true; btn.innerHTML="Envoi en cours…"; }
      fetch("https://api.web3forms.com/submit",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(payload)})
        .then(function(r){return r.json();}).then(function(d){ if(d&&d.success){ showSuccess(ch); } else { throw new Error((d&&d.message)||"echec"); } })
        .catch(function(){ if(btn){ btn.disabled=false; btn.innerHTML=btnLabel; } recap.className="book-recap warn"; recap.textContent="L’envoi a échoué. Vérifiez votre connexion et réessayez dans un instant."; recap.scrollIntoView({behavior:"smooth",block:"center"}); });
    });
  }

  /* in-page anchor smooth scroll */'''
JS = JS.replace("__STAGE_NAMES__", json.dumps({k: v["name"] for k, v in SESSIONS.items()}, ensure_ascii=False))
s = sub1(s, "\n  /* in-page anchor smooth scroll */", JS, "js insert")

# Fonctions JPO devenues inutiles (programme 4 ans, formulaire ateliers, CTA mobile)
for fn in ("initProgram","initBooking","initMobileCta"):
    s, n = re.subn(r"  /\*[^\n]*\*/\n  function "+fn+r"\(\)\{.*?\n  \}\n", "", s, count=1, flags=re.S)
    assert n == 1, fn
assert "function initBooking" not in s and "function initProgram" not in s

# Footer : le lien Portes Ouvertes pointe vers la landing JPO (pas d'ancre locale)
s = sub1(s, '<a href="#jpo">Journ&eacute;es Portes Ouvertes</a>', '<a href="https://www.methodacting.fr/jpo.html">Journ&eacute;es Portes Ouvertes</a>', "footer jpo")

# Images : la source (static/jpo) est déjà en /uploads/ absolu ; blocs Méthode et visuels du hero
assert 'url: "/uploads/' in s and 'url: "uploads/' not in s and "data:image" not in s
s = sub1(s, 'var HERO_KEYS = ["hero_scene"];', 'var HERO_KEYS = ["hero_scene","hero_foret","hero_portrait"];', "hero keys")
s = sub1(s, "    methode_1: { url:", '    hero_foret: { url: "/uploads/tournage-exterieur-foret-acteurs-method-acting-center.jpg", label: "Tournage en extérieur · deux acteurs face caméra" },\n    hero_portrait: { url: "/uploads/portrait-acteur-costume-lumiere-bleue-method-acting-center.jpg", label: "Acteur en costume sous une lumière bleue" },\n    methode_1: { url:', "hero slides")

# Section « Ce n'est pas le talent » : photo de la carte « Reproduire » (cette landing uniquement)
s = sub1(s, 'methode_3: { url: "/uploads/methode-reproduire.jpg"', 'methode_3: { url: "/uploads/etreinte-emotion-scene-a-deux-method-acting-center.jpg"', "methode_3")

# Ancre [id] : marge sous le header fixe (bandeau retiré)
s = s.replace("  #mac-landing [id] { scroll-margin-top:130px; }", "  #mac-landing [id] { scroll-margin-top:96px; }", 1)

_os.makedirs(_os.path.dirname(DST), exist_ok=True)
open(DST, "w", encoding="utf-8").write(s)
assert "data:image" not in s and 'src="uploads/' not in s and 'url: "uploads/' not in s
print("landing écrite :", DST, len(s)//1024, "Ko")
# contrôles
for must in ["Vous voulez devenir", "Commencez par apprendre", "Ce n&rsquo;est pas<br>le talent", "Elle se vit.", "Stage à la une", "Plus de temps pour explorer", "Une Méthode exigeante", "Ils ont tenté", "Retrouvez nos élèves", "À vous de jouer", "Pas encore prêt", "jposr",
             'class="hero-event"', 'id="sc-format"', "Nos stages &middot; Paris 13ᵉ", 'class="mq"', "stage-card--dark"]:
    assert must in s, must
for mustnot in ["Journ&eacute;es Portes Ouvertes</span></h2>", 'id="jpo"', 'id="formation"', 'id="faq"', "booking-form", "Cours d&rsquo;essai gratuit</a>\n      </nav>", "class=\"annce\"",
                "Actors Studio A —", "Autres stages week-end", "Deux jours, <span", "Dépliez une carte", 'data-screen-label="Marquee" style=', "hero-next", "l\\'exp"]:
    assert mustnot not in s, mustnot
print("contrôles ok")
