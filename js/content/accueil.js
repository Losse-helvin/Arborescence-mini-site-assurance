(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["accueil"] = {
    pageId: "accueil",
    slug: "accueil",
    route: "/",
    h1: "Comparer les assurances professionnelles à partir de votre activité",
    accroche: "Commencez par décrire ce que vous faites, ce qui peut être endommagé et ce qui doit continuer à fonctionner. Ce parcours aide à cadrer une demande destinée à des assureurs partenaires ; il ne constitue ni une recommandation personnalisée ni une souscription.",
    introduction: [
      "Une assurance professionnelle se choisit à partir de situations concrètes, pas seulement d’un intitulé. Un conseil peut entraîner une réclamation ; un commerce doit aussi examiner le local, le stock et l’accueil du public. Si l’entreprise se déplace, précisez l’usage des véhicules. Distinguez les risques liés aux personnes, aux biens, à l’activité et aux engagements envers les clients.",
      "Les contrats ne réunissent pas les mêmes garanties : la RC professionnelle ne remplace ni l’assurance des biens ni une protection de l’interruption d’activité. Comparez des situations équivalentes et vérifiez exclusions, franchises, limites et activités déclarées. Le métier réellement exercé doit correspondre à celui décrit dans chaque proposition."
    ],
    risques: [
      { titre: "Réclamation d’un client", detail: "Un conseil incomplet, une erreur de réalisation ou un retard peut entraîner une demande de réparation. Il faut préciser la prestation concernée et distinguer le dommage au client d’une simple insatisfaction commerciale." },
      { titre: "Accident pendant l’exploitation", detail: "Un visiteur peut se blesser ou un bien appartenant à un tiers être endommagé pendant une intervention. Le contexte aide à identifier la responsabilité à examiner." },
      { titre: "Dommage aux biens", detail: "Incendie, fuite, effraction ou événement naturel peuvent toucher un local, des aménagements, du matériel ou des marchandises. La propriété des biens et leur lieu d’usage sont des informations distinctes à déclarer." },
      { titre: "Arrêt ou ralentissement d’activité", detail: "Après un sinistre matériel, l’entreprise peut devoir fermer, déplacer son activité ou engager des frais supplémentaires. Une garantie de pertes d’exploitation dépend d’un événement couvert et de modalités contractuelles à vérifier." },
      { titre: "Déplacement ou incident numérique", detail: "Un véhicule professionnel et un incident numérique sont des besoins distincts ; ne présumez pas qu’une multirisque les couvre." }
    ],
    comparaison: {
      titre: "Comparer par situation, puis par garantie",
      introduction: "Le tableau sert de grille de lecture. Les intitulés et regroupements diffèrent selon les contrats : demandez la définition, les conditions et les exclusions de chaque ligne avant de comparer les propositions.",
      colonnes: ["Garantie à examiner", "Situation visée", "À vérifier dans l’offre"],
      lignes: [
        { garantie: "Responsabilité civile professionnelle", situation: "Dommage lié à un conseil, une prestation ou une erreur déclarée.", comparaison: "Activités couvertes, dommages immatériels, exclusions et période de garantie." },
        { garantie: "Responsabilité civile d’exploitation", situation: "Accident lié à la vie quotidienne de l’entreprise, hors exécution de la prestation.", comparaison: "Personnes concernées, lieux, interventions et limites du contrat." },
        { garantie: "Biens et locaux", situation: "Dommage au bâtiment, aux aménagements, au mobilier ou au stock.", comparaison: "Biens assurés, événements garantis, valeurs déclarées et franchise." },
        { garantie: "Pertes d’exploitation", situation: "Baisse d’activité après un sinistre matériel garanti.", comparaison: "Événement déclencheur, période d’indemnisation et frais supplémentaires." }
      ],
      note: "Une ligne absente ne signifie pas que le risque est couvert ailleurs. Demandez une confirmation écrite plutôt que de vous fier au nom commercial."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Il n’existe pas une obligation unique qui impose à toute entreprise le même contrat professionnel. Le ministère de l’Économie rappelle que les obligations dépendent de l’activité et des textes applicables. Certaines professions réglementées doivent couvrir leur responsabilité ; des règles propres aux véhicules, au bâtiment, aux salariés ou à la location d’un local peuvent aussi s’appliquer. Il faut donc examiner le statut d’occupant, le métier et les engagements contractuels avant de conclure.",
      recommande: "Pour les garanties facultatives, évaluez les conséquences que l’entreprise pourrait difficilement absorber : réparation d’un bien, défense après réclamation, remplacement d’équipement ou reprise après sinistre. « Recommandé » ne signifie pas nécessaire pour tous ; le besoin dépend des actifs, des clients et des capacités de reprise.",
      sources: [
        { label: "Professionnels : quelles sont les assurances obligatoires ? — Ministère de l’Économie", url: "https://www.economie.gouv.fr/entreprises/gerer-ses-ressources-humaines-et-ses-salaries/professionnels-quelles-sont-les-assurances-obligatoires" },
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Une activité de conseil avec un bureau partagé",
      texte: "Une consultante reçoit des clients dans un bureau loué et travaille aussi à distance. Elle décrit ses missions, les informations confiées, son matériel et les conditions d’occupation. Elle compare la responsabilité liée aux conseils avec la couverture des biens et relit le bail. Cet exemple sert à clarifier les questions, sans présumer qu’un sinistre surviendra ni qu’une garantie sera proposée."
    },
    faq: [
      { question: "Une entreprise doit-elle toujours souscrire une assurance professionnelle ?", reponse: "Non. Les obligations varient selon l’activité, le statut et parfois le local ou les véhicules utilisés. Le portail officiel recense les principaux cas ; une vérification par métier reste nécessaire." },
      { question: "Une multirisque couvre-t-elle automatiquement tous mes risques ?", reponse: "Non. Le contenu varie selon les contrats. Vérifiez chaque garantie, ses événements déclencheurs, exclusions, limites et franchises au lieu de vous fier au seul nom de la formule." },
      { question: "La responsabilité civile professionnelle protège-t-elle mes biens ?", reponse: "Elle concerne la responsabilité liée à l’activité selon le contrat. Les locaux, matériels et stocks relèvent d’une analyse distincte de l’assurance des biens." },
      { question: "Que faut-il préparer avant de demander une comparaison ?", reponse: "Décrivez l’activité réellement exercée, les lieux, les biens, les véhicules professionnels, les salariés concernés et les engagements du bail ou des clients." },
      { question: "Le formulaire de mise en relation garantit-il un devis ?", reponse: "Non. Il sert à transmettre les éléments du besoin à des assureurs partenaires. Les suites, propositions et conditions dépendent des partenaires et du dossier examiné." }
    ],
    liensInternes: [
      { label: "Voir les assurances à comparer", url: "/assurances" },
      { label: "Parcourir les pages par métier", url: "/metiers" },
      { label: "Explorer les profils d’entreprise", url: "/entreprises" },
      { label: "Ouvrir le diagnostic des besoins", url: "/contact/diagnostic-assurances" }
    ]
  };
})(window);
