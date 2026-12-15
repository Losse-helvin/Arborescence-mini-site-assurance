(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-construction"] = {
    pageId: "assurances-construction",
    slug: "construction",
    route: "/assurances/construction",
    h1: "Assurances construction : identifier le rôle de chaque intervenant",
    accroche: "Un chantier engage des acteurs et des responsabilités différents selon les travaux, les contrats et le moment du dommage. Commencez par situer votre rôle avant de comparer les garanties proposées.",
    introduction: [
      "Les assurances de construction répondent à des risques différents. La décennale concerne certains constructeurs et les dommages relevant du régime légal après réception. La dommages-ouvrage concerne le maître d’ouvrage. Les dommages en cours de travaux, les biens du chantier et les tiers appellent une analyse distincte.",
      "Décrivez les travaux, votre rôle contractuel, l’activité exécutée et la phase du chantier. Techniques, ouvrages, sous-traitance et date d’ouverture peuvent compter. Une attestation décennale ne prouve pas que les dommages en cours de chantier ou les biens de l’entreprise sont couverts."
    ],
    risques: [
      { titre: "Désordre grave après réception", detail: "Une fissure ou un défaut peut affecter la solidité de l’ouvrage ou le rendre impropre à sa destination. La garantie décennale s’applique selon les conditions légales et les travaux déclarés." },
      { titre: "Dommage matériel pendant les travaux", detail: "Un événement peut endommager l’ouvrage en cours, des matériaux ou des équipements avant réception. Identifiez qui en assume la garde et quelle garantie pourrait répondre." },
      { titre: "Dommage à un tiers sur le chantier", detail: "Une intervention peut atteindre un bâtiment voisin, un véhicule ou une personne. La responsabilité et les garanties applicables dépendent des circonstances et des contrats concernés." },
      { titre: "Dommage aux existants", detail: "Des travaux sur un bâtiment existant peuvent affecter des éléments déjà en place. Demandez si les contrats proposés abordent séparément ces biens et quelles exclusions s’appliquent." },
      { titre: "Rôle mal déclaré ou activité absente", detail: "Une entreprise peut exercer plusieurs métiers ou sous-traiter une partie des travaux. Vérifiez que les activités, techniques et rôles figurent dans les documents d’assurance." }
    ],
    comparaison: {
      titre: "Comparer les protections selon le moment et le rôle",
      introduction: "Le tableau distingue les besoins ; vérifiez séparément la règle applicable à chaque rôle et opération.",
      colonnes: ["Protection à examiner", "Situation concernée", "Vérification prioritaire"],
      lignes: [
        { garantie: "Responsabilité décennale", situation: "Dommage grave relevant de la responsabilité du constructeur après réception.", comparaison: "Activités et travaux déclarés, date d’ouverture et attestation." },
        { garantie: "Dommages-ouvrage", situation: "Maître d’ouvrage souhaitant la réparation des dommages relevant de la décennale.", comparaison: "Rôle du souscripteur, opération et conditions prévues par le texte." },
        { garantie: "Tous risques chantier", situation: "Dommage matériel pendant la réalisation, selon le contrat.", comparaison: "Ouvrage, matériaux, période, intervenants et exclusions." },
        { garantie: "Responsabilité civile professionnelle", situation: "Dommage lié à une prestation ou à une faute professionnelle.", comparaison: "Activités, tiers concernés, dommages et frais de défense." },
        { garantie: "Dommages aux existants", situation: "Atteinte à des parties déjà construites pendant les travaux.", comparaison: "Biens visés, limites et articulation avec les autres contrats." }
      ],
      note: "Les périmètres varient. Faites confirmer chaque opération et relisez les attestations avant les travaux."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Service Public indique que les constructeurs professionnels concernés doivent souscrire la décennale avant les travaux. Le maître d’ouvrage doit souscrire la dommages-ouvrage avant le chantier, avec des exceptions, notamment pour un particulier construisant pour lui-même ou sa famille et les personnes morales de droit public. Le traitement des sous-traitants diffère : vérifiez le rôle et le texte applicable.",
      recommande: "Pour le chantier, les matériaux, les existants et les tiers, comparez les risques et les contrats de chaque partie. Faites préciser les exclusions et les activités assurées avant toute intervention.",
      sources: [
        { label: "Garantie décennale des constructeurs — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F2034" },
        { label: "Assurance dommages-ouvrage — Service-Public.fr", url: "https://www.service-public.gouv.fr/particuliers/vosdroits/F2032" },
        { label: "Professionnels : quelles sont les assurances obligatoires ? — Ministère de l’Économie", url: "https://www.economie.gouv.fr/entreprises/gerer-ses-ressources-humaines-et-ses-salaries/professionnels-quelles-sont-les-assurances-obligatoires" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Une entreprise qui intervient sur un bâtiment existant",
      texte: "Une entreprise intervient sur un bâtiment occupé. Elle décrit les tâches, les ouvrages, les biens existants proches et son rôle contractuel. Elle vérifie que l’attestation correspond aux activités confiées et demande qui souscrit les garanties relevant du maître d’ouvrage. La qualification des travaux reste à vérifier pour l’opération."
    },
    faq: [
      { question: "La décennale concerne-t-elle tous les intervenants d’un chantier ?", reponse: "Non. Service Public rattache l’obligation au constructeur dont la responsabilité décennale peut être engagée et décrit le traitement des sous-traitants. Vérifiez le rôle exact." },
      { question: "La décennale couvre-t-elle les dommages survenus pendant les travaux ?", reponse: "Elle concerne les dommages relevant du régime décennal après réception. Les dommages en cours de chantier doivent être examinés au regard d’autres garanties." },
      { question: "Qui doit souscrire l’assurance dommages-ouvrage ?", reponse: "Le maître d’ouvrage est concerné, avec des exceptions prévues pour certaines situations, dont le particulier qui construit pour lui-même ou sa famille. Consultez la fiche officielle." },
      { question: "Une attestation décennale suffit-elle pour tous les métiers ?", reponse: "Non. Les activités et travaux déclarés doivent correspondre à l’opération. Lisez l’attestation et demandez confirmation pour toute activité ou technique concernée." },
      { question: "Que comparer avant l’ouverture d’un chantier ?", reponse: "Vérifiez l’identité des intervenants, les activités couvertes, les dates, les ouvrages, les dommages aux existants et la répartition des assurances entre les parties." }
    ],
    liensInternes: [
      { label: "Voir la page dédiée à l’assurance décennale", url: "/assurances/construction/decennale" },
      { label: "Examiner la responsabilité civile professionnelle", url: "/assurances/rc-pro" },
      { label: "Comparer la multirisque professionnelle", url: "/assurances/multirisque-pro" },
      { label: "Découvrir les métiers du BTP", url: "/metiers/btp" }
    ]
  };
})(window);
