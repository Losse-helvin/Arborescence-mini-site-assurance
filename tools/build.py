#!/usr/bin/env python3
"""Generate the 111 pages, the shared partials and the audit files.

The tree, menu and form configuration are read from js/data.js (the single
source for URLs). Shared editorial metadata comes from tools/editorial.json;
page-specific P1 content is read from js/content/*.js and rendered into static HTML.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path
from typing import Iterable
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT
DATA_JS = ROOT / "js" / "data.js"
EDITORIAL = ROOT / "tools" / "editorial.json"
CONTENT_DIR = ROOT / "js" / "content"


def load_data() -> dict:
    text = DATA_JS.read_text(encoding="utf-8")
    match = re.search(r"window\.ASSURANCE_DATA\s*=\s*(\{.*\});\s*$", text, re.S)
    if not match:
        raise SystemExit("data.js introuvable ou invalide")
    return json.loads(match.group(1))


def load_editorial() -> dict:
    return json.loads(EDITORIAL.read_text(encoding="utf-8"))


DATA = load_data()
PAGES = DATA["pages"]
BY_ID = {p["id"]: p for p in PAGES}
BY_URL = {p["url"]: p for p in PAGES}
EDIT = load_editorial()

CONTENT_NODE_LOADER = r"""
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const context = { window: {} };
const records = [];
for (const filename of process.argv.slice(1)) {
  const before = Object.keys(context.window.ASSURANCE_CONTENT || {}).length;
  vm.runInNewContext(fs.readFileSync(filename, "utf8"), context, { filename });
  const entries = Object.entries(context.window.ASSURANCE_CONTENT || {});
  if (entries.length !== before + 1) {
    throw new Error(`Each content file must register exactly one page: ${filename}`);
  }
  const [id, content] = entries[entries.length - 1];
  records.push({ filename: path.basename(filename, ".js"), id, content });
}
process.stdout.write(JSON.stringify(records));
"""


def load_page_content() -> dict[str, dict]:
    files = sorted(CONTENT_DIR.glob("*.js"))
    if not files:
        return {}
    node = shutil.which("node")
    if not node:
        raise SystemExit("Node.js est requis pour lire les contenus de js/content/*.js")
    result = subprocess.run(
        [node, "-e", CONTENT_NODE_LOADER, *[str(path) for path in files]],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        detail = result.stderr.strip() or "contenu JavaScript invalide"
        raise SystemExit(f"Chargement des contenus éditoriaux impossible : {detail}")
    try:
        records = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise SystemExit(f"Sortie du chargeur de contenu invalide : {error}") from error
    content_by_id = {}
    for record in records:
        content = record.get("content")
        page_id = record.get("id")
        if not isinstance(content, dict) or not isinstance(page_id, str):
            raise SystemExit(f"Contenu éditorial invalide dans {record.get('filename', 'fichier inconnu')}")
        if record.get("filename") != content.get("slug"):
            raise SystemExit(f"Le nom du fichier et le slug diffèrent pour {page_id}")
        if page_id in content_by_id:
            raise SystemExit(f"Contenu éditorial dupliqué pour {page_id}")
        content_by_id[page_id] = content
    return content_by_id


CONTENT_BY_ID = load_page_content()

WORD_RE = re.compile(r"[^\W_]+(?:[’'-][^\W_]+)*", re.UNICODE)
CONTENT_META_KEYS = {"pageId", "slug", "route", "url"}
OFFICIAL_SOURCE_PREFIXES = (
    "https://www.economie.gouv.fr/",
    "https://entreprendre.service-public.gouv.fr/",
    "https://www.service-public.gouv.fr/",
    "https://www.legifrance.gouv.fr/",
)


def _editorial_values(value: object, key: str = "") -> list[str]:
    if isinstance(value, str):
        return [] if key in CONTENT_META_KEYS else [value]
    if isinstance(value, list):
        return [item for child in value for item in _editorial_values(child)]
    if isinstance(value, dict):
        return [item for child_key, child in value.items() for item in _editorial_values(child, child_key)]
    return []


def editorial_word_count(content: dict) -> int:
    return len(WORD_RE.findall(" ".join(_editorial_values(content))))


def validate_page_content() -> None:
    errors = []
    seen_paragraphs: dict[str, str] = {}
    required = {"h1", "accroche", "introduction", "risques", "comparaison", "obligations", "casPratique", "faq", "liensInternes"}
    for page_id, content in CONTENT_BY_ID.items():
        page = BY_ID.get(page_id)
        if not page:
            errors.append(f"Page éditoriale inconnue : {page_id}")
            continue
        if content.get("pageId") != page_id or content.get("route") != page["url"]:
            errors.append(f"Identifiant ou URL éditoriale incohérent : {page_id}")
        missing = required - content.keys()
        if missing:
            errors.append(f"Sections manquantes pour {page_id} : {', '.join(sorted(missing))}")
            continue
        if not all(isinstance(content.get(key), str) and content[key].strip() for key in ("h1", "accroche")):
            errors.append(f"H1 ou accroche vide : {page_id}")
        if not isinstance(content["introduction"], list) or not content["introduction"]:
            errors.append(f"Introduction absente : {page_id}")
            continue
        risks = content["risques"]
        faq = content["faq"]
        links = content["liensInternes"]
        comparison = content["comparaison"]
        obligations = content["obligations"]
        example = content["casPratique"]
        if not isinstance(risks, list) or not 3 <= len(risks) <= 5:
            errors.append(f"Nombre de risques invalide : {page_id}")
        if not isinstance(faq, list) or not 4 <= len(faq) <= 6:
            errors.append(f"Nombre de FAQ invalide : {page_id}")
        if not isinstance(links, list) or not 3 <= len(links) <= 5:
            errors.append(f"Nombre de liens internes invalide : {page_id}")
        else:
            for link in links:
                if not isinstance(link, dict) or link.get("url") not in BY_URL:
                    errors.append(f"Lien interne hors colonne E : {page_id} -> {link.get('url') if isinstance(link, dict) else link}")
        if not isinstance(comparison, dict) or len(comparison.get("colonnes", [])) != 3 or not comparison.get("lignes"):
            errors.append(f"Tableau comparatif invalide : {page_id}")
        if not isinstance(obligations, dict) or not obligations.get("obligatoire") or not obligations.get("recommande"):
            errors.append(f"Bloc obligatoire/recommandé incomplet : {page_id}")
        else:
            sources = obligations.get("sources", [])
            if not sources or not any(
                isinstance(source, dict) and any(source.get("url", "").startswith(prefix) for prefix in OFFICIAL_SOURCE_PREFIXES)
                for source in sources
            ):
                errors.append(f"Source officielle absente : {page_id}")
        if not isinstance(example, dict) or example.get("etiquette") != "Exemple illustratif" or not example.get("texte"):
            errors.append(f"Exemple illustratif incomplet : {page_id}")
        words = editorial_word_count(content)
        if not 600 <= words <= 900:
            errors.append(f"Volume hors limites pour {page_id} : {words} mots (attendu : 600–900)")

        paragraphs = []
        paragraphs.extend(content["introduction"])
        if isinstance(risks, list):
            paragraphs.extend(item.get("detail", "") for item in risks if isinstance(item, dict))
        if isinstance(comparison, dict):
            paragraphs.extend([comparison.get("introduction", ""), comparison.get("note", "")])
        if isinstance(obligations, dict):
            paragraphs.extend([obligations.get("obligatoire", ""), obligations.get("recommande", "")])
        if isinstance(example, dict):
            paragraphs.append(example.get("texte", ""))
        if isinstance(faq, list):
            paragraphs.extend(item.get("reponse", "") for item in faq if isinstance(item, dict))
        for paragraph in paragraphs:
            normalized = unicodedata.normalize("NFC", re.sub(r"\s+", " ", paragraph)).strip().casefold()
            if not normalized:
                continue
            if normalized in seen_paragraphs:
                errors.append(f"Paragraphe partagé entre {seen_paragraphs[normalized]} et {page_id}")
            else:
                seen_paragraphs[normalized] = page_id
    if errors:
        raise SystemExit("Validation des contenus éditoriaux échouée :\n - " + "\n - ".join(errors))


validate_page_content()


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def attr(value: object) -> str:
    return html.escape(str(value), quote=True)


def page_url(pid: str) -> str:
    return BY_ID[pid]["url"]


def asset_url(page: dict, path: str) -> str:
    """Return an asset path that works on a server and from a local file copy."""
    route = page["url"].strip("/")
    depth = len(route.split("/")) if route else 0
    return "../" * depth + path.lstrip("/")


def internal_link(pid: str, label: str | None = None, cls: str = "") -> str:
    page = BY_ID[pid]
    text = esc(label if label is not None else page["l4"] or page["l3"] or page["l2"] or page["l1"])
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{page["url"]}">{text}</a>'


def external_link(url: str, label: str, cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{attr(url)}">{esc(label)}</a>'


def anchor(target_id: str, label: str, cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="#{target_id}">{esc(label)}</a>'


# ---------------------------------------------------------------------------
# Signature highlighter
# ---------------------------------------------------------------------------
HL_SVG = (
    '<svg class="hl__ink" viewBox="0 0 200 44" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<path d="M3 31 C 22 20, 40 34, 66 24 S 111 12, 145 22 S 184 31, 197 21 L 199 39 '
    'C 178 45, 151 38, 127 42 S 77 36, 51 44 S 19 40, 3 42 Z" fill="#F7D827"/>'
    '<path d="M8 27 C 33 18, 52 31, 86 22 S 132 14, 166 22 S 188 26, 196 24" '
    'fill="none" stroke="#12110E" stroke-opacity=".16" stroke-width="1.4"/>'
    '</svg>'
)


def hl(keyword: str) -> str:
    return f'<span class="hl">{HL_SVG}<span>{esc(keyword)}</span></span>'


def h1_html(text: str) -> str:
    parts = re.split(r"\{\{m:(.*?)\}\}", text)
    out = []
    for i, part in enumerate(parts):
        if not part:
            continue
        if i % 2 == 1:
            out.append(hl(part))
        else:
            out.append(esc(part))
    if not any("class=\"hl\"" in p for p in out):
        # Safety net: highlight the first meaningful phrase.
        words = text.split()
        if len(words) > 3:
            out = [esc(" ".join(words[:2]) + " "), hl(" ".join(words[2:4]))]
            if len(words) > 4:
                out.append(esc(" " + " ".join(words[4:])))
        else:
            out = [hl(text)]
    return "".join(out)


# ---------------------------------------------------------------------------
# Shared partials
# ---------------------------------------------------------------------------
def topbar() -> str:
    return (
        '<div class="topbar">'
        '<div class="wrap topbar__inner">'
        '<span class="topbar__note">Mise en relation avec des assureurs partenaires</span>'
        f'{internal_link("informations-fonctionnement", "Comprendre le fonctionnement", "topbar__link")}'
        '</div></div>'
    )


def header(page: dict) -> str:
    nav = "".join(
        f'<button class="nav-link" type="button" data-menu-trigger data-menu-section="{attr(item["id"])}" aria-expanded="false" aria-controls="mega-menu">{esc(item["label"])}</button>'
        for item in DATA.get("topNav", [])
    )
    return (
        '<header class="site-header">'
        '<div class="wrap header__inner">'
        f'<a class="brand" href="{page_url("accueil")}" aria-label="Comparateur Pro — accueil">'
        f'<img src="{asset_url(page, "/img/logo-comparateur-pro.png")}" alt="Comparateur Pro" width="168" height="36">'
        '<span class="brand__sub">Cahier de comparaison · assurances pro</span>'
        '</a>'
        f'<nav class="primary" aria-label="Navigation principale">{nav}</nav>'
        '<button class="menu-toggle" type="button" data-menu-trigger aria-expanded="false" aria-controls="mega-menu">'
        '<span class="menu-toggle__bars" aria-hidden="true"><span></span><span></span></span>Menu</button>'
        f'{internal_link("contact-devis", "Demander des devis", "header__cta")}'
        '</div></header>'
    )

def _menu_item(node: dict) -> str:
    page = BY_ID[node["id"]]
    label = esc(node["label"])
    is_lp = page["kind"] in ("offre", "lp", "categorie", "intention")
    tag = '<span class="mega__tag">LP</span>' if is_lp else ""
    children = node.get("children", [])
    child_html = ""
    if children:
        child_html = '<ul class="mega__tree">' + "".join(_menu_item(child) for child in children) + '</ul>'
    return (
        f'<li class="mega__node mega__node--{int(page["depth"])}">'
        f'<a class="mega__item" href="{attr(page["url"])}">{label}{tag}</a>{child_html}</li>'
    )


def mega_menu() -> str:
    roots = DATA["menu"]
    root_tabs = "".join(
        f'<button class="mega__root-button" type="button" data-menu-select="{attr(root["id"])}" aria-pressed="false">{esc(root["label"])}</button>'
        for root in roots
    )
    panels = []
    for index, root in enumerate(roots, 1):
        children = "".join(_menu_item(item) for item in root.get("children", []))
        panels.append(
            f'<section class="mega__col" id="mega-col-{index}" data-menu-panel="{attr(root["id"])}" aria-labelledby="mega-heading-{index}">'
            f'<h3 id="mega-heading-{index}">{internal_link(root["id"], root["label"])}</h3>'
            f'<ul class="mega__tree">{children}</ul></section>'
        )
    direct_pages = "".join(
        internal_link(item["id"], item["label"], "mega__quick-link")
        for item in DATA.get("direct", [])
    )
    sea_pages = "".join(
        external_link(item["url"], "LP · " + item["label"], "mega__quick-link mega__quick-link--sea")
        for item in DATA.get("seaLPs", [])
    )
    return (
        '<div class="mega" id="mega-menu" hidden>'
        '<div class="wrap mega__inner">'
        '<div class="mega__direct">'
        '<span class="mega__direct-label">Accès direct</span>'
        f'{direct_pages}{sea_pages}'
        '<button class="mega__close" id="mega-close" type="button">Fermer</button>'
        '</div>'
        f'<nav class="mega__root-nav" aria-label="Choisir une rubrique">{root_tabs}</nav>'
        f'<div class="mega__cols">{"".join(panels)}</div>'
        '</div></div>'
    )

def breadcrumb(page: dict) -> str:
    if page["kind"] == "accueil":
        return ""
    chain = []
    parent_id = page.get("parentId")
    seen = set()
    while parent_id and parent_id in BY_ID and parent_id not in seen:
        seen.add(parent_id)
        parent = BY_ID[parent_id]
        chain.append(parent)
        parent_id = parent.get("parentId")
    chain.reverse()
    parts = [internal_link("accueil", "Accueil")]
    for ancestor in chain:
        label = ancestor.get(f'l{ancestor["depth"]}') or ancestor["l4"] or ancestor["l3"] or ancestor["l2"] or ancestor["l1"]
        parts.append(internal_link(ancestor["id"], label))
    current = page.get(f'l{page["depth"]}') or page["l4"] or page["l3"] or page["l2"] or page["l1"]
    parts.append(f'<span class="breadcrumb__current">{esc(current)}</span>')
    return '<nav class="breadcrumb" aria-label="Fil d\'Ariane">' + '<span class="breadcrumb__sep">/</span>'.join(parts) + '</nav>'

def arguments() -> str:
    items = [
        ("Le périmètre d'abord", "Activité, effectif, site : ces trois éléments donnent une première forme au besoin."),
        ("Le risque nommé", "Une garantie se décrit par la situation à couvrir, pas par une étiquette générique."),
        ("Une demande commune", "Le même ensemble d'informations peut servir à l'échange avec les assureurs partenaires."),
    ]
    body = "".join(
        f'<div class="argument"><span class="argument__n">0{i}</span><div><h3>{esc(t)}</h3><p>{esc(p)}</p></div></div>'
        for i, (t, p) in enumerate(items, 1)
    )
    return f'<div class="arguments" aria-label="Trois arguments de comparaison">{body}</div>'


def lead_form(page: dict) -> str:
    needs = ''.join(
        f'<option value="{attr(item["value"])}"{ " selected" if page.get("need") != "autre" and item["value"] == page["need"] else ""}>{esc(item["label"])}</option>'
        for item in DATA["forms"]["besoins"]
    )
    effectifs = ''.join(f'<option value="{attr(value)}">{esc(value)}</option>' for value in DATA["forms"]["effectifs"])
    local = ""
    if page.get("local") or page["url"].rstrip("/").endswith("/locaux-professionnels"):
        local = (
            '<div class="field field--full">'
            '<label for="localType">Type de local <span class="field__optional">(si concerné)</span></label>'
            '<select id="localType" name="localType"><option value="">Sélectionner un type de local</option>'
            + ''.join(
                f'<option value="{attr(value)}"{ " selected" if value == page.get("local") else ""}>{esc(value)}</option>'
                for value in DATA["forms"]["locaux"]
            )
            + '</select><span class="field__error" aria-live="polite"></span></div>'
        )
    return (
        '<section class="lead-form-shell" id="demande" aria-labelledby="demande-title">'
        '<form class="lead-form" data-lead-form data-journey="lead" data-stage="qualify" novalidate>'
        '<div class="lead-form__head">'
        '<span id="demande-title">Fiche de demande · 1/2</span>'
        '<span class="stamp">À compléter</span>'
        '</div>'
        '<div class="lead-form__body">'
        '<p class="lead-form__intro">Activité, effectif, besoin : trois repères pour qualifier la demande avant l\'échange avec les assureurs partenaires.</p>'
        '<div class="form-grid lead-form__qualify">'
        '<div class="field field--full"><label for="activite">Activité</label>'
        '<input id="activite" name="activite" type="text" autocomplete="organization" placeholder="Ex. : cabinet de conseil, boutique, atelier" required aria-describedby="activite-help activite-error">'
        '<span class="form-hint" id="activite-help">Précisez le métier ou le type d\'activité.</span><span class="field__error" id="activite-error" aria-live="polite"></span></div>'
        '<div class="field"><label for="effectif">Effectif</label>'
        f'<select id="effectif" name="effectif" required><option value="">Choisir</option>{effectifs}</select><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="besoin">Besoin principal</label>'
        f'<select id="besoin" name="besoin" required><option value="">Choisir un besoin</option>{needs}</select><span class="field__error" aria-live="polite"></span></div>'
        '</div>'
        '<div class="lead-form__contact" data-contact-step hidden>'
        '<div class="lead-form__contact-head"><span>Étape 2/2 · coordonnées</span><span>Transmission avec votre accord</span></div>'
        '<div class="form-grid">'
        '<div class="field field--full"><label for="nom">Nom</label><input id="nom" name="nom" type="text" autocomplete="name" required><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email" inputmode="email" required><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="telephone">Téléphone <span class="field__optional">(facultatif)</span></label><input id="telephone" name="telephone" type="tel" autocomplete="tel" inputmode="tel"><span class="field__error" aria-live="polite"></span></div>'
        f'{local}'
        '<div class="consent"><input id="consent" name="consent" type="checkbox" required>'
        '<label for="consent">J\'accepte que Comparateur Pro transmette ma demande aux assureurs partenaires afin qu\'ils puissent me recontacter. '
        f'{internal_link("informations-confidentialite", "En savoir plus sur les données collectées")}.</label></div>'
        '</div></div>'
        '<div class="form-error" role="alert" aria-live="assertive" hidden></div>'
        '<button class="btn btn--submit" type="submit" data-label="' + attr(page["cta"]) + '">'
        f'{esc(page["cta"])}<svg class="btn__arrow" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3 8h9M8.5 3.5 13 8l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
        '</button>'
        '<p class="form-note">Aucun envoi réseau n\'est effectué dans cette maquette.</p>'
        '<div class="form-status" id="lead-status" role="status" aria-live="polite" hidden></div>'
        '</div></form></section>'
    )

def lp_block(page: dict) -> str:
    return (
        '<section class="lp-link" aria-labelledby="lp-title">'
        '<div class="lp-link__head">'
        '<div><span class="lp-link__label">LP SEA existante · lien direct</span>'
        f'<h2 class="lp-link__title" id="lp-title">{esc(page["l4"] or page["l3"] or page["l2"] or page["l1"])}</h2></div>'
        '<span class="stamp stamp--yellow">Demande existante</span>'
        '</div>'
        '<p>Ce parcours de demande est déjà en ligne. Il est accessible directement, sans redirection ni modification de son adresse.</p>'
        f'{external_link(page["lp"], page["cta"], "btn btn--yellow")}'
        '</section>'
    )


def hero(page: dict) -> str:
    special_diagnostic = page["id"] == "contact-diagnostic-assurances"
    form = ""
    if page.get("lp"):
        form = lp_block(page)
    elif page["kind"] not in ("information", "service") and not special_diagnostic:
        form = lead_form(page)
    cls = "hero hero--single" if not form else "hero"
    kicker = {
        "accueil": "Cahier de comparaison · accueil",
        "rubrique": f'{page["l1"]} · rubrique',
        "univers": f'{page["l1"]} · univers',
        "categorie": f'{page["l1"]} · catégorie',
        "offre": f'{page["l1"]} · offre',
        "lp": f'{page["l1"]} · parcours de demande',
        "secteur": f'{page["l1"]} · secteur',
        "metier": f'{page["l1"]} · métier',
        "profil": f'{page["l1"]} · profil',
        "intention": f'{page["l1"]} · intention',
        "guide": f'{page["l1"]} · guide',
        "conversion": "Devis et mise en relation",
        "service": "Aide",
        "information": "Informations",
    }.get(page["kind"], page["l1"])
    page_content = CONTENT_BY_ID.get(page["id"], {})
    custom_h1 = page_content.get("h1") or EDIT[page["id"]]["h1"]
    custom_lede = page_content.get("accroche") or EDIT[page["id"]]["lede"]
    show_args = not page_content and page["kind"] in ("accueil", "rubrique", "univers", "categorie", "offre", "lp", "secteur", "metier", "profil", "intention", "conversion")
    aside = f'<div class="hero__form-wrap">{form}</div>' if form else ""
    return (
        f'<section class="{cls}" aria-labelledby="page-title">'
        f'<div class="wrap hero__grid"><div class="hero__copy">'
        f'<p class="hero__eyebrow">{esc(kicker)}</p>'
        f'<h1 id="page-title">{h1_html(custom_h1)}</h1>'
        f'<p class="hero__lede">{esc(custom_lede)}</p>'
        f'{arguments() if show_args else ""}'
        f'</div>{aside}</div></section>'
    )

def section(num: int, kicker: str, h2: str, body: str, cls: str = "") -> str:
    c = f" {cls}" if cls else ""
    return (
        f'<section class="section{c}" aria-labelledby="s{num}">'
        '<div class="wrap">'
        f'<div class="section-head"><span class="section-num">{num:02d}</span>'
        f'<div><p class="section-kicker">{esc(kicker)}</p><h2 id="s{num}">{esc(h2)}</h2></div></div>'
        f'{body}</div></section>'
    )

def table(headers: Iterable[str], rows: Iterable[str], caption: str = "", cls: str = "") -> str:
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = "".join(f"<tr>{row}</tr>" for row in rows)
    cap = f"<caption>{esc(caption)}</caption>" if caption else ""
    return (
        f'<div class="table-wrap {attr(cls)}"><table>{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
        '<p class="table-hint">Faire défiler horizontalement pour lire le tableau →</p>'
    )

def index_list(items: Iterable[dict], start: int = 1) -> str:
    rows = []
    for i, item in enumerate(items, start):
        meta = item.get("meta", "")
        p1 = item.get("p1")
        meta_html = f'<span class="index-item__meta{" index-item__meta--p1" if p1 else ""}">{esc(meta)}</span>' if meta else ""
        rows.append(
            f'<li class="index-item"><span class="index-item__n">{i:02d}</span>'
            f'<a class="index-item__title" href="{attr(item["url"])}">{esc(item["title"])}</a>{meta_html}</li>'
        )
    return f'<ul class="index-list">{"".join(rows)}</ul>'

def checklist(items: Iterable[tuple[str, str]]) -> str:
    rows = "".join(
        f'<li><span class="box" aria-hidden="true"></span><div><strong>{esc(t)}</strong><span>{esc(d)}</span></div></li>'
        for t, d in items
    )
    return f'<ul class="checklist">{rows}</ul>'


def deflist(items: Iterable[tuple[str, str]]) -> str:
    rows = "".join(f"<dt>{esc(t)}</dt><dd>{esc(d)}</dd>" for t, d in items)
    return f'<dl class="deflist">{rows}</dl>'


def related(page: dict, limit: int = 3) -> str:
    parent_id = page.get("parentId")
    siblings = [p for p in PAGES if p.get("parentId") == parent_id and p["id"] != page["id"]]
    children = [p for p in PAGES if p.get("parentId") == page["id"]]
    candidates = children if page["kind"] in ("rubrique", "univers", "secteur", "categorie", "metier") else siblings
    if not candidates:
        candidates = children or siblings
    picked = candidates[:limit]
    if not picked:
        return ""
    items = "".join(
        f'<div class="related__item"><span class="related__n">{i:02d}</span>'
        f'<a class="related__title" href="{attr(p["url"])}">{esc(display_label(p))}</a></div>'
        for i, p in enumerate(picked, 1)
    )
    return f'<div class="related" aria-label="Pages voisines">{items}</div>'

def closing(page: dict) -> str:
    if page["kind"] in ("information", "service"):
        return (
            '<section class="closing"><div class="wrap closing__grid"><div>'
            '<p class="section-kicker">Une question ?</p><h2>Un échange pour clarifier le cadre.</h2>'
            '<p>Une question sur le service, le suivi ou le fonctionnement peut être adressée à Comparateur Pro.</p>'
            f'</div><div>{internal_link("assistance-nous-contacter", "Nous contacter", "btn btn--yellow")}'
            '<p class="closing__note">Mise en relation · pas de souscription directe</p></div></div></section>'
        )
    if page.get("lp"):
        cta = external_link(page["lp"], page["cta"], "btn btn--yellow")
    else:
        target = "#diagnostic-form" if page["id"] == "contact-diagnostic-assurances" else "#demande"
        cta = f'<a class="btn btn--yellow" href="{attr(target)}">{esc(page["cta"])}</a>'
    return (
        '<section class="closing"><div class="wrap closing__grid"><div>'
        '<p class="section-kicker">Votre demande</p><h2>Le bon point de départ, c\'est votre situation.</h2>'
        '<p>Activité, effectif et besoin principal : trois repères pour préparer un échange avec les assureurs partenaires.</p>'
        f'</div><div>{cta}'
        '<p class="closing__note">Formulaire simulé · aucune souscription</p></div></div></section>'
    )



# ---------------------------------------------------------------------------
# Page-family editorial notes; page-specific source objectives remain in the
# workbook-derived editorial JSON.
# ---------------------------------------------------------------------------
SECTOR_RISKS: dict[str, list[tuple[str, str]]] = {}
SECTOR_LINKS: dict[str, list[str]] = {}
METIER_SCENARIOS: dict[str, list[str]] = {}
METIER_LINKS: dict[str, list[str]] = {}
PROFIL_ROWS: dict[str, list[tuple[str, str]]] = {}
INTENTION_CONTEXT = {
    "besoins-changer-assurance-professionnelle": "Décrivez le contrat en place, la raison du changement et la date à prendre en compte.",
    "besoins-renouvellement-assurance-professionnelle": "La date d’échéance et les évolutions de l’activité donnent le cadre de la demande.",
    "besoins-assurance-apres-resiliation": "Présentez la situation actuelle et les éléments qui ont changé, sans présumer de l’acceptation d’une nouvelle demande.",
    "besoins-assurance-multi-etablissements": "Chaque site peut avoir un usage différent : rassemblez les adresses et les activités concernées.",
}
INTENTION_QUESTIONS = {
    "besoins-changer-assurance-professionnelle": [
        ("Motif", "Nommer ce qui conduit à revoir le contrat."),
        ("Garanties à maintenir", "Signaler les garanties qui doivent rester présentes."),
        ("Échéance", "Préciser la date utile au changement."),
    ],
    "besoins-renouvellement-assurance-professionnelle": [
        ("Date", "Indiquer l’échéance du contrat."),
        ("Évolution", "Signaler les changements d’activité, de locaux ou d’effectif."),
        ("Périmètre", "Distinguer ce qui doit être conservé de ce qui est à revoir."),
    ],
    "besoins-assurance-apres-resiliation": [
        ("Contexte", "Décrire la situation et la raison connue de la résiliation."),
        ("Besoin actuel", "Nommer les garanties ou les sites concernés."),
        ("Date", "Préciser toute échéance liée à l’activité."),
    ],
    "besoins-assurance-multi-etablissements": [
        ("Sites", "Indiquer le nombre et le type de sites concernés."),
        ("Activités", "Décrire l’usage de chaque établissement."),
        ("Organisation", "Préciser si les demandes doivent être examinées ensemble."),
    ],
}
INTENTION_CONTENT = {
    "besoins-changer-assurance-professionnelle": "Contrat actuel, motif de changement et échéance : ces repères structurent la demande.",
    "besoins-renouvellement-assurance-professionnelle": "Échéance, garanties à conserver et évolutions récentes sont à préciser avant l’échange.",
    "besoins-assurance-apres-resiliation": "La demande reste factuelle : contexte, activité en cours et date à prendre en compte.",
    "besoins-assurance-multi-etablissements": "Rassemblez les sites, leurs usages et les besoins à examiner.",
}
GUIDE_CONTENT: dict[str, list[tuple[str, str]]] = {}
GUIDE_NOTES: dict[str, tuple[str, str]] = {}
GUIDE_LINKS: dict[str, list[str]] = {}


# ---------------------------------------------------------------------------
# Page composition
# ---------------------------------------------------------------------------
def display_label(page: dict) -> str:
    return page.get(f'l{page["depth"]}') or page.get("l4") or page.get("l3") or page.get("l2") or page.get("l1") or ""


def children_of(page: dict) -> list[dict]:
    return [candidate for candidate in PAGES if candidate.get("parentId") == page["id"]]


def link_items(pages: Iterable[dict]) -> list[dict]:
    kind_names = {
        "rubrique": "Rubrique", "univers": "Univers", "categorie": "Catégorie",
        "offre": "Fiche", "lp": "Parcours", "secteur": "Secteur", "metier": "Métier",
        "profil": "Profil", "intention": "Situation", "guide": "Guide",
        "conversion": "Parcours", "service": "Service", "information": "Information",
    }
    return [
        {"title": display_label(item), "url": item["url"], "meta": kind_names.get(item["kind"], "Page")}
        for item in pages
    ]


def table_row(label: str, detail: str) -> str:
    return f'<th scope="row">{esc(label)}</th><td>{esc(detail)}</td>'


def shortcut_anchor(item: dict, cls: str = "") -> str:
    if item.get("lp"):
        return external_link(item["lp"], item["label"], cls)
    return internal_link(item["id"], item["label"], cls)


def shortcuts_html(items: Iterable[dict] | None = None, limit: int | None = None) -> str:
    shortcuts = list(items if items is not None else DATA.get("shortcuts", []))
    if limit is not None:
        shortcuts = shortcuts[:limit]
    rows = []
    for i, item in enumerate(shortcuts, 1):
        link = shortcut_anchor(item, "index-item__title")
        rows.append(
            f'<li class="index-item"><span class="index-item__n">{i:02d}</span>{link}'
            '<span class="index-item__meta">Accès direct</span></li>'
        )
    return f'<ul class="index-list shortcut-list">{"".join(rows)}</ul>'


def sea_links(items: Iterable[dict] | None = None, limit: int | None = None) -> str:
    links = list(items if items is not None else DATA.get("seaLPs", []))
    if limit is not None:
        links = links[:limit]
    if not links:
        return ""
    rows = []
    for i, item in enumerate(links, 1):
        rows.append(
            f'<li class="index-item"><span class="index-item__n">{i:02d}</span>'
            f'{external_link(item["url"], item["label"], "index-item__title")}'
            '<span class="index-item__meta">Lien direct</span></li>'
        )
    return f'<ul class="index-list sea-link-list">{"".join(rows)}</ul>'


def local_highlights(page: dict) -> list[tuple[str, str]]:
    """Human-readable, page-specific rows for the shared local-risk family."""
    local = page.get("local") or display_label(page)
    if local == "Local commercial":
        return [
            ("Bâtiment", "Décrire le local, son usage et les caractéristiques à prendre en compte."),
            ("Vitrine", "Préciser la présence d'une vitrine et le contexte du point de vente."),
            ("Incendie, vol, marchandises", "Nommer les risques et les biens concernés ; les garanties varient selon les offres."),
        ]
    if "Entrepôt" in local:
        return [
            ("Bâtiment", "Décrire l'usage du bâtiment et son activité logistique."),
            ("Stocks", "Préciser les marchandises concernées et leur organisation dans le site."),
            ("Incendie et risques associés", "Comparer les garanties, exclusions et limites indiquées dans les offres."),
        ]
    if "Usine" in local or "industriel" in local.lower():
        return [
            ("Site de production", "Décrire les bâtiments, les procédés et l'environnement du site."),
            ("Équipements", "Nommer les machines et installations concernées par la demande."),
            ("Arrêt d'activité", "Demander si les offres couvrent les conséquences d'une interruption."),
        ]
    if "Bureaux" in local:
        return [
            ("Usage du lieu", "Préciser s'il s'agit d'un cabinet, d'une agence ou d'un espace partagé."),
            ("Équipements", "Lister le mobilier et le matériel informatique à prendre en compte."),
            ("Dégâts des eaux", "Vérifier les garanties, exclusions et limites indiquées dans chaque offre."),
        ]
    if "PNO" in local:
        return [
            ("Rôle du propriétaire", "Préciser que le local n'est pas occupé par son propriétaire."),
            ("Usage du local", "Décrire le type de bien et son usage par l'occupant."),
            ("Périmètre", "Les conditions d'acceptation sont à confirmer auprès des partenaires."),
        ]
    return [
        ("Le lieu", "Décrire le site et son usage professionnel."),
        ("Les biens", "Préciser les biens ou équipements concernés."),
        ("Les garanties", "Comparer les garanties et leurs limites selon les offres."),
    ]


def feature_list(page: dict, full: bool = True) -> list[tuple[str, str]]:
    pid = page["id"]
    limit = 3 if full else 2
    if pid in METIER_SCENARIOS:
        return [(f"Situation {i}", text) for i, text in enumerate(METIER_SCENARIOS[pid][:limit], 1)]
    if pid in SECTOR_RISKS:
        return SECTOR_RISKS[pid][:limit]
    if pid in PROFIL_ROWS:
        return PROFIL_ROWS[pid][:limit]
    if pid in INTENTION_QUESTIONS:
        return INTENTION_QUESTIONS[pid][:limit]
    if pid in GUIDE_CONTENT:
        return GUIDE_CONTENT[pid][:4 if full else 2]
    if page.get("local") or page["url"].rstrip("/").endswith("/locaux-professionnels"):
        return local_highlights(page)[:limit]
    label = display_label(page)
    objective = EDIT[pid].get("objective", "").strip()
    subject = objective or EDIT[pid]["lede"]
    first = ("Le sujet à décrire", subject)
    more = [
        ("Le périmètre", "Préciser les lieux, les biens ou les personnes concernés par la demande."),
        ("Les conditions", "Lire les garanties, exclusions, franchises et plafonds de chaque proposition."),
    ]
    if page["kind"] == "metier":
        more = [
            ("Les interventions", f"Indiquer où s’exerce le métier de {label.lower()} et dans quelles situations."),
            ("L’organisation", "Préciser les lieux, les personnes et les équipements concernés."),
        ]
    elif page["kind"] == "secteur":
        more = [
            ("Les lieux", "Nommer les sites, locaux ou déplacements liés à l’activité."),
            ("Les opérations", "Décrire les gestes, équipements et intervenants concernés."),
        ]
    elif page["kind"] == "profil":
        more = [
            ("L’effectif", "Indiquer la taille de l’équipe et son organisation."),
            ("Le statut", "Préciser le statut de l’entreprise ou du dirigeant."),
        ]
    return [first] + more[:limit - 1]


def fill_comparison() -> str:
    steps = [
        ("activity", "L'activité", "Ce qui est exercé, vendu, fabriqué ou conseillé."),
        ("places", "Les lieux", "Le local, le chantier, les sites ou les déplacements concernés."),
        ("need", "Le besoin", "La responsabilité, les biens, la mobilité ou la protection sociale."),
    ]
    step_html = "".join(
        f'<article class="fill__step" data-fill="{key}"><span class="fill__step__n">0{i}</span>'
        f'<div><h3>{esc(title)}</h3><p>{esc(copy)}</p></div></article>'
        for i, (key, title, copy) in enumerate(steps, 1)
    )
    rows = "".join(
        f'<div class="fill__row" data-row="{key}"><div class="fill__row__top">'
        f'<span class="fill__row__label">{esc(title)}</span><span class="fill__row__value">À préciser</span>'
        f'</div><span class="fill__row__bar" aria-hidden="true"></span></div>'
        for key, title, _ in steps
    )
    return (
        '<div class="fill__grid"><div class="fill__steps">' + step_html + '</div>'
        '<div class="fill__panel" aria-label="Fiche comparative en cours de préparation">'
        '<div class="fill__panel-head"><span>Fiche de comparaison</span><span class="stamp stamp--yellow">À cadrer</span></div>'
        + rows + '<p class="fill__stamp">Le besoin est posé</p></div></div>'
    )


def rubric_body(page: dict) -> str:
    children = children_of(page)
    if page["id"] == "assurances":
        rows = [
            table_row("Activité professionnelle", "Responsabilité, biens, véhicules, chantier et risques numériques."),
            table_row("Protection sociale", "Distinguer l'individuel du collectif selon le statut et l'organisation."),
            table_row("Épargne et retraite", "Un parcours distinct, à préciser selon la situation du dirigeant ou de l'entreprise."),
        ]
        first = section(1, "Repères de navigation", "Par famille, puis par situation", index_list(link_items(children)))
        second = section(2, "Cahier de comparaison", "Trois entrées, trois questions", table(["Famille", "Point de départ"], rows, "Repères d'orientation"), "section--tint")
        relevant = [lp for lp in DATA.get("seaLPs", [])]
        third = section(3, "Parcours existants", "Accéder aux demandes SEA", sea_links(relevant))
        return first + second + third
    body = index_list(link_items(children)) if children else related(page, 6)
    sections = [section(1, "Parcourir", "Les pages de cette famille", body)]
    if page["kind"] in ("rubrique", "univers", "categorie"):
        sections.append(section(2, "Comparer", "Les repères à rassembler", checklist(feature_list(page, page["priority"] == "P1")), "section--tint"))
    return "".join(sections)


def offer_body(page: dict) -> str:
    full = page["priority"] == "P1"
    objective = EDIT[page["id"]].get("objective", "")
    local_page = bool(page.get("local") or page["url"].rstrip("/").endswith("/locaux-professionnels"))
    rows = feature_list(page, full)
    if local_page:
        focus = objective if objective and not any(word in objective.lower() for word in ("vérifier", "à identifier", "formulaire", "routage")) else "Les critères varient selon le lieu et les offres proposées par les partenaires."
        lead = '<div class="note"><span class="note__label">Périmètre · source arborescence</span><p>' + esc(focus) + '</p></div>'
        body = section(1, "Le lieu avant la garantie", "Décrire le local", lead + checklist(rows))
    else:
        body = section(1, "Point de départ", "La situation à mettre en regard", '<p class="section-intro">' + esc(EDIT[page["id"]]["lede"]) + '</p>' + checklist(rows))
    compare_rows = [
        table_row("Activité", "Nommer l'activité exercée et le contexte de la demande."),
        table_row("Périmètre", "Préciser les lieux, les biens ou les personnes concernés."),
    ]
    if full:
        compare_rows.append(table_row("Conditions", "Comparer garanties, exclusions, franchises et plafonds dans les propositions."))
    body += section(2, "Lecture côte à côte", "Ce qui mérite une comparaison ligne à ligne", table(["Repère", "À préciser"], compare_rows, "Fiche de lecture"), "section--tint")
    if full:
        family = related(page, 5)
        if family:
            body += section(3, "Maillage utile", "Pages proches dans l'arborescence", family)
        sea = [item for item in DATA.get("seaLPs", []) if item["id"] == page["id"]]
        if sea:
            body += section(4, "Parcours existant", "LP SEA conservée", sea_links(sea), "section--tint")
    return body


def sectors_body(page: dict) -> str:
    full = page["priority"] == "P1"
    focus = feature_list(page, full)
    title = "Situations à décrire" if page["kind"] == "secteur" else "Quelques situations de travail"
    body = section(1, "Lecture du terrain", title, checklist(focus))
    if full:
        rows = [
            table_row("Activité réelle", "Les gestes, prestations ou produits qui caractérisent l'entreprise."),
            table_row("Lieux d'intervention", "Atelier, local, chantier, site client ou déplacement."),
            table_row("Organisation", "Effectif, sous-traitance, équipements et évolution récente."),
        ]
        body += section(2, "À préparer", "Les informations utiles à la demande", table(["Repère", "À préciser"], rows, "Avant l'échange"), "section--tint")
    links = []
    ids = SECTOR_LINKS.get(page["id"], METIER_LINKS.get(page["id"], []))
    for pid in ids:
        if pid in BY_ID:
            links.append({"title": display_label(BY_ID[pid]), "url": page_url(pid), "meta": "Voir la fiche"})
    if links:
        body += section(3 if full else 2, "Poursuivre", "Les garanties à examiner", index_list(links))
    else:
        nearby = related(page, 4)
        if nearby:
            body += section(3 if full else 2, "Poursuivre", "Pages de la même famille", nearby)
    return body


def profile_body(page: dict) -> str:
    full = page["priority"] == "P1"
    return section(
        1, "Votre organisation", "Les éléments qui cadrent le besoin",
        checklist(feature_list(page, full))
    ) + (
        section(2, "À compléter", "Une demande claire commence par le statut", '<p class="section-intro">' + esc(EDIT[page["id"]]["lede"]) + '</p>' + related(page, 4), "section--tint")
        if full else ""
    )


def intention_body(page: dict) -> str:
    full = page["priority"] == "P1"
    context = INTENTION_CONTEXT.get(page["id"], EDIT[page["id"]]["lede"])
    body = section(1, "La situation", "Repartir de ce qui a changé", '<div class="note"><span class="note__label">Point de départ</span><p>' + esc(context) + '</p></div>')
    body += section(2, "Avant l'échange", "Trois questions pour cadrer la demande", checklist(feature_list(page, full)), "section--tint")
    if full:
        content = INTENTION_CONTENT.get(page["id"], "Décrivez l'activité, l'échéance et le changement à prendre en compte.")
        body += section(3, "À transmettre", "Un contexte lisible", '<p class="section-intro">' + esc(content) + '</p>' + related(page, 4))
    return body


def guide_body(page: dict) -> str:
    full = page["priority"] == "P1"
    entries = GUIDE_CONTENT.get(page["id"])
    if not entries:
        entries = [
            ("Sujet", EDIT[page["id"]].get("objective") or EDIT[page["id"]]["lede"]),
            ("Périmètre", "Comparer le contenu des propositions et les conditions propres à chaque offre."),
            ("Lecture", "Relire les garanties, exclusions et limites avant de prendre une décision."),
            ("Contexte", "Décrire l’activité et la situation auxquelles la question se rapporte."),
        ]
    entries = entries[:4 if full else 2]
    list_html = '<ol class="guide-list">' + ''.join(
        f'<li><span class="guide-list__n">{i:02d}</span><div><h3>{esc(title)}</h3><p>{esc(copy)}</p></div></li>'
        for i, (title, copy) in enumerate(entries, 1)
    ) + '</ol>'
    note_data = GUIDE_NOTES.get(page["id"], ("Ces repères sont généraux. Les conditions exactes sont celles des propositions reçues.", "note"))
    note = '<aside class="guide-aside"><span class="stamp stamp--yellow">À vérifier</span><h3>Un repère, pas une promesse</h3><p>' + esc(note_data[0]) + '</p></aside>'
    body = section(1, "Lire et comparer", "Les points à garder en vue", f'<div class="guide-grid">{list_html}{note}</div>')
    if full:
        links = GUIDE_LINKS.get(page["id"], [])
        link_data = [{"title": display_label(BY_ID[pid]), "url": page_url(pid), "meta": "Page liée"} for pid in links if pid in BY_ID]
        link_block = index_list(link_data) if link_data else related(page, 5)
        if link_block:
            body += section(2, "Pour approfondir", "Pages à consulter", link_block, "section--tint")
    return body


def diagnostic_form(page: dict) -> str:
    config = DATA["diagnostic"]
    steps = ''.join(
        f'<li><span class="step-n">0{item["n"]}</span><span>{esc(item["label"])}</span></li>'
        for item in config["steps"]
    )
    effectifs = ''.join(f'<option value="{attr(value)}">{esc(value)}</option>' for value in DATA["forms"]["effectifs"])
    statuts = ''.join(f'<option value="{attr(value)}">{esc(value)}</option>' for value in DATA["forms"]["statuts"])
    need_checks = ''.join(
        f'<label><input type="checkbox" name="need" value="{attr(item["value"])}"><span>{esc(item["label"])}</span></label>'
        for item in config["needs"]
    )
    extra_checks = ''.join(
        f'<label><input type="checkbox" name="complementary" value="{attr(item["value"])}"><span>{esc(item["label"])}</span></label>'
        for item in config["complementary"]
    )
    local_options = ''.join(f'<option value="{attr(value)}">{esc(value)}</option>' for value in config["locaux"])
    return (
        '<div class="diagnostic" aria-label="Diagnostic des besoins en quatre étapes">'
        '<div class="diagnostic__head"><div><span class="stamp stamp--yellow">Parcours guidé</span><h2>Votre fiche, étape par étape</h2></div>'
        '<p>Les besoins complémentaires sont facultatifs et restent décochés. Vous pouvez compléter le périmètre avant la transmission.</p></div>'
        '<div class="progress" role="progressbar" aria-label="Progression du diagnostic" aria-valuemin="1" aria-valuemax="4" aria-valuenow="1"><span class="progress__bar"></span></div>'
        f'<ol class="steps">{steps}</ol>'
        '<form id="diagnostic-form" class="diagnostic__body" data-journey="diagnostic" novalidate>'
        '<div class="diagnostic__panel" data-step-panel="1"><h3>01 · Votre activité</h3><p>Décrivez en quelques mots ce que fait votre entreprise.</p>'
        '<div class="field field--full"><label for="diag-activite">Activité</label><input id="diag-activite" name="activite" type="text" autocomplete="organization" required><span class="field__error" aria-live="polite"></span></div></div>'
        '<div class="diagnostic__panel" data-step-panel="2" hidden><h3>02 · Taille et statut</h3><p>Ces repères aident à situer l’organisation.</p><div class="form-grid">'
        f'<div class="field"><label for="diag-effectif">Effectif</label><select id="diag-effectif" name="effectif" required><option value="">Choisir une tranche</option>{effectifs}</select><span class="field__error" aria-live="polite"></span></div>'
        f'<div class="field"><label for="diag-statut">Statut</label><select id="diag-statut" name="statut" required><option value="">Choisir une situation</option>{statuts}</select><span class="field__error" aria-live="polite"></span></div>'
        '</div></div>'
        '<div class="diagnostic__panel" data-step-panel="3" hidden><h3>03 · Besoins et locaux</h3><p>Choisissez au moins un besoin principal ; les options complémentaires sont proposées à part.</p>'
        '<fieldset class="checkgroup--needs"><legend>Besoins principaux</legend><div class="checkgroup">' + need_checks + '</div></fieldset>'
        f'<div class="field field--full"><label for="diag-local">Type de local <span class="field__optional">(facultatif)</span></label><select id="diag-local" name="localType"><option value="">Aucun ou à préciser plus tard</option>{local_options}</select><span class="field__error" aria-live="polite"></span></div>'
        '<fieldset><legend>Besoins complémentaires · facultatifs</legend><div class="checkgroup checkgroup--optional">' + extra_checks + '</div></fieldset>'
        '</div>'
        '<div class="diagnostic__panel" data-step-panel="4" hidden><h3>04 · Coordonnées et transmission</h3><p>Votre accord est demandé avant toute transmission de la demande.</p><div class="form-grid">'
        '<div class="field field--full"><label for="diag-nom">Nom</label><input id="diag-nom" name="nom" type="text" autocomplete="name" required><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="diag-email">E-mail</label><input id="diag-email" name="email" type="email" autocomplete="email" inputmode="email" required><span class="field__error" aria-live="polite"></span></div>'
        '<div class="field"><label for="diag-telephone">Téléphone <span class="field__optional">(facultatif)</span></label><input id="diag-telephone" name="telephone" type="tel" autocomplete="tel" inputmode="tel"><span class="field__error" aria-live="polite"></span></div>'
        '<div class="consent"><input id="diag-consent" name="consent" type="checkbox" required><label for="diag-consent">J\'accepte que Comparateur Pro transmette ma demande aux assureurs partenaires afin qu\'ils puissent me recontacter. '
        f'{internal_link("informations-confidentialite", "En savoir plus sur les données collectées")}.</label></div>'
        '</div></div>'
        '<div class="form-error" role="alert" aria-live="assertive" hidden></div>'
        '<div class="diagnostic__actions"><button class="btn btn--ghost" type="button" data-back hidden>Retour</button>'
        f'<button class="btn btn--submit" type="button" data-next data-final-label="{attr(page["cta"])}">Continuer</button></div>'
        '</form>'
        '<section class="diagnostic-success" id="diagnostic-success" aria-labelledby="diagnostic-success-title" hidden>'
        '<span class="stamp stamp--yellow">Demande confirmée</span><h3 id="diagnostic-success-title">Votre diagnostic est prêt.</h3>'
        '<p>La demande est simulée dans cette maquette : aucun envoi réseau n\'a été effectué.</p>'
        '<p id="diagnostic-reference" class="form-note"></p><dl class="summary-list" id="diagnostic-summary"></dl></section>'
        '</div>'
    )


def home_body(page: dict) -> str:
    body = section(1, "Comparer commence par qualifier", "Trois lignes pour mettre le besoin à plat", fill_comparison())
    body += section(2, "Raccourcis issus du parcours", "Partir de votre situation", shortcuts_html())
    body += section(3, "Le parcours guidé", "Un diagnostic si le besoin est encore ouvert", '<p class="section-intro">Le parcours organise l\'activité, la taille, les locaux et les besoins avant la transmission.</p>' + internal_link("contact-diagnostic-assurances", "Ouvrir le diagnostic", "btn btn--yellow"), "section--tint")
    return body


def diagnostic_body(page: dict) -> str:
    return section(1, "Qualification progressive", "Un diagnostic en quatre étapes", diagnostic_form(page))


def editorial_content_body(page: dict, content: dict) -> str:
    introduction = "".join(f'<p class="section-intro">{esc(paragraph)}</p>' for paragraph in content["introduction"])
    body = section(1, "Repères de départ", "Comprendre la situation", introduction)

    risk_items = [(item["titre"], item["detail"]) for item in content["risques"]]
    body += section(2, "Risques concrets", "Situations à examiner", checklist(risk_items), "section--tint")

    comparison = content["comparaison"]
    comparison_rows = [
        f'<th scope="row">{esc(item["garantie"])}</th><td>{esc(item["situation"])}</td><td>{esc(item["comparaison"])}</td>'
        for item in comparison["lignes"]
    ]
    comparison_html = f'<p class="section-intro">{esc(comparison["introduction"])}</p>'
    comparison_html += table(comparison["colonnes"], comparison_rows)
    if comparison.get("note"):
        comparison_html += f'<p class="section-intro">{esc(comparison["note"])}</p>'
    body += section(3, "Cahier de comparaison", comparison["titre"], comparison_html)

    obligations = content["obligations"]
    obligation_rows = [
        ("Obligatoire", obligations["obligatoire"]),
        ("À évaluer / recommandé", obligations["recommande"]),
    ]
    sources_html = "".join(
        f'<li>{external_link(source["url"], source["label"])}</li>'
        for source in obligations["sources"]
    )
    sources_html = f'<ul class="editorial-sources" aria-label="Sources officielles">{sources_html}</ul>'
    body += section(4, "Cadre réglementaire", obligations["titre"], deflist(obligation_rows) + sources_html, "section--tint")

    example = content["casPratique"]
    example_html = (
        f'<aside class="note editorial-case"><span class="note__label">{esc(example["etiquette"])}</span>'
        f'<h3>{esc(example["titre"])}</h3><p>{esc(example["texte"])}</p></aside>'
    )
    body += section(5, "Mise en situation", "Cas pratique", example_html)

    faq_html = "".join(
        f'<article class="editorial-faq__item"><h3>{esc(item["question"])}</h3><p>{esc(item["reponse"])}</p></article>'
        for item in content["faq"]
    )
    body += section(6, "Réponses utiles", "Questions fréquentes", f'<div class="editorial-faq">{faq_html}</div>', "section--tint")

    link_items = [
        {"title": item["label"], "url": BY_URL[item["url"]]["url"]}
        for item in content["liensInternes"]
    ]
    body += section(7, "Maillage utile", "Pour approfondir", index_list(link_items))
    return body


def generic_content(page: dict) -> str:
    kind = page["kind"]
    if page["id"] in CONTENT_BY_ID:
        return editorial_content_body(page, CONTENT_BY_ID[page["id"]])
    if page["id"] == "accueil":
        return home_body(page)
    if page["id"] == "contact-diagnostic-assurances":
        return diagnostic_body(page)
    if kind in ("rubrique", "univers", "categorie"):
        return rubric_body(page)
    if kind in ("offre", "lp"):
        return offer_body(page)
    if kind in ("secteur", "metier"):
        return sectors_body(page)
    if kind == "profil":
        return profile_body(page)
    if kind == "intention":
        return intention_body(page)
    if kind == "guide":
        return guide_body(page)
    if kind == "conversion":
        return section(1, "Votre demande", "Préparer la mise en relation", checklist([
            ("Activité", "Nommer l'activité et sa situation."),
            ("Besoin", "Choisir le sujet principal à transmettre."),
            ("Coordonnées", "Donner un moyen de contact et indiquer son accord."),
        ]))
    if kind == "information":
        if page["id"] in {"informations-mentions-legales", "informations-confidentialite", "informations-cookies", "informations-reclamations"}:
            note = '<div class="note"><span class="note__label">Texte à valider</span><p><strong>à valider</strong></p></div>'
            return section(1, "Information légale", "Contenu à valider avant publication", note)
        rows = [
            table_row("Comparateur Pro", "Qualifie la demande et organise la mise en relation."),
            table_row("Assureurs partenaires", "Étudient la demande et précisent leurs conditions."),
        ]
        return section(1, "Le rôle du service", "Une mise en relation, pas une souscription", table(["Intervenant", "Rôle"], rows))
    if kind == "service":
        return section(1, "Aide", "La bonne démarche dépend de votre demande", '<p class="section-intro">' + esc(EDIT[page["id"]]["lede"]) + '</p>' + related(page, 4))
    return section(1, "Repères", "Votre demande", '<p class="section-intro">' + esc(EDIT[page["id"]]["lede"]) + '</p>')


def page_path(page: dict) -> Path:
    relative = page["url"].strip("/")
    return OUT / relative / "index.html" if relative else OUT / "index.html"


def seo_description(page: dict) -> str:
    data = EDIT[page["id"]]
    page_content = CONTENT_BY_ID.get(page["id"], {})
    desc = page_content.get("accroche") or data.get("description") or data["lede"]
    return re.sub(r"\s+", " ", desc).strip()[:160]


def render_page(page: dict) -> str:
    title = EDIT[page["id"]].get("title") or (display_label(page) + " — Comparateur Pro")
    canonical = DATA["site"]["domain"] + page["url"]
    content = generic_content(page)
    return (
        '<!doctype html>\n<html lang="fr">\n<head>\n'
        '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(title)}</title>\n<meta name="description" content="{attr(seo_description(page))}">\n'
        f'<link rel="canonical" href="{attr(canonical)}">\n'
        '<meta name="theme-color" content="#F3EDDF">\n'
        f'<link rel="stylesheet" href="{asset_url(page, "/css/tokens.css")}">\n'
        f'<link rel="stylesheet" href="{asset_url(page, "/css/base.css")}">\n'
        f'<link rel="stylesheet" href="{asset_url(page, "/css/components.css")}">\n'
        '</head>\n'
        f'<body data-page="{attr(page["id"])}">\n'
        '<a class="skip-link" href="#main">Aller au contenu principal</a>\n'
        f'{topbar()}\n{header(page)}\n{mega_menu()}\n'
        '<main id="main">\n'
        f'<div class="wrap">{breadcrumb(page)}</div>\n'
        f'{hero(page)}\n{content}\n{closing(page)}\n'
        '</main>\n'
        f'{footer(page)}\n'
        f'<script src="{asset_url(page, "/js/data.js")}" defer></script>\n'
        f'<script src="{asset_url(page, "/js/app.js")}" defer></script>\n'
        '</body>\n</html>\n'
    )


def footer(page: dict) -> str:
    assurance_ids = [item["id"] for item in DATA.get("direct", []) if item["id"] != "contact-diagnostic-assurances"]
    métier_ids = [p["id"] for p in children_of(BY_ID["metiers"])[:4]]
    need_items = DATA.get("shortcuts", [])[:4]
    infos = ["informations-fonctionnement", "informations-partenaires-transparence", "informations-mentions-legales", "informations-confidentialite", "assistance-nous-contacter"]
    groups = [
        ("Assurances", [(BY_ID[pid]["id"], display_label(BY_ID[pid])) for pid in assurance_ids]),
        ("Métiers", [(BY_ID[pid]["id"], display_label(BY_ID[pid])) for pid in métier_ids]),
        ("Par situation", [(item["id"], item["label"]) for item in need_items]),
        ("Informations", [(pid, display_label(BY_ID[pid])) for pid in infos if pid in BY_ID]),
    ]
    columns = []
    for title, links in groups:
        if title == "Par situation":
            list_html = ''.join(f'<li>{shortcut_anchor(item)}</li>' for item in need_items)
        else:
            list_html = ''.join(f'<li>{internal_link(pid, label)}</li>' for pid, label in links)
        columns.append(f'<nav class="footer__col" aria-label="{attr(title)}"><h3>{esc(title)}</h3><ul>{list_html}</ul></nav>')
    return (
        '<footer class="site-footer"><div class="wrap footer__grid">'
        '<div class="footer__brand">'
        f'<a href="{page_url("accueil")}" aria-label="Comparateur Pro — accueil"><img src="{asset_url(page, "/img/logo-comparateur-pro.png")}" alt="Comparateur Pro" width="150" height="33"></a>'
        '<p class="footer__note"><strong>Mise en relation avec des assureurs partenaires.</strong>Comparateur Pro qualifie la demande ; les propositions et conditions relèvent des partenaires.</p></div>'
        + ''.join(columns) +
        '</div><div class="wrap footer__bottom"><p>Comparateur Pro · cahier de comparaison</p>'
        '<p class="footer__legal">Parcours de demande simulé · aucune souscription directe</p></div></footer>'
    )


def write_page(page: dict) -> Path:
    path = page_path(page)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_page(page), encoding="utf-8")
    return path


def generate_pages(all_pages: bool = False) -> list[Path]:
    if all_pages:
        selected = PAGES
    else:
        demo_ids = [
            "accueil",
            "assurances",
            "assurances-multirisque-pro-locaux-professionnels-local-commercial",
            "contact-diagnostic-assurances",
        ]
        selected = [BY_ID[pid] for pid in demo_ids]
    written = [write_page(page) for page in selected]
    return written


def build_sitemap() -> None:
    locs = "".join(
        f'<url><loc>{esc(DATA["site"]["domain"] + page["url"])}</loc></url>'
        for page in PAGES
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + locs + '</urlset>\n',
        encoding="utf-8",
    )


def build_urls_check() -> None:
    import csv
    output = ROOT / "urls-check.csv"
    with output.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["URL", "titre", "niveau", "priorité"])
        for page in PAGES:
            writer.writerow([page["url"], EDIT[page["id"]]["title"], page["depth"], page["priority"]])


class PageAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.title = 0
        self.canonical = []
        self.description = []
        self.internal = []
        self.fragments = []
        self.assets = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a":
            href = attrs.get("href", "")
            if href.startswith("/") and not href.startswith("//"):
                self.internal.append(href)
            elif href.startswith("#") and len(href) > 1:
                self.fragments.append(href[1:])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.assets.append(attrs.get("href", ""))
        if tag in ("img", "script") and attrs.get("src"):
            self.assets.append(attrs["src"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href", ""))
        if tag == "meta" and attrs.get("name") == "description":
            self.description.append(attrs.get("content", ""))

    def handle_endtag(self, tag):
        if tag == "title":
            self.title += 1


def audit_static_assets(page: dict, audit: PageAudit, errors: list[str]) -> None:
    base_dir = page_path(page).parent
    repo_root = ROOT.resolve()
    for asset in audit.assets:
        if asset.startswith(("http://", "https://", "data:")):
            continue
        if asset.startswith("/"):
            errors.append(f"Ressource non portable en file:// : {page['url']} -> {asset}")
            continue
        local_path = (base_dir / asset.split("?", 1)[0].split("#", 1)[0]).resolve()
        try:
            local_path.relative_to(repo_root)
        except ValueError:
            errors.append(f"Ressource hors du site : {page['url']} -> {asset}")
            continue
        if not local_path.is_file():
            errors.append(f"Ressource manquante : {page['url']} -> {asset}")


def source_urls_and_lps() -> tuple[list[str], list[str]]:
    from openpyxl import load_workbook
    workbook = load_workbook(ROOT / "Arborescence mini site assurance.xlsx", data_only=True)
    sheet = workbook["Feuille 1"]
    rows = list(sheet.iter_rows(values_only=True))
    headers = list(rows[0])
    url_col = headers.index("URL proposée")
    lp_col = headers.index("URL LP SEA existante")
    page_col = headers.index("Niveau 1")
    source_urls = [row[url_col] for row in rows[1:] if row[page_col] is not None]
    source_lps = [row[lp_col] for row in rows[1:] if row[page_col] is not None and row[lp_col]]
    return source_urls, source_lps


def audit_templates_in_memory() -> list[str]:
    """Check all 111 render paths without writing the unapproved pages."""
    errors = []
    known = set(BY_URL)
    static_prefixes = ("/css/", "/js/", "/img/", "/fonts/")
    for page in PAGES:
        try:
            rendered = render_page(page)
        except Exception as error:
            errors.append(f"Rendu impossible: {page['url']} ({error})")
            continue
        audit = PageAudit()
        audit.feed(rendered)
        audit_static_assets(page, audit, errors)
        if (audit.h1, audit.title, len(audit.canonical), len(audit.description)) != (1, 1, 1, 1):
            errors.append(f"H1/title/canonical/description invalides: {page['url']}")
        expected = DATA["site"]["domain"] + page["url"]
        if audit.canonical and audit.canonical[0] != expected:
            errors.append(f"Canonical incorrecte: {page['url']} -> {audit.canonical[0]}")
        for fragment in audit.fragments:
            if fragment not in audit.ids:
                errors.append(f"Ancre interne cassée: {page['url']} -> #{fragment}")
        for href in audit.internal:
            route = href.split("#", 1)[0].split("?", 1)[0]
            if route.startswith(static_prefixes):
                continue
            if route not in known:
                errors.append(f"Lien hors data.js: {page['url']} -> {href}")
    return errors


def audit_full_build() -> list[str]:
    errors = []
    urls = [page["url"] for page in PAGES]
    source_urls, source_lps = source_urls_and_lps()
    if len(PAGES) != 111:
        errors.append(f"111 pages attendues, {len(PAGES)} présentes dans data.js")
    if len(set(urls)) != len(urls):
        errors.append("URL dupliquée dans data.js")
    if urls != source_urls:
        errors.append("Les URLs de data.js ne correspondent pas, dans l'ordre, à la colonne E")
    data_lps = [item["url"] for item in DATA.get("seaLPs", [])]
    if data_lps != source_lps or len(data_lps) != 4:
        errors.append("Les 4 URLs LP SEA ne correspondent pas exactement aux feuilles sources")
    page_url_set = set(urls)
    static_prefixes = ("/css/", "/js/", "/img/", "/fonts/")
    for page in PAGES:
        path = page_path(page)
        if not path.is_file():
            errors.append(f"Page manquante: {page['url']}")
            continue
        audit = PageAudit()
        audit.feed(path.read_text(encoding="utf-8"))
        audit_static_assets(page, audit, errors)
        expected = DATA["site"]["domain"] + page["url"]
        if (audit.h1, audit.title, len(audit.canonical), len(audit.description)) != (1, 1, 1, 1):
            errors.append(f"Balises SEO/structure incorrectes: {page['url']} (H1={audit.h1}, title={audit.title}, canonical={len(audit.canonical)}, description={len(audit.description)})")
        if audit.canonical and audit.canonical[0] != expected:
            errors.append(f"Canonical incorrecte: {page['url']} -> {audit.canonical[0]}")
        for fragment in audit.fragments:
            if fragment not in audit.ids:
                errors.append(f"Ancre interne cassée: {page['url']} -> #{fragment}")
        for href in audit.internal:
            route = href.split("#", 1)[0].split("?", 1)[0]
            if not route or route.startswith(static_prefixes):
                continue
            if route not in page_url_set:
                errors.append(f"Lien interne hors data.js: {page['url']} -> {href}")
            elif not page_path(BY_URL[route]).is_file():
                errors.append(f"Lien interne cassé: {page['url']} -> {href}")

    assets = [ROOT / "css" / name for name in ("tokens.css", "base.css", "components.css")]
    assets += [ROOT / "js" / name for name in ("data.js", "app.js")]
    combined = sum(asset.stat().st_size for asset in assets if asset.is_file())
    if combined >= 150_000:
        errors.append(f"CSS + JS dépasse 150 Ko: {combined} octets")

    csv_path = ROOT / "urls-check.csv"
    if csv_path.is_file():
        import csv
        with csv_path.open(encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
        if len(rows) != 111 or [row["URL"] for row in rows] != source_urls:
            errors.append("urls-check.csv ne contient pas exactement les 111 URLs source")
    else:
        errors.append("urls-check.csv absent")
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.is_file():
        errors.append("sitemap.xml absent")
    else:
        xml = sitemap.read_text(encoding="utf-8")
        sitemap_urls = re.findall(r"<loc>(.*?)</loc>", xml)
        if len(sitemap_urls) != 111 or sitemap_urls != [DATA["site"]["domain"] + url for url in source_urls]:
            errors.append("sitemap.xml ne reprend pas exactement les 111 URLs source")
    return errors

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Génération HTML du mini-site Comparateur Pro")
    parser.add_argument("--all", action="store_true", help="Générer les 111 pages après validation des 4 pages de démonstration")
    parser.add_argument("--check-templates", action="store_true", help="Vérifier les 111 rendus en mémoire sans écrire les pages restantes")
    args = parser.parse_args()
    if args.check_templates:
        errors = audit_templates_in_memory()
        if errors:
            for error in errors:
                print(" -", error)
            raise SystemExit(1)
        print("Contrat de génération: 111 rendus en mémoire, H1/title/meta/canonical, hiérarchie de liens vérifiés; aucune page restante écrite.")
        return
    written = generate_pages(all_pages=args.all)
    print(f"{len(written)} page(s) générée(s):")
    for path in written:
        print(" -", path.relative_to(ROOT))
    if args.all:
        build_urls_check()
        build_sitemap()
        errors = audit_full_build()
        if errors:
            print("Recette incomplète:")
            for error in errors:
                print(" -", error)
            raise SystemExit(1)
        print("Recette structure/liens: 111 URL, canonicals, H1/title/meta et liens internes vérifiés.")


if __name__ == "__main__":
    main()
