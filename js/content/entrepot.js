(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-multirisque-pro-locaux-professionnels-entrepot"] = {
    pageId: "assurances-multirisque-pro-locaux-professionnels-entrepot",
    slug: "entrepot",
    route: "/assurances/multirisque-pro/locaux-professionnels/entrepot",
    h1: "Assurance d’un entrepôt : décrire le bâtiment, les stocks et les flux",
    accroche: "Un entrepôt concentre des biens, des opérations de manutention et des mouvements de livraison. La comparaison doit tenir compte de l’usage réel du site, pas seulement de sa surface ou de son appellation.",
    introduction: [
      "Pour une demande sur un entrepôt, séparez le bâtiment des biens qui y circulent : marchandises propres ou confiées, matériel de manutention et installations. Notez les zones de stockage, la propriété des biens, les opérations et les responsabilités prévues aux contrats.",
      "Produits, disposition et accès modifient les risques. Une fuite, un incendie ou une effraction peut toucher les stocks et les locaux ; un arrêt des expéditions relève d’un besoin distinct. Confirmez les garanties, mesures de prévention, limites et exclusions dans les documents du partenaire."
    ],
    risques: [
      { titre: "Incendie ou fumée dans la zone de stockage", detail: "Un événement peut atteindre le bâtiment, les marchandises et les installations. Décrivez les biens présents et vérifiez les conditions de prévention et de déclaration demandées par le contrat." },
      { titre: "Dégât des eaux ou infiltration", detail: "Une fuite peut détériorer des stocks situés au sol, des emballages ou des équipements. La position des biens, leur nature et l’origine du dommage peuvent influencer l’examen." },
      { titre: "Vol et accès au site", detail: "Les marchandises peuvent être stockées dans plusieurs zones ou accessibles à différents intervenants. Demandez quelles protections et circonstances de vol sont prises en compte." },
      { titre: "Accident lors d’une manutention", detail: "Un déplacement de palette ou un équipement utilisé sur le site peut causer un dommage à une personne ou à un bien tiers. Distinguez la responsabilité de l’exploitant de la couverture du matériel." },
      { titre: "Retard d’approvisionnement ou d’expédition", detail: "Un dommage qui bloque l’entrepôt peut retarder les commandes et les mouvements de stock. Vérifiez si une garantie d’exploitation traite ce scénario et quelles conditions doivent être réunies." }
    ],
    comparaison: {
      titre: "Comparer les biens stockés et l’exploitation du site",
      introduction: "Le contrat peut traiter différemment le bâtiment, les marchandises, les équipements et les biens de tiers. Demandez au partenaire de préciser chaque catégorie et son mode d’évaluation.",
      colonnes: ["Garantie à examiner", "Élément concerné", "Question à poser"],
      lignes: [
        { garantie: "Bâtiment et installations", situation: "Local, quais, équipements fixes et aménagements.", comparaison: "Qui possède les éléments et quels dommages sont visés ?" },
        { garantie: "Marchandises et stocks", situation: "Biens propres, biens confiés et marchandises en transit.", comparaison: "Quels biens sont déclarés, où sont-ils gardés et quelles limites s’appliquent ?" },
        { garantie: "Matériel de manutention", situation: "Équipements utilisés pour déplacer ou préparer les commandes.", comparaison: "Sont-ils propriété de l’entreprise, loués ou confiés ?" },
        { garantie: "Responsabilité d’exploitation", situation: "Dommage à un tiers ou à un intervenant pendant l’activité.", comparaison: "Quelles opérations, personnes et zones sont couvertes ?" },
        { garantie: "Pertes d’exploitation", situation: "Activité ralentie par un sinistre matériel garanti.", comparaison: "Quel événement déclenche la garantie et quelles conséquences sont retenues ?" }
      ],
      note: "Pour les biens de tiers, relisez les contrats de dépôt ou de logistique et vérifiez leur inclusion au contrat d’assurance."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Service Public indique qu’une société locataire doit assurer son local ; le propriétaire n’a pas cette obligation, bien qu’une couverture soit conseillée. Examinez séparément les règles des véhicules et de l’activité. Le bail ou un contrat de dépôt peut aussi fixer des exigences contractuelles, sans rendre chaque stock légalement obligatoire à assurer.",
      recommande: "Évaluez les marchandises, équipements et interruptions selon leur propriété, leur concentration et les solutions de remplacement. Comparez les valeurs, mesures de prévention et exclusions. Faites préciser si les biens confiés, stocks hors site et opérations de chargement sont inclus.",
      sources: [
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" },
        { label: "Contrat de bail commercial — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F23927" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Un dépôt qui conserve aussi des marchandises confiées",
      texte: "Une société garde ses produits et ceux de clients avant réexpédition. Elle sépare ces biens, recense ses équipements et décrit réception, stockage et sortie. Après lecture du bail et des contrats de dépôt, elle demande comment chaque catégorie est traitée."
    },
    faq: [
      { question: "Les stocks sont-ils couverts automatiquement avec l’entrepôt ?", reponse: "Pas nécessairement. Vérifiez les biens déclarés, leur propriétaire, leur lieu de conservation et les limites qui s’appliquent à chaque catégorie." },
      { question: "Comment traiter les marchandises appartenant à un client ?", reponse: "Signalez qu’il s’agit de biens confiés et examinez les contrats de dépôt ou de logistique. Demandez explicitement si la garantie les inclut." },
      { question: "L’assurance du bâtiment couvre-t-elle les pertes de commandes ?", reponse: "Pas automatiquement. Les dommages aux locaux et les conséquences d’une interruption sont distincts ; vérifiez la présence et le déclencheur d’une garantie d’exploitation." },
      { question: "Les véhicules de manutention doivent-ils être déclarés ?", reponse: "Décrivez leur usage, leur propriété et les déplacements effectués. Les règles applicables dépendent de la catégorie et de l’utilisation de l’équipement." },
      { question: "Que faut-il lire dans le bail de l’entrepôt ?", reponse: "Repérez les obligations d’assurance, les risques visés, les attestations à remettre et les responsabilités prévues pour le local et ses équipements." }
    ],
    liensInternes: [
      { label: "Voir les locaux professionnels", url: "/assurances/multirisque-pro/locaux-professionnels" },
      { label: "Comparer la multirisque professionnelle", url: "/assurances/multirisque-pro" },
      { label: "Explorer l’assurance transport et logistique", url: "/metiers/transport-logistique" },
      { label: "Voir les assurances du commerce de gros", url: "/metiers/commerce-de-gros" },
      { label: "Examiner les locaux industriels", url: "/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels" }
    ]
  };
})(window);
