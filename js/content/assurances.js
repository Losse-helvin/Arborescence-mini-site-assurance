(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances"] = {
    pageId: "assurances",
    slug: "assurances",
    route: "/assurances",
    h1: "Assurances à comparer : relier chaque garantie à un besoin réel",
    accroche: "Responsabilité, biens, mobilité et protection des personnes ne répondent pas aux mêmes situations. Commencez par la question à résoudre, puis regardez les garanties proposées par les assureurs partenaires.",
    introduction: [
      "Un catalogue devient plus lisible lorsqu’il part des risques à traiter. La responsabilité concerne certains dommages causés à autrui ; l’assurance des biens vise notamment les locaux, équipements ou stocks. Véhicules, protection sociale et pertes d’exploitation répondent à d’autres besoins, selon les conditions du contrat.",
      "Les garanties peuvent être réunies ou réparties entre plusieurs contrats, avec des intitulés différents. Comparez les situations couvertes, les personnes et lieux concernés, les franchises, les plafonds, les exclusions et les démarches après sinistre. La documentation contractuelle reste la référence."
    ],
    risques: [
      { titre: "Confondre les responsabilités", detail: "Une erreur dans une prestation et un accident survenu dans les locaux n’ont pas nécessairement le même traitement. Identifier le moment et le lien avec l’activité évite de comparer des garanties de portée différente." },
      { titre: "Sous-décrire les biens", detail: "Un inventaire incomplet peut laisser de côté des outils, aménagements, équipements informatiques ou marchandises. Distinguez les biens possédés, loués, confiés et conservés hors du site principal." },
      { titre: "Laisser un véhicule hors périmètre", detail: "Un déplacement effectué pour le compte de l’entreprise peut relever d’un usage professionnel à signaler. Vérifiez le véhicule, les conducteurs autorisés et les déplacements réellement effectués." },
      { titre: "Oublier une interruption", detail: "Un dommage matériel peut empêcher l’accès au site ou réduire la capacité de produire. Vérifiez si une garantie d’exploitation est proposée, quel événement la déclenche et quels frais elle peut viser." },
      { titre: "Croire que le nom d’une offre suffit", detail: "Une formule dite complète conserve des limites et exclusions. Vérifiez que chaque activité, implantation et bien concerné apparaît dans le périmètre déclaré." }
    ],
    comparaison: {
      titre: "Repères pour comparer les grandes familles",
      introduction: "Cette grille ne classe pas les produits et ne suppose pas qu’une garantie soit incluse. Elle aide à poser les mêmes questions sur des propositions qui peuvent employer des termes différents.",
      colonnes: ["Famille à examiner", "Question de départ", "Éléments du contrat"],
      lignes: [
        { garantie: "Responsabilité professionnelle", situation: "Quel dommage un client pourrait-il attribuer à la prestation ?", comparaison: "Activités assurées, responsabilité couverte, exclusions et défense." },
        { garantie: "Biens de l’entreprise", situation: "Quels locaux, équipements ou stocks doivent être protégés ?", comparaison: "Propriétaire ou locataire, valeurs déclarées, événements et franchises." },
        { garantie: "Véhicules professionnels", situation: "Quels véhicules sont utilisés pour l’activité ?", comparaison: "Responsabilité obligatoire, usages et garanties facultatives." },
        { garantie: "Protection des personnes", situation: "Quels besoins concernent le dirigeant ou les salariés ?", comparaison: "Population couverte, garanties, conditions et documents applicables." },
        { garantie: "Continuité de l’activité", situation: "Comment un sinistre couvert peut-il réduire l’exploitation ?", comparaison: "Déclencheur, durée, frais admissibles et méthode d’évaluation." }
      ],
      note: "Des garanties complémentaires peuvent se recouper. Demandez au partenaire de préciser le contrat concerné et l’articulation entre les protections, plutôt que de supposer qu’une double souscription se cumule."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Le ministère de l’Économie indique que la souscription professionnelle n’est pas toujours obligatoire : elle dépend de l’entreprise et de l’activité. Des obligations ciblées concernent notamment certaines professions réglementées, les véhicules utilisés, des métiers du bâtiment ou la situation de locataire d’un local. Une page de panorama ne suffit donc pas à statuer sur un cas individuel ; le texte applicable au métier, le statut d’occupation et le contrat doivent être vérifiés.",
      recommande: "Pour les garanties facultatives, la pertinence dépend du dommage que l’entreprise ne pourrait pas absorber sereinement : remplacement d’un équipement, indemnisation d’un tiers, frais de défense ou maintien des charges pendant une fermeture. Recommander une protection ne revient pas à dire qu’elle convient à tous ; faites préciser le risque visé et les limites avant toute décision.",
      sources: [
        { label: "Professionnels : quelles sont les assurances obligatoires ? — Ministère de l’Économie", url: "https://www.economie.gouv.fr/entreprises/gerer-ses-ressources-humaines-et-ses-salaries/professionnels-quelles-sont-les-assurances-obligatoires" },
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Une entreprise qui vend et installe du matériel",
      texte: "Une petite entreprise fournit des équipements, les livre puis intervient parfois chez le client. Elle distingue le dommage lié à une installation, celui qui toucherait un stock entreposé, et l’accident survenu pendant une livraison. Cette description l’aide à demander séparément des éclaircissements sur la responsabilité, les biens et l’usage des véhicules. Elle compare ensuite les exclusions et les activités déclarées, sans supposer qu’un seul produit répondra à toutes les situations."
    },
    faq: [
      { question: "Existe-t-il une formule professionnelle obligatoire pour toutes les entreprises ?", reponse: "Non. Les obligations dépendent de l’activité, de certains biens ou véhicules et du statut d’occupation des locaux. Consultez le texte officiel correspondant à votre situation." },
      { question: "Peut-on réunir plusieurs garanties dans un contrat ?", reponse: "Certaines offres regroupent plusieurs protections, mais leurs périmètres restent contractuels. Comparez les définitions et exclusions de chaque garantie, même lorsqu’elles figurent dans la même formule." },
      { question: "Une responsabilité civile couvre-t-elle les pertes d’exploitation ?", reponse: "Pas automatiquement. Les dommages causés à des tiers et les conséquences d’une interruption sont des sujets distincts ; vérifiez si une garantie spécifique est proposée." },
      { question: "Quels documents aident à préparer une comparaison ?", reponse: "Préparez une description de l’activité, des locaux, des biens et des véhicules, ainsi que les contrats ou clauses déjà applicables. Ces éléments permettent de poser des questions précises." },
      { question: "Le parcours garantit-il qu’un assureur partenaire acceptera la demande ?", reponse: "Non. Le parcours transmet un besoin pour examen. La disponibilité d’une offre, ses garanties et ses conditions dépendent de l’analyse du partenaire." }
    ],
    liensInternes: [
      { label: "Explorer les assurances de l’activité professionnelle", url: "/assurances/activite-professionnelle" },
      { label: "Voir la protection sociale", url: "/assurances/protection-sociale" },
      { label: "Comparer les solutions d’épargne et de retraite", url: "/assurances/epargne-retraite" },
      { label: "Lire le guide sur les assurances obligatoires", url: "/conseils/assurances-obligatoires" }
    ]
  };
})(window);
