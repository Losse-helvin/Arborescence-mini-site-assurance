(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-multirisque-pro-locaux-professionnels"] = {
    pageId: "assurances-multirisque-pro-locaux-professionnels",
    slug: "locaux-professionnels",
    route: "/assurances/multirisque-pro/locaux-professionnels",
    h1: "Assurance des locaux professionnels : commencer par le statut du lieu",
    accroche: "Propriétaire, locataire ou copropriétaire : le rôle de l’entreprise change les vérifications à mener. Décrivez le bâtiment, son contenu et les clauses applicables avant de comparer les garanties.",
    introduction: [
      "Assurer un local ne concerne pas uniquement les murs. Le besoin peut porter sur les aménagements, le mobilier, les équipements, les stocks ou la responsabilité d’occupation. Précisez qui possède et occupe le lieu, s’il est en copropriété et ce que prévoit le bail.",
      "Une fuite, un incendie ou une effraction peut toucher des biens différents ou rendre le site inutilisable. Garanties, franchises et biens assurés varient selon les contrats. La protection du local ne remplace pas automatiquement la RC professionnelle, l’assurance des véhicules ou les pertes d’exploitation."
    ],
    risques: [
      { titre: "Dommage au bâtiment", detail: "Les murs et installations fixes peuvent être endommagés. Distinguez ce que le propriétaire assure de ce que le bail exige du locataire." },
      { titre: "Atteinte aux aménagements et équipements", detail: "Une installation ajoutée par l’entreprise, le mobilier ou le matériel informatique peut avoir un propriétaire différent de celui des murs. Identifiez les biens et leur valeur déclarée." },
      { titre: "Propagation vers des tiers", detail: "Un sinistre peut atteindre des voisins ou des parties communes. Vérifiez la responsabilité civile et les recours prévus." },
      { titre: "Vol, effraction ou vandalisme", detail: "Le contenu du site peut être exposé selon son emplacement et ses conditions d’accès. Demandez quelles mesures de protection sont requises et quels biens sont plafonnés." },
      { titre: "Local inutilisable", detail: "Une fermeture peut déplacer l’activité et entraîner des frais supplémentaires. Examinez séparément les conditions d’une garantie de pertes d’exploitation, si elle est proposée." }
    ],
    comparaison: {
      titre: "Séparer le bâtiment, le contenu et la responsabilité",
      introduction: "Demandez qui est assuré pour chaque poste et sous quelles conditions ; les offres peuvent regrouper ou séparer ces garanties.",
      colonnes: ["Poste", "Risque à décrire", "Point à vérifier"],
      lignes: [
        { garantie: "Bâtiment et parties fixes", situation: "Dommage matériel au local ou aux installations.", comparaison: "Propriétaire assuré, obligations de l’occupant et partage prévu au bail." },
        { garantie: "Aménagements du locataire", situation: "Travaux, cloisons, enseigne ou agencements financés par l’entreprise.", comparaison: "Propriété, valeur déclarée et conditions de remise en état." },
        { garantie: "Mobilier, matériel et stock", situation: "Biens utilisés ou entreposés dans les lieux.", comparaison: "Inventaire, événements couverts, limites par bien et franchise." },
        { garantie: "Responsabilité civile d’occupation", situation: "Dommage causé au bailleur, aux voisins ou aux parties communes.", comparaison: "Étendue de responsabilité et garanties de recours." },
        { garantie: "Pertes d’exploitation", situation: "Activité réduite après un dommage matériel couvert.", comparaison: "Déclencheur, durée, frais et justificatifs attendus." }
      ],
      note: "Relisez le bail et l’attestation. Celle-ci ne prouve pas seule que biens, montants et risques correspondent aux clauses."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Service Public indique qu’une société locataire doit assurer son local ; le propriétaire n’a pas cette obligation, même si l’assurance est conseillée. En copropriété, l’article 9-1 impose au copropriétaire une responsabilité civile, occupant ou non. Cette règle ne couvre pas automatiquement tous les biens.",
      recommande: "Évaluez les biens à votre charge, le coût de remise en état et la dépendance de l’activité au lieu. Comparez le contenu, les aménagements, les recours et l’interruption, puis vérifiez les attestations demandées au bail.",
      sources: [
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" },
        { label: "Loi du 10 juillet 1965, article 9-1 — Légifrance", url: "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000028779136" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Une entreprise locataire dans un immeuble partagé",
      texte: "Une entreprise loue un local dans un immeuble partagé. Elle distingue murs, aménagements et matériel, relit le bail et demande quelles attestations remettre. Elle vérifie aussi les clauses sur les voisins et parties communes, puis décrit les frais possibles si l’accès devenait impossible."
    },
    faq: [
      { question: "Le propriétaire et le locataire assurent-ils les mêmes biens ?", reponse: "Pas nécessairement. Le propriétaire et l’entreprise peuvent avoir des intérêts différents. Identifiez les murs, les aménagements et le contenu, puis vérifiez qui doit assurer chaque poste." },
      { question: "Un local professionnel loué doit-il être assuré ?", reponse: "Service Public indique qu’une société locataire doit assurer son local. Le contrat, le statut de l’entreprise et la situation du bâtiment doivent être vérifiés." },
      { question: "La copropriété crée-t-elle une obligation spécifique ?", reponse: "Oui pour la responsabilité civile du copropriétaire, occupant ou non, selon l’article 9-1 de la loi de 1965. Cela ne décrit pas à lui seul l’assurance des biens." },
      { question: "La couverture des locaux inclut-elle le stock ?", reponse: "Ne le présumez pas. Vérifiez que les marchandises, leur emplacement, leur valeur et les événements couverts apparaissent dans les documents contractuels." },
      { question: "Quel lien y a-t-il entre local et pertes d’exploitation ?", reponse: "Une fermeture peut avoir des conséquences distinctes du dommage matériel. Demandez si une garantie spécifique existe et quel événement peut la déclencher." }
    ],
    liensInternes: [
      { label: "Comparer la multirisque professionnelle", url: "/assurances/multirisque-pro" },
      { label: "Voir les locaux commerciaux", url: "/assurances/multirisque-pro/locaux-professionnels/local-commercial" },
      { label: "Examiner les besoins d’un entrepôt", url: "/assurances/multirisque-pro/locaux-professionnels/entrepot" },
      { label: "Consulter l’assurance des bureaux", url: "/assurances/multirisque-pro/locaux-professionnels/bureaux" },
      { label: "Voir l’assurance des locaux industriels", url: "/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels" }
    ]
  };
})(window);
