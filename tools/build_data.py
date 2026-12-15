#!/usr/bin/env python3
"""Build js/data.js from the three source sheets of the workbook."""
import html
import json
import re
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "Arborescence mini site assurance.xlsx"
OUT = ROOT / "js" / "data.js"

TYPE_TO_KIND = {
    "Accueil": "accueil",
    "Page rubrique": "rubrique",
    "Page univers": "univers",
    "Page catégorie / LP de lead": "categorie",
    "Page offre / LP de lead": "offre",
    "Page LP de lead": "lp",
    "Page offre / mise en relation": "offre",
    "Page secteur": "secteur",
    "Page métier": "metier",
    "Page profil": "profil",
    "Page intention / LP de lead": "intention",
    "Guide": "guide",
    "Conversion": "conversion",
    "Service": "service",
    "Information": "information",
}

# ---------------------------------------------------------------------------
# Editorial layer: one H1, one lede and one meta description per page.
# {{m:...}} marks the keyword that receives the hand-drawn yellow highlighter.
# ---------------------------------------------------------------------------
H1 = {
    "accueil": "L'assurance pro se décide sur {{m:le périmètre}}, pas sur le catalogue le plus large.",
    "assurances": "Choisir une assurance pro, {{m:c'est d'abord poser un besoin}}.",
    "assurances-activite-professionnelle": "Couvrir l'activité : {{m:les personnes}}, les lieux, les opérations.",
    "assurances-rc-pro": "RC pro : {{m:décrivez le risque}} avant de comparer les garanties.",
    "assurances-rc-pro-rc-exploitation": "RC exploitation : {{m:ce qui est fait}} dans l'entreprise compte.",
    "assurances-rc-pro-rc-dirigeants": "RC des dirigeants : {{m:le rôle de dirigeant}} change la demande.",
    "assurances-rc-pro-rc-medicale": "RC médicale : {{m:la responsabilité du praticien}} se décrit autrement.",
    "assurances-multirisque-pro": "Multirisque pro : {{m:local, matériel, activité}} — trois angles à décrire.",
    "assurances-multirisque-pro-perte-exploitation": "Perte d'exploitation : {{m:l'arrêt d'activité}} fait partie de l'analyse.",
    "assurances-multirisque-pro-materiel-marchandises": "Matériel et marchandises : {{m:ce qui circule}} dans l'entreprise.",
    "assurances-multirisque-pro-locaux-professionnels": "Assurer ses locaux pro : {{m:le lieu}}, avant le contrat.",
    "assurances-multirisque-pro-locaux-professionnels-local-commercial": "Local commercial : {{m:le flux, le stock, le public}}.",
    "assurances-multirisque-pro-locaux-professionnels-entrepot": "Entrepôt : {{m:la concentration de valeur}} change l'analyse.",
    "assurances-multirisque-pro-locaux-professionnels-usine-locaux-industriels": "Usine et locaux industriels : {{m:les procédés et l'environnement}}.",
    "assurances-multirisque-pro-locaux-professionnels-bureaux": "Bureaux : {{m:un risque plus précis}} qu'un local générique.",
    "assurances-multirisque-pro-locaux-professionnels-pno-professionnel": "PNO professionnel : {{m:propriétaire sans occupation}}, une situation à qualifier.",
    "assurances-construction": "Construction : {{m:le chantier et les garants}}.",
    "assurances-construction-decennale": "Assurance décennale : {{m:la garantie qui suit l'ouvrage}}.",
    "assurances-construction-tous-risques-chantier": "Tous risques chantier : {{m:protéger l'ouvrage en cours}}.",
    "assurances-construction-dommages-ouvrage": "Dommages-ouvrage : {{m:un droit distinct}} de la décennale.",
    "assurances-vehicules-pro": "Véhicules professionnels : {{m:la mobilité d'entreprise}}.",
    "assurances-vehicules-pro-auto-utilitaire": "Auto et utilitaire pro : {{m:l'usage professionnel}}.",
    "assurances-vehicules-pro-flotte-automobile": "Flotte automobile : {{m:une gestion de contrats}}, pas une seule voiture.",
    "assurances-vehicules-pro-marchandises-transportees": "Marchandises transportées : {{m:le risque en transit}}.",
    "assurances-cyber": "Cyberassurance : {{m:le risque numérique}} comme risque métier.",
    "assurances-protection-juridique": "Protection juridique : {{m:l'accès à un recours}}.",
    "assurances-protection-sociale": "Protection sociale : {{m:individuel ou collectif}}, deux démarches différentes.",
    "assurances-sante-prevoyance": "Protection sociale des TNS : {{m:santé et prévoyance}}, à distinguer de la retraite.",
    "assurances-sante-prevoyance-loi-madelin": "Loi Madelin : {{m:un dispositif fiscal}}, pas une garantie.",
    "assurances-sante-prevoyance-sante-independants": "Santé des indépendants : {{m:vérifier l'éligibilité}} avant de s'engager.",
    "assurances-sante-prevoyance-prevoyance-independants": "Prévoyance des indépendants : {{m:l'arrêt d'activité}}.",
    "assurances-sante-prevoyance-prevoyance-dirigeant": "Prévoyance du dirigeant : {{m:le statut, avant la garantie}}.",
    "assurances-sante-prevoyance-protection-sociale-collective": "Protection sociale collective : {{m:l'entreprise et le contrat}}.",
    "assurances-sante-prevoyance-mutuelle-collective": "Mutuelle collective : {{m:la base légale et les options}}.",
    "assurances-sante-prevoyance-prevoyance-collective": "Prévoyance collective : {{m:au-delà de la base}}.",
    "assurances-epargne-retraite": "Épargne et retraite : {{m:distinguer les sujets}}.",
    "assurances-epargne-retraite-retraite-dirigeant": "Retraite du dirigeant : {{m:PER ou contrat ancien}}.",
    "assurances-epargne-retraite-per-individuel": "PER individuel : {{m:un véhicule d'épargne}}, pas une promesse de rendement.",
    "assurances-epargne-retraite-gestion-patrimoine-dirigeants": "Patrimoine du dirigeant : {{m:une vue d'ensemble}}.",
    "assurances-epargne-retraite-epargne-salariale": "Épargne salariale : {{m:un outil collectif}}.",
    "assurances-epargne-retraite-retraite-collective": "Retraite collective : {{m:une décision d'entreprise}}.",
    "metiers": "Votre métier change la question : {{m:partez de l'activité}}.",
    "metiers-btp": "Bâtiment et travaux publics : {{m:le site, le chantier, le responsable}}.",
    "metiers-btp-plombier": "Plombier-chauffagiste : {{m:le domicile d'un client}}, pas seulement le vôtre.",
    "metiers-btp-electricien": "Électricien : {{m:l'intervention chez le client}}.",
    "metiers-btp-macon": "Maçon : {{m:le site et l'ouvrage}}.",
    "metiers-btp-peintre": "Peintre : {{m:les surfaces et les déplacements}}.",
    "metiers-commerces": "Commerce de proximité : {{m:le magasin, le stock, la clientèle}}.",
    "metiers-commerces-boulangerie": "Boulangerie-pâtisserie : {{m:l'atelier, le froid, le public}}.",
    "metiers-commerces-commerce-alimentaire": "Commerce alimentaire : {{m:la chaîne du froid}}.",
    "metiers-commerce-de-gros": "Commerce de gros : {{m:la logistique}} derrière la vente.",
    "metiers-hotellerie-restauration": "Hôtellerie-restauration : {{m:le public et l'ouvrage}}.",
    "metiers-hotellerie-restauration-restaurant": "Restaurant : {{m:la salle, la cuisine, le risque}}.",
    "metiers-hotellerie-restauration-hotel": "Hôtel : {{m:un établissement, plusieurs circulations}}.",
    "metiers-artisanat": "Artisanat : {{m:l'atelier et la clientèle}}.",
    "metiers-artisanat-coiffure-esthetique": "Coiffure et esthétique : {{m:un contact direct}} avec la clientèle.",
    "metiers-industrie": "Industrie : {{m:les procédés et les équipements}}.",
    "metiers-services-conseil": "Services, conseil et numérique : {{m:le risque souvent invisible}}.",
    "metiers-services-conseil-consultant": "Consultant : {{m:la responsabilité dans la mission}}.",
    "metiers-services-conseil-freelance-informatique": "Freelance informatique : {{m:l'hébergement et les données}}.",
    "metiers-services-conseil-agence-communication": "Agence de communication : {{m:le conseil et la production}}.",
    "metiers-sante-professions-liberales": "Santé et professions libérales : {{m:un exercice encadré}}.",
    "metiers-sante-professions-liberales-professionnels-sante": "Professionnels de santé : {{m:le patient, le dossier, l'établissement}}.",
    "metiers-sante-professions-liberales-droit-chiffre": "Professions du droit et du chiffre : {{m:le conseil}} comme point de départ.",
    "metiers-immobilier": "Immobilier : {{m:l'asset et la gestion}}.",
    "metiers-immobilier-syndics-gestionnaires": "Syndics et gestionnaires : {{m:la gestion au quotidien}}.",
    "metiers-transport-logistique": "Transport et logistique : {{m:la chaîne en mouvement}}.",
    "metiers-transport-logistique-taxi-vtc": "Taxi et VTC : {{m:le transport de personnes}}.",
    "metiers-associations": "Associations : {{m:une activité, des responsables}}.",
    "metiers-agriculture": "Agriculture : {{m:l'exploitation, les animaux, les bâtiments}}.",
    "metiers-garages-automobile": "Garages : {{m:la réparation et la rétention}}.",
    "metiers-e-commerce": "E-commerce : {{m:la vente à distance}}.",
    "metiers-franchises": "Franchisés : {{m:le réseau et le contrat}}.",
    "metiers-nettoyage": "Entreprises de nettoyage : {{m:l'intervention chez autrui}}.",
    "metiers-securite": "Entreprises de sécurité : {{m:la mission de surveillance}}.",
    "metiers-formation": "Organismes de formation : {{m:l'organisation et les participants}}.",
    "entreprises": "Votre entreprise : {{m:le statut avant le contrat}}.",
    "entreprises-micro-entrepreneurs": "Micro-entrepreneur et freelance : {{m:un statut simple}}, mais des garanties à vérifier.",
    "entreprises-creation-entreprise": "Créer une entreprise : {{m:partir du bon état d'esprit}}.",
    "entreprises-tpe-pme": "TPE et PME : {{m:l'activité qui compte}}.",
    "entreprises-eti-grandes-entreprises": "ETI et grandes entreprises : {{m:la gouvernance des contrats}}.",
    "besoins": "Votre besoin : {{m:commencez par la situation}}.",
    "besoins-changer-assurance-professionnelle": "Changer d'assurance pro : {{m:partir de l'actuel}}.",
    "besoins-renouvellement-assurance-professionnelle": "Renouveler : {{m:la date, pas l'automatisme}}.",
    "besoins-assurance-apres-resiliation": "Après résiliation : {{m:reprendre sans trou}}.",
    "besoins-assurance-multi-etablissements": "Plusieurs établissements : {{m:une vue d'ensemble}}.",
    "conseils": "Conseils et ressources : {{m:les bonnes questions}}.",
    "conseils-assurances-obligatoires": "Assurances obligatoires : {{m:ce qui est exigé}}, selon le contexte.",
    "conseils-prix-assurance-pro": "Combien coûte une assurance pro ? {{m:plusieurs facteurs}}.",
    "conseils-rc-pro-ou-multirisque": "RC pro ou multirisque : {{m:deux périmètres}}, pas deux formules identiques.",
    "conseils-prevention-risques": "Prévention : {{m:réduire le risque}} avant l'incident.",
    "conseils-faq": "FAQ assurance pro : {{m:les questions qui reviennent}}.",
    "conseils-glossaire": "Glossaire : {{m:les mots de l'assurance pro}}.",
    "contact": "Demander un devis : {{m:un parcours}}, pas un formulaire isolé.",
    "contact-devis": "Demander des devis : {{m:précisez le besoin}}, le reste s'organise.",
    "contact-rappel": "Être rappelé : {{m:choisir une fenêtre}}.",
    "contact-diagnostic-assurances": "Diagnostic assurance : {{m:4 étapes}} pour qualifier le besoin.",
    "assistance": "Aide et contact : {{m:suivre une demande}}.",
    "assistance-suivi-demande": "Suivre ma demande : {{m:la référence compte}}.",
    "assistance-qui-contacter-sinistre": "Déclarer un sinistre : {{m:le contact prévu au contrat}} d'abord.",
    "assistance-attestations-contrats": "Attestations et contrats : {{m:où les retrouver}}.",
    "assistance-nous-contacter": "Nous contacter : {{m:une question sur le service}}.",
    "informations": "Informations légales : {{m:le cadre du service}}.",
    "informations-qui-sommes-nous": "Qui sommes-nous ? {{m:un service de mise en relation}}.",
    "informations-fonctionnement": "Comment fonctionne Comparateur Pro : {{m:de la demande à l'échange}}.",
    "informations-partenaires-transparence": "Partenaires et transparence : {{m:le rôle de chacun}}.",
    "informations-mentions-legales": "Mentions légales : {{m:identité et responsabilité}}.",
    "informations-confidentialite": "Confidentialité : {{m:les données partagées}}.",
    "informations-cookies": "Cookies : {{m:choisir les réglages}}.",
    "informations-reclamations": "Réclamations et médiation : {{m:la procédure}}.",
    "informations-accessibilite": "Accessibilité : {{m:un parcours de lecture}}.",
}

LEDE_OVERRIDES = {
    "accueil": "Décrivez votre activité, vos locaux et votre besoin : le site organise les bonnes questions avant qu'une demande ne soit transmise.",
    "assurances": "Un même inventaire pour retrouver la garantie adaptée : activité, locaux, véhicules, salariés ou projet en cours.",
    "assurances-activite-professionnelle": "Une entreprise ne se résume pas à un secteur : les personnes, les lieux et les opérations donnent leur forme aux garanties.",
    "assurances-rc-pro": "La RC pro ne se résume pas à une case à cocher : la demande gagne à nommer l'activité et le risque principal.",
    "assurances-multirisque-pro": "Un multirisque pro peut rassembler plusieurs besoins ; le décrire séparément aide à les faire comprendre.",
    "assurances-multirisque-pro-locaux-professionnels": "Quatre situations de locaux, quatre façons de qualifier le besoin : ne choisissez pas le contrat avant d'avoir décrit le lieu.",
    "assurances-cyber": "Un incident numérique peut interrompre l'activité : la demande doit préciser l'usage des outils et les données concernées.",
    "assurances-protection-sociale": "La protection sociale ne se présente pas sous une forme unique : le statut et l'organisation de l'entreprise changent la démarche.",
    "assurances-sante-prevoyance": "Santé, prévoyance et retraite ne se répondent pas toujours de la même manière : distinguons d'abord le statut et l'objectif.",
    "assurances-epargne-retraite": "Retraite, épargne salariale et patrimoine ne se confondent pas : chaque solution répond à un besoin et à une échéance différents.",
    "metiers": "Partir du métier permet de nommer les situations concrètes : un chantier, un local, une intervention chez le client, une flotte.",
    "entreprises": "Le statut juridique, la taille et l'organisation de l'entreprise changent la façon de présenter le besoin.",
    "besoins": "Une intention donne souvent le bon point de départ : changer, renouveler, couvrir un nouveau local ou sécuriser une activité.",
    "conseils": "Les guides rassemblent les notions utiles pour préparer la demande, sans promesse de tarif ni engagement de souscription.",
    "contact": "Le parcours de demande est conçu pour qualifier le besoin avant l'échange avec les assureurs partenaires.",
    "contact-devis": "Quelques informations suffisent à démarrer : l'activité, l'effectif, le besoin principal, puis vos coordonnées.",
    "contact-rappel": "Vous préférez échanger plus tard ? Choisissez une fenêtre de préférence ; la demande reste un prélude à l'échange.",
    "contact-diagnostic-assurances": "Le diagnostic organise le besoin en quatre étapes : activité, taille et statut, locaux et garanties, coordonnées.",
    "assistance": "Suivre une demande, comprendre le fonctionnement du service ou retrouver un élément de contrat : voici les bonnes adresses.",
    "informations": "Qui sommes-nous, comment la demande est transmise, quelles données sont collectées : les informations qui entourent le service.",
    "informations-qui-sommes-nous": "Comparateur Pro est un service de mise en relation avec des assureurs partenaires ; il ne souscrit pas au contrat.",
    "informations-fonctionnement": "De la description du besoin au premier échange : le parcours est simple, mais il ne remplace pas l'évaluation de l'assureur partenaire.",
    "informations-partenaires-transparence": "Le rôle de chacun doit rester lisible : Comparateur Pro qualifie la demande ; l'assureur partenaire évalue et contractualise.",
    "informations-mentions-legales": "Identité de l'éditeur, rôle du service et mentions applicables : éléments à finaliser avant publication.",
    "informations-confidentialite": "Les données transmises servent à mettre en relation ; leur périmètre, leur conservation et leurs destinataires doivent être précisés.",
    "informations-cookies": "Le choix des traceurs doit être présenté clairement ; les préférences disponibles sont à valider avant mise en ligne.",
    "informations-reclamations": "Une réclamation sur le service ne suit pas le même circuit qu'une réclamation sur un contrat : les distinguer évite les malentendus.",
    "informations-accessibilite": "Un parcours lisible, navigable au clavier et utilisable sans surcharge visuelle : ces engagements structurent le site.",
}

# Some labels are too long for a page title or a hero line.
TITLE_SHORT = {
    "assurances-multirisque-pro-locaux-professionnels-usine-locaux-industriels": "Usine et locaux industriels",
    "assurances-multirisque-pro-locaux-professionnels-pno-professionnel": "PNO professionnel",
    "assurances-sante-prevoyance-protection-sociale-collective": "Protection sociale collective",
    "assurances-epargne-retraite-gestion-patrimoine-dirigeants": "Patrimoine du dirigeant",
    "metiers-sante-professions-liberales-professionnels-sante": "Professionnels de santé",
    "metiers-sante-professions-liberales-droit-chiffre": "Professions du droit et du chiffre",
    "metiers-immobilier-syndics-gestionnaires": "Syndics et gestionnaires immobiliers",
    "entreprises-micro-entrepreneurs": "Micro-entrepreneurs et freelances",
    "entreprises-eti-grandes-entreprises": "ETI et grandes entreprises",
    "besoins-changer-assurance-professionnelle": "Changer d'assurance pro",
    "besoins-renouvellement-assurance-professionnelle": "Renouveler son assurance pro",
    "besoins-assurance-apres-resiliation": "Assurance après résiliation",
    "besoins-assurance-multi-etablissements": "Assurer plusieurs établissements",
    "assistance-qui-contacter-sinistre": "Déclarer un sinistre",
    "assistance-attestations-contrats": "Attestations et contrats",
}

# Form defaults and labels ---------------------------------------------------
NEEDS = [
    ("rc", "RC professionnelle"),
    ("multirisque", "Multirisque pro"),
    ("locaux", "Assurance des locaux"),
    ("construction", "Construction (décennale, TRC, DO)"),
    ("vehicules", "Véhicules professionnels"),
    ("cyber", "Cyberassurance"),
    ("juridique", "Protection juridique"),
    ("sp-individuel", "Protection sociale individuelle (TNS)"),
    ("sp-collectif", "Protection sociale collective"),
    ("retraite", "Retraite / PER"),
    ("patrimoine", "Patrimoine du dirigeant"),
    ("autre", "Autre besoin"),
]

DEFAULT_NEED = {
    "assurances-rc-pro": "rc",
    "assurances-rc-pro-rc-exploitation": "rc",
    "assurances-rc-pro-rc-dirigeants": "rc",
    "assurances-rc-pro-rc-medicale": "rc",
    "assurances-multirisque-pro": "multirisque",
    "assurances-multirisque-pro-perte-exploitation": "multirisque",
    "assurances-multirisque-pro-materiel-marchandises": "multirisque",
    "assurances-multirisque-pro-locaux-professionnels": "locaux",
    "assurances-multirisque-pro-locaux-professionnels-local-commercial": "locaux",
    "assurances-multirisque-pro-locaux-professionnels-entrepot": "locaux",
    "assurances-multirisque-pro-locaux-professionnels-usine-locaux-industriels": "locaux",
    "assurances-multirisque-pro-locaux-professionnels-bureaux": "locaux",
    "assurances-multirisque-pro-locaux-professionnels-pno-professionnel": "locaux",
    "assurances-construction": "construction",
    "assurances-construction-decennale": "construction",
    "assurances-construction-tous-risques-chantier": "construction",
    "assurances-construction-dommages-ouvrage": "construction",
    "assurances-vehicules-pro": "vehicules",
    "assurances-vehicules-pro-auto-utilitaire": "vehicules",
    "assurances-vehicules-pro-flotte-automobile": "vehicules",
    "assurances-vehicules-pro-marchandises-transportees": "vehicules",
    "assurances-cyber": "cyber",
    "assurances-protection-juridique": "juridique",
    "assurances-sante-prevoyance": "sp-individuel",
    "assurances-sante-prevoyance-sante-independants": "sp-individuel",
    "assurances-sante-prevoyance-prevoyance-independants": "sp-individuel",
    "assurances-sante-prevoyance-prevoyance-dirigeant": "sp-individuel",
    "assurances-sante-prevoyance-protection-sociale-collective": "sp-collectif",
    "assurances-sante-prevoyance-mutuelle-collective": "sp-collectif",
    "assurances-sante-prevoyance-prevoyance-collective": "sp-collectif",
    "assurances-epargne-retraite": "retraite",
    "assurances-epargne-retraite-retraite-dirigeant": "retraite",
    "assurances-epargne-retraite-per-individuel": "retraite",
    "assurances-epargne-retraite-gestion-patrimoine-dirigeants": "patrimoine",
    "assurances-epargne-retraite-epargne-salariale": "retraite",
    "assurances-epargne-retraite-retraite-collective": "retraite",
    "besoins-changer-assurance-professionnelle": "multirisque",
    "besoins-renouvellement-assurance-professionnelle": "multirisque",
    "besoins-assurance-apres-resiliation": "multirisque",
    "besoins-assurance-multi-etablissements": "locaux",
    "contact-devis": "autre",
    "contact-rappel": "autre",
}

LOCAL_TYPES = [
    "Local commercial",
    "Entrepôt / plateforme logistique",
    "Usine / locaux industriels",
    "Bureaux",
    "PNO professionnel",
    "Autre local",
]

LOCAL_DEFAULT = {
    "local-commercial": "Local commercial",
    "entrepot": "Entrepôt / plateforme logistique",
    "usine-locaux-industriels": "Usine / locaux industriels",
    "bureaux": "Bureaux",
    "pno-professionnel": "PNO professionnel",
}

STATUTS = [
    "Dirigeant / TNS",
    "Salarié",
    "Indépendant non dirigeant",
    "Association",
    "Je ne sais pas encore",
]

EFFECTIFS = ["1", "2 à 9", "10 à 49", "50 à 249", "250 et plus", "Je ne sais pas encore"]

DIAGNOSTIC_NEEDS = [
    ("rc", "RC professionnelle"),
    ("multirisque", "Multirisque pro"),
    ("locaux", "Assurance des locaux"),
    ("construction", "Construction"),
    ("vehicules", "Véhicules professionnels"),
    ("cyber", "Cyberassurance"),
    ("juridique", "Protection juridique"),
    ("sp-individuel", "Protection sociale individuelle"),
    ("sp-collectif", "Protection sociale collective"),
    ("retraite", "Retraite / PER"),
    ("autre", "Autre besoin"),
]

DIAGNOSTIC_COMPLEMENTARY = [
    ("sante", "Santé individuelle"),
    ("prevoyance", "Prévoyance"),
    ("per", "PER individuel"),
    ("epargne-salariale", "Épargne salariale"),
    ("patrimoine", "Patrimoine"),
]


def clean(v):
    if v is None:
        return ""
    return str(v).strip()


def short_label(p):
    for key in ("l4", "l3", "l2", "l1"):
        if p.get(key):
            return p[key]
    return "Accueil"


def page_id(url):
    return url.strip("/").replace("/", "-") or "accueil"


def default_lede(p, kind):
    label = short_label(p)
    if kind in ("offre", "lp"):
        return f"{label} : la demande gagne à décrire l'objet, le site ou la situation concernée avant de comparer les garanties."
    if kind == "categorie":
        return f"{label} : les garanties varient selon le contrat ; commencez par nommer le risque principal et le périmètre."
    if kind == "univers":
        return f"{label} : une famille de garanties, mais des situations très différentes selon les locaux, l'activité et le statut."
    if kind == "secteur":
        return f"{label} : les risques se lisent dans les gestes, les lieux et les objets de l'activité."
    if kind == "metier":
        return f"{label} : les situations typiques donnent leur forme à la demande d'assurance."
    if kind == "profil":
        return f"{label} : le statut, la taille et l'organisation de l'entreprise orientent vers les garanties à examiner."
    if kind == "intention":
        return f"{label} : la situation actuelle fournit le contexte ; la demande formalise ensuite le besoin."
    if kind == "guide":
        return f"{label} : les notions utiles pour poser les bonnes questions avant l'échange."
    if kind == "service":
        return f"{label} : le rôle de Comparateur Pro reste limité à la mise en relation ; les démarches contractuelles suivent le contrat."
    if kind == "information":
        return f"{label} : le cadre du service, ses limites et les informations à valider avant publication."
    if kind == "rubrique":
        return f"Parcourez les pages {label.lower()} : chaque page part d'une situation concrète et mène vers une demande qualifiée."
    return f"{label}."


def build_pages():
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    ws = wb["Feuille 1"]
    rows = list(ws.iter_rows(values_only=True))
    header = rows[0]
    raw = [dict(zip(header, r)) for r in rows[1:] if r[0] is not None]
    pages = []
    for r in raw:
        url = clean(r["URL proposée"])
        ptype = clean(r["Type de page"])
        kind = TYPE_TO_KIND[ptype]
        l1, l2, l3, l4 = (clean(r[f"Niveau {i}"]) for i in range(1, 5))
        pid = page_id(url)
        label = short_label({"l4": l4, "l3": l3, "l2": l2, "l1": l1})
        title_short = TITLE_SHORT.get(pid, label)
        if kind == "accueil":
            title = "Assurances professionnelles : un parcours clair pour qualifier le besoin"
        elif kind == "rubrique":
            title = f"{label} : retrouver la bonne page — Comparateur Pro"
        elif kind == "conversion" and pid == "contact-diagnostic-assurances":
            title = "Diagnostic assurance professionnelle en 4 étapes — Comparateur Pro"
        else:
            title = f"{title_short} — Comparateur Pro"
        pages.append({
            "id": pid,
            "url": url,
            "depth": sum(bool(x) for x in (l1, l2, l3, l4)),
            "l1": l1,
            "l2": l2,
            "l3": l3,
            "l4": l4,
            "kind": kind,
            "priority": clean(r["Priorité"]),
            "cta": clean(r["CTA principal"]),
            "lp": clean(r["URL LP SEA existante"]),
            "need": DEFAULT_NEED.get(pid, "autre"),
            "local": LOCAL_DEFAULT.get(url.rstrip("/").rsplit("/", 1)[-1], ""),
            "parentId": None,
            # Build-only SEO/editorial fields; kept out of the browser runtime payload.
            "title": title,
            "objective": clean(r["Objectif / contenu"]),
        })

    # Resolve the real information hierarchy from columns A–D, not from URL
    # path segments. Some editorial levels intentionally have no slug match.
    for page in pages:
        depth = page["depth"]
        for level in range(depth - 1, 0, -1):
            wanted = tuple(page[f"l{i}"] for i in range(1, level + 1))
            matches = [
                candidate for candidate in pages
                if candidate["depth"] == level
                and tuple(candidate[f"l{i}"] for i in range(1, level + 1)) == wanted
            ]
            if matches:
                page["parentId"] = matches[0]["id"]
                break
    return pages

def build_menu(pages):
    by_id = {p["id"]: p for p in pages}
    children = {p["id"]: [] for p in pages}
    roots = []
    for page in pages:
        parent_id = page.get("parentId")
        if parent_id and parent_id in children:
            children[parent_id].append(page)
        elif page["id"] != "accueil":
            roots.append(page)

    def label(page):
        return page.get(f"l{page['depth']}") or page.get("l4") or page.get("l3") or page.get("l2") or page.get("l1") or ""

    def node(page):
        return {
            "id": page["id"],
            "label": label(page),
            "children": [node(child) for child in children[page["id"]]],
        }

    menu = [node(root) for root in roots]
    included = []
    def walk(nodes):
        for item in nodes:
            included.append(item["id"])
            walk(item["children"])
    walk(menu)
    expected = {p["id"] for p in pages if p["id"] != "accueil"}
    if len(included) != len(set(included)) or set(included) != expected:
        raise SystemExit("Le méga-menu ne reflète pas toutes les pages de l’arborescence")
    return menu


def build_shortcuts():
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    ws = wb["Parcours par besoin"]
    rows = list(ws.iter_rows(values_only=True))
    header = rows[0]
    shortcuts = []
    for raw in rows[1:]:
        row = dict(zip(header, raw))
        label = clean(row.get("Entrée / raccourci"))
        destination = clean(row.get("Destination proposée (existante dans l’arborescence)"))
        if not label or not destination or label == "Besoin complémentaire (optionnel)":
            continue
        shortcuts.append({
            "label": label,
            "destination": destination,
            "lp": clean(row.get("LP SEA existante (si connue)")),
            "priority": clean(row.get("Priorité")),
            "qualification": clean(row.get("Qualification / CTA")),
        })
    return shortcuts

def build_editorial(pages):
    editorial = {}
    for page in pages:
        pid = page["id"]
        lede = LEDE_OVERRIDES.get(pid)
        if lede is None:
            lede = default_lede(page, page["kind"])
        description = re.sub(r"\s+", " ", lede).strip()
        if len(description) > 160:
            description = description[:157].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
        editorial[pid] = {
            "h1": H1[pid],
            "lede": lede,
            "title": page["title"],
            "description": description,
            "objective": page["objective"],
        }
    return editorial

def build_data(pages):
    by_id = {p["id"]: p for p in pages}
    by_url = {p["url"]: p for p in pages}
    direct = [
        {"label": "RC pro", "id": "assurances-rc-pro"},
        {"label": "Multirisque pro", "id": "assurances-multirisque-pro"},
        {"label": "Locaux professionnels", "id": "assurances-multirisque-pro-locaux-professionnels"},
        {"label": "Protection sociale TNS", "id": "assurances-sante-prevoyance"},
        {"label": "PER individuel", "id": "assurances-epargne-retraite-per-individuel"},
        {"label": "Diagnostic", "id": "contact-diagnostic-assurances"},
    ]
    for item in direct:
        if item["id"] not in by_id:
            raise SystemExit(f"menu/direct target missing: {item['id']}")

    shortcuts = build_shortcuts()
    for item in shortcuts:
        target = by_url.get(item["destination"])
        if target is None:
            raise SystemExit(f"Raccourci sans destination dans Feuille 1: {item['destination']}")
        item["id"] = target["id"]
        # Keep column C's SEA URL verbatim; internal destinations are resolved
        # through the page id and the original column-E URL.
        item.pop("destination")

    sea_lps = [
        {"id": p["id"], "label": p.get("l4") or p.get("l3") or p.get("l2") or p.get("l1"), "url": p["lp"]}
        for p in pages if p.get("lp")
    ]
    if len(sea_lps) != 4:
        raise SystemExit(f"4 URL LP SEA attendues, {len(sea_lps)} trouvées dans la colonne J")

    menu = build_menu(pages)
    data = {
        "site": {
            "name": "Comparateur Pro",
            "shortName": "Comparateur Pro",
            "domain": "https://www.comparateurpro.fr",
            "tagline": "Mise en relation avec des assureurs partenaires",
            "year": 2026,
        },
        "topNav": [
            {"label": "Assurances", "id": "assurances"},
            {"label": "Métiers", "id": "metiers"},
            {"label": "Entreprise", "id": "entreprises"},
            {"label": "Besoin", "id": "besoins"},
            {"label": "Conseils", "id": "conseils"},
        ],
        "menu": menu,
        "direct": direct,
        "shortcuts": shortcuts,
        "seaLPs": sea_lps,
        "forms": {
            "effectifs": EFFECTIFS,
            "besoins": [{"value": v, "label": l} for v, l in NEEDS],
            "locaux": LOCAL_TYPES,
            "statuts": STATUTS,
        },
        "diagnostic": {
            "steps": [
                {"n": 1, "label": "Activité"},
                {"n": 2, "label": "Taille et statut"},
                {"n": 3, "label": "Besoins et locaux"},
                {"n": 4, "label": "Coordonnées"},
            ],
            "needs": [{"value": v, "label": l} for v, l in DIAGNOSTIC_NEEDS],
            "complementary": [{"value": v, "label": l} for v, l in DIAGNOSTIC_COMPLEMENTARY],
            "locaux": LOCAL_TYPES,
        },
        "pages": pages,
    }
    return data

def main():
    build_pages_all = build_pages()
    editorial = build_editorial(build_pages_all)
    runtime_pages = [
        {key: value for key, value in page.items() if key not in ("title", "objective")}
        for page in build_pages_all
    ]
    data = build_data(runtime_pages)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(
        "/* Arborescence exacte (colonne E), hiérarchie, raccourcis, formulaires et diagnostic. */\n"
        "/* Les contenus et métadonnées éditoriales sont utilisés à la génération. */\n"
        "window.ASSURANCE_DATA = " + payload + ";\n",
        encoding="utf-8",
    )
    (ROOT / "tools" / "editorial.json").write_text(json.dumps(editorial, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "tools" / "pages.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(runtime_pages)} pages -> {OUT} ({OUT.stat().st_size/1024:.1f} Ko), éditorial -> tools/editorial.json")


if __name__ == "__main__":
    main()
