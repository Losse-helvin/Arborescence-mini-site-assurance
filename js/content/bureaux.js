(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-multirisque-pro-locaux-professionnels-bureaux"] = {
    pageId: "assurances-multirisque-pro-locaux-professionnels-bureaux",
    slug: "bureaux",
    route: "/assurances/multirisque-pro/locaux-professionnels/bureaux",
    h1: "Assurance des bureaux : séparer le local, l’équipement et les missions",
    accroche: "Un bureau rassemble des personnes, du matériel et parfois des données ou des rendez-vous clients. Décrivez l’occupation des lieux et les activités menées avant d’examiner les garanties à comparer.",
    introduction: [
      "Un bureau peut être loué, détenu, partagé ou occupé ponctuellement. Le statut détermine les questions sur le bâtiment et le bail. Mobilier, informatique et aménagements forment d’autres besoins ; une mission de conseil engage une responsabilité distincte du local.",
      "Distinguez les dommages matériels des incidents d’exploitation. Une fuite peut atteindre du matériel, une fermeture perturber les rendez-vous et un visiteur subir un accident. Données numériques et erreurs de conseil ne sont pas automatiquement couvertes par l’assurance du lieu. Vérifiez garanties, exclusions et conditions de reprise."
    ],
    risques: [
      { titre: "Dégât des eaux dans l’espace de travail", detail: "Une fuite peut atteindre du matériel, des documents ou des aménagements. Identifiez ce qui appartient à l’entreprise et ce qui relève du propriétaire ou du gestionnaire du site." },
      { titre: "Incendie ou dommage aux équipements", detail: "Les postes de travail, serveurs ou appareils partagés peuvent être touchés. Vérifiez les biens déclarés, leur emplacement et les modalités d’indemnisation prévues." },
      { titre: "Accident lors d’un rendez-vous", detail: "Un client ou un intervenant peut se blesser dans les bureaux. Décrivez l’accueil du public et demandez quelle garantie de responsabilité répond à ce type de situation." },
      { titre: "Indisponibilité des locaux", detail: "Une fermeture temporaire peut empêcher les rendez-vous ou l’accès aux dossiers. Comparez les solutions de continuité et les garanties d’exploitation, si elles existent." },
      { titre: "Erreur dans une prestation intellectuelle", detail: "Un conseil, une étude ou un livrable peut susciter une réclamation indépendante d’un sinistre matériel au bureau. Ce risque nécessite l’examen de la responsabilité professionnelle." }
    ],
    comparaison: {
      titre: "Points de comparaison pour un espace de bureaux",
      introduction: "Les garanties peuvent être réparties entre plusieurs contrats. Pour éviter les angles morts, associez chaque besoin à la personne responsable et au bien concerné.",
      colonnes: ["Besoin", "Exemple", "Élément à comparer"],
      lignes: [
        { garantie: "Local occupé", situation: "Bureau loué ou espace professionnel partagé.", comparaison: "Obligations du bail, parties communes et attestations demandées." },
        { garantie: "Mobilier et équipements", situation: "Postes informatiques, mobilier, installations.", comparaison: "Biens assurés, emplacement et modalités de déclaration." },
        { garantie: "Responsabilité d’exploitation", situation: "Accident d’un visiteur ou dommage dans les locaux.", comparaison: "Accueil du public, lieux et personnes assurées." },
        { garantie: "Responsabilité professionnelle", situation: "Réclamation liée à un conseil ou à un service.", comparaison: "Activité déclarée, livrables, exclusions et frais de défense." },
        { garantie: "Continuité", situation: "Bureau temporairement inaccessible après un sinistre.", comparaison: "Événement déclencheur, frais supplémentaires et période retenue." }
      ],
      note: "La couverture des équipements ne garantit ni récupération des données ni prise en charge d’un incident numérique. Vérifiez ces besoins à part."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Service Public indique qu’une société locataire doit assurer son local ; le propriétaire n’a pas cette obligation, même si l’assurance est conseillée. En copropriété, l’article 9-1 impose au copropriétaire une responsabilité civile, occupant ou non. Vérifiez aussi les clauses du bail et les règles du métier.",
      recommande: "Faites correspondre équipements, aménagements, accueil et interruption à l’usage des bureaux. Pour le conseil, examinez la responsabilité des missions. Ne présumez pas que données, frais de défense ou pertes d’activité sont inclus.",
      sources: [
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" },
        { label: "Loi du 10 juillet 1965, article 9-1 — Légifrance", url: "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000028779136" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Un cabinet qui reçoit des clients sur rendez-vous",
      texte: "Un cabinet reçoit des clients dans un bureau loué et y conserve du matériel informatique. Il distingue accueil, équipements, bail et missions de conseil, puis demande comment une fermeture serait traitée et si les données exigent une protection distincte."
    },
    faq: [
      { question: "Le locataire d’un bureau professionnel doit-il l’assurer ?", reponse: "Service Public indique qu’une société locataire doit assurer son local. Vérifiez le texte, le statut de l’entreprise et les obligations inscrites dans le bail." },
      { question: "L’assurance des bureaux protège-t-elle mes ordinateurs ?", reponse: "Seulement si les équipements sont déclarés et inclus dans le périmètre. Vérifiez leur emplacement, leur propriété, les risques couverts et les limites." },
      { question: "La responsabilité d’exploitation couvre-t-elle une erreur de conseil ?", reponse: "Ces notions peuvent viser des situations différentes. Demandez la définition contractuelle et examinez la responsabilité professionnelle liée aux missions." },
      { question: "La garantie des biens couvre-t-elle les données perdues ?", reponse: "Ne le présumez pas. La restauration de données et les conséquences d’un incident numérique peuvent nécessiter des garanties spécifiques." },
      { question: "Quelles clauses du bail doivent être relues ?", reponse: "Recherchez les obligations d’assurance, les parties à couvrir, les attestations attendues et les responsabilités relatives au local et aux parties communes." }
    ],
    liensInternes: [
      { label: "Voir le panorama des locaux professionnels", url: "/assurances/multirisque-pro/locaux-professionnels" },
      { label: "Comparer la multirisque professionnelle", url: "/assurances/multirisque-pro" },
      { label: "Explorer les assurances des services et du conseil", url: "/metiers/services-conseil" },
      { label: "Examiner la responsabilité civile professionnelle", url: "/assurances/rc-pro" },
      { label: "Découvrir la protection sociale des salariés", url: "/assurances/sante-prevoyance" }
    ]
  };
})(window);
