(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-activite-professionnelle"] = {
    pageId: "assurances-activite-professionnelle",
    slug: "activite-professionnelle",
    route: "/assurances/activite-professionnelle",
    h1: "Assurer son activité professionnelle : cartographier les risques de l’entreprise",
    accroche: "Le métier exercé, les lieux, les clients et les moyens de travail changent la nature des risques. Décrivez comment l’activité se déroule avant de choisir les garanties à faire examiner.",
    introduction: [
      "Deux entreprises comparables peuvent avoir des besoins différents si l’une conseille à distance et l’autre accueille du public, stocke des marchandises ou intervient chez des clients. Décrivez le parcours réel : commande, prestation, livraison, déplacement et traitement des données. Pour chaque étape, demandez quel dommage pourrait toucher un tiers, les biens ou la continuité du service.",
      "Aucune formule ne remplace la description exacte de l’activité. Signalez les tâches secondaires, la sous-traitance, les interventions chez des clients et les évolutions prévues. Relisez les conditions particulières et exclusions avec le partenaire avant de choisir."
    ],
    risques: [
      { titre: "Activité déclarée trop générale", detail: "Une étiquette comme services ou commerce peut masquer une intervention, une livraison ou un conseil spécialisé. Décrivez les gestes accomplis et les lieux concernés." },
      { titre: "Erreur dans une prestation", detail: "Une recommandation, une conception ou une exécution peut provoquer une perte ou un dommage chez un client. Identifiez les conséquences possibles et les pièces qui prouvent le périmètre de mission." },
      { titre: "Dommage pendant une intervention", detail: "Un outil, un déplacement ou une opération chez un tiers peut endommager un bien sans que le dommage provienne du résultat final. La situation peut relever d’une garantie distincte de la responsabilité professionnelle." },
      { titre: "Perte d’un outil ou d’un stock", detail: "Le matériel mobile, les biens prêtés ou les marchandises conservées chez un tiers ne se confondent pas avec le mobilier du siège. Repérez la propriété, le lieu et le mode de transport." },
      { titre: "Dépendance à une ressource essentielle", detail: "Une panne, un dommage au site ou l’indisponibilité d’un équipement peut ralentir la production ou le service. Notez les solutions de remplacement et les coûts qui continueraient pendant l’interruption." }
    ],
    comparaison: {
      titre: "Relier l’activité aux garanties à examiner",
      introduction: "Chaque ligne pose une question différente. Une même offre peut combiner plusieurs réponses, mais il faut confirmer que l’opération et le lieu décrits entrent dans le champ du contrat.",
      colonnes: ["Étape de l’activité", "Garantie à examiner", "Question de comparaison"],
      lignes: [
        { garantie: "Conseil ou prestation", situation: "Responsabilité civile professionnelle.", comparaison: "Les actes, livrables et dommages immatériels sont-ils décrits ?" },
        { garantie: "Accueil et exploitation", situation: "Responsabilité civile d’exploitation.", comparaison: "Les lieux, visiteurs et opérations courantes sont-ils concernés ?" },
        { garantie: "Production et stockage", situation: "Assurance des biens et équipements.", comparaison: "Les biens confiés, nomades ou conservés hors site sont-ils inclus ?" },
        { garantie: "Déplacement professionnel", situation: "Assurance des véhicules utilisés pour l’activité.", comparaison: "L’usage, les conducteurs et les marchandises transportées sont-ils déclarés ?" },
        { garantie: "Reprise après incident", situation: "Garantie de pertes d’exploitation à examiner.", comparaison: "Quel dommage matériel déclenche l’indemnisation et quels frais sont visés ?" }
      ],
      note: "La réponse dépend de la définition contractuelle. Demandez que toute activité exclue soit expliquée avant de comparer."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "L’obligation dépend du secteur et du statut. Certains textes visent des professions réglementées, la responsabilité décennale, les véhicules ou le local loué par une société. Vérifiez la règle correspondant au métier exact et à la situation de l’entreprise.",
      recommande: "Pour les autres risques, évaluez ce qui serait difficile à absorber : perte de matériel, dommage à un client, frais de remise en route ou interruption. Reliez toute couverture envisagée à un scénario concret et aux conditions proposées.",
      sources: [
        { label: "Professionnels : quelles sont les assurances obligatoires ? — Ministère de l’Économie", url: "https://www.economie.gouv.fr/entreprises/gerer-ses-ressources-humaines-et-ses-salaries/professionnels-quelles-sont-les-assurances-obligatoires" },
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Une activité de maintenance qui alterne atelier et site client",
      texte: "Une entreprise entretient des équipements dans son atelier et chez des clients. Elle distingue les outils transportés, les biens confiés, les dommages possibles en intervention et l’effet d’une panne de l’atelier. Elle demande comment ces situations sont traitées et quelles activités doivent figurer au contrat."
    },
    faq: [
      { question: "La même assurance convient-elle à toutes les activités professionnelles ?", reponse: "Non. Les opérations, les lieux, les biens et les responsabilités varient. Il faut décrire le travail réel, y compris les interventions annexes, afin d’examiner un périmètre adapté." },
      { question: "Dois-je déclarer une activité secondaire ?", reponse: "Oui, décrivez les opérations réellement réalisées et demandez comment elles figurent au contrat. Une activité absente des documents peut créer une incertitude sur la garantie." },
      { question: "La responsabilité professionnelle protège-t-elle le matériel ?", reponse: "Pas automatiquement. La responsabilité envers un tiers et les dommages subis par les outils ou les stocks sont des sujets de couverture distincts." },
      { question: "Une activité exercée chez un client change-t-elle la demande ?", reponse: "Elle peut changer les lieux, les tiers exposés et les opérations déclarées. Précisez les interventions, les biens confiés et les déplacements associés." },
      { question: "Que comparer en priorité dans une proposition ?", reponse: "Vérifiez d’abord les activités couvertes, les événements garantis, les exclusions, les franchises, les limites et la procédure de déclaration. Comparez des périmètres équivalents." }
    ],
    liensInternes: [
      { label: "Examiner la responsabilité civile professionnelle", url: "/assurances/rc-pro" },
      { label: "Comparer la multirisque professionnelle", url: "/assurances/multirisque-pro" },
      { label: "Voir l’assurance des véhicules professionnels", url: "/assurances/vehicules-pro" },
      { label: "Découvrir la cyberassurance", url: "/assurances/cyber" },
      { label: "Consulter la protection juridique", url: "/assurances/protection-juridique" }
    ]
  };
})(window);
