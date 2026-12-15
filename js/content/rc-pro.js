(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-rc-pro"] = {
    pageId: "assurances-rc-pro",
    slug: "rc-pro",
    route: "/assurances/rc-pro",
    h1: "Responsabilité civile professionnelle : comparer le périmètre, pas seulement le sigle",
    accroche: "Une réclamation peut viser un conseil, une prestation ou une erreur dans le travail confié. Décrire l’activité et les conséquences possibles aide à distinguer la RC professionnelle des autres garanties de responsabilité.",
    introduction: [
      "La responsabilité civile professionnelle vise certains dommages imputés à l’activité, dans les limites du contrat. Selon le métier, ils peuvent concerner un conseil, un livrable, une intervention ou une omission. Vérifiez les activités déclarées, les dommages couverts et les frais de défense.",
      "La RC professionnelle ne se confond pas avec la RC d’exploitation, qui peut viser d’autres circonstances de la vie de l’entreprise. La décennale relève d’un régime distinct. Pour comparer, décrivez les faits : mission confiée, action réalisée et dommage allégué."
    ],
    risques: [
      { titre: "Conseil erroné ou incomplet", detail: "Un client peut soutenir qu’une recommandation l’a conduit à une perte ou à une décision inadaptée. Vérifiez si l’activité de conseil est précisément déclarée et quels préjudices immatériels sont concernés." },
      { titre: "Erreur ou omission dans un livrable", detail: "Un document, une étude ou un paramétrage peut comporter une erreur qui entraîne une reprise ou un dommage chez le client. Le contrat doit être lu pour connaître les responsabilités et exclusions visées." },
      { titre: "Retard ou défaut d’exécution", detail: "Une prestation livrée tardivement ou incomplète peut déclencher une demande. La couverture dépend des conditions du contrat et ne doit pas être présumée pour tout différend commercial." },
      { titre: "Dommage matériel pendant la mission", detail: "Une intervention peut atteindre un équipement, un local ou un objet confié. Vérifiez si la situation relève de la RC professionnelle, de l’exploitation ou d’une garantie spécifique pour les biens confiés." },
      { titre: "Réclamation après la fin d’une mission", detail: "Le moment où le dommage survient et celui où la réclamation est formulée peuvent compter. Demandez comment le contrat traite les réclamations tardives et la continuité des garanties." }
    ],
    comparaison: {
      titre: "Comparer les responsabilités sans les confondre",
      introduction: "Les intitulés varient entre contrats. Demandez au partenaire de décrire les situations couvertes et la relation entre garanties, en particulier lorsqu’une même intervention peut relever de plusieurs catégories.",
      colonnes: ["Garantie à examiner", "Exemple de situation", "Point contractuel à lire"],
      lignes: [
        { garantie: "RC professionnelle", situation: "Erreur, omission ou dommage lié à la prestation déclarée.", comparaison: "Activités exactes, dommages couverts, exclusions et frais de défense." },
        { garantie: "RC exploitation", situation: "Accident lié aux locaux ou au fonctionnement courant.", comparaison: "Lieux, visiteurs, opérations et articulation avec la RC professionnelle." },
        { garantie: "Biens confiés", situation: "Objet d’un client manipulé ou conservé pendant une mission.", comparaison: "Biens admis, conditions de garde et exclusions spécifiques." },
        { garantie: "Garantie décennale", situation: "Désordres relevant de la responsabilité du constructeur après réception.", comparaison: "Activités de construction déclarées et champ légal applicable." }
      ],
      note: "Seuls le contrat, ses conditions et ses avenants précisent la couverture souscrite."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "La RC professionnelle n’est pas une obligation générale identique pour toutes les entreprises. Le ministère de l’Économie indique que l’obligation découle de certains textes réglementant des activités, notamment dans des secteurs réglementés. Pour le bâtiment, la décennale est une obligation distincte qui ne doit pas être assimilée à la RC professionnelle courante. Vérifiez la règle auprès du texte officiel applicable à votre métier et, le cas échéant, de l’organisme professionnel concerné.",
      recommande: "Sans obligation légale, une entreprise peut comparer cette protection face aux réclamations liées aux prestations. Un client peut aussi l’exiger par contrat : distinguez cette clause de la loi et vérifiez que les missions réelles sont déclarées.",
      sources: [
        { label: "Professionnels : quelles sont les assurances obligatoires ? — Ministère de l’Économie", url: "https://www.economie.gouv.fr/entreprises/gerer-ses-ressources-humaines-et-ses-salaries/professionnels-quelles-sont-les-assurances-obligatoires" },
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Un cabinet qui remet une étude à son client",
      texte: "Un cabinet remet une analyse à un client, qui estime ensuite qu’une information manquait. Pour comparer une RC professionnelle, le cabinet décrit le conseil fourni, ses livrables et les étapes de validation. L’exemple sert à questionner le contrat sans préjuger de la responsabilité ou d’une indemnisation."
    },
    faq: [
      { question: "La RC professionnelle est-elle obligatoire pour toutes les entreprises ?", reponse: "Non. L’obligation dépend notamment du métier et des textes qui l’encadrent. Consultez une source officielle correspondant à l’activité réellement exercée." },
      { question: "La RC professionnelle et la RC exploitation sont-elles identiques ?", reponse: "Non nécessairement. Elles peuvent viser des circonstances différentes. Demandez au partenaire une définition écrite et des exemples de ce que chaque garantie prend en charge." },
      { question: "La RC pro couvre-t-elle automatiquement un retard de prestation ?", reponse: "Il ne faut pas le présumer. Les conséquences d’un retard et les différends contractuels dépendent du contrat, de ses exclusions et des faits déclarés." },
      { question: "La décennale remplace-t-elle la RC professionnelle dans le bâtiment ?", reponse: "Non. La garantie décennale concerne certains dommages de construction après réception ; d’autres responsabilités et périodes peuvent relever d’autres garanties." },
      { question: "Quelles informations fournir pour une comparaison ?", reponse: "Décrivez le métier, les missions, les clients, les biens confiés, les lieux d’intervention et les exigences d’assurance des contrats clients." }
    ],
    liensInternes: [
      { label: "Voir les assurances de l’activité professionnelle", url: "/assurances/activite-professionnelle" },
      { label: "Découvrir l’assurance construction", url: "/assurances/construction" },
      { label: "Explorer les métiers des services et du conseil", url: "/metiers/services-conseil" },
      { label: "Consulter le guide des assurances obligatoires", url: "/conseils/assurances-obligatoires" }
    ]
  };
})(window);
