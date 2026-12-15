(function (root) {
  "use strict";
  root.ASSURANCE_CONTENT = root.ASSURANCE_CONTENT || {};
  root.ASSURANCE_CONTENT["assurances-multirisque-pro"] = {
    pageId: "assurances-multirisque-pro",
    slug: "multirisque-pro",
    route: "/assurances/multirisque-pro",
    h1: "Multirisque professionnelle : vérifier ce que la formule réunit vraiment",
    accroche: "Une multirisque peut regrouper des protections différentes autour des biens et de l’activité. Le nom ne garantit pas un contenu standard : comparez les événements assurés, les limites et les options utiles à votre entreprise.",
    introduction: [
      "Le terme multirisque professionnelle désigne des contrats qui peuvent assembler plusieurs garanties, sans contenu uniforme. Une proposition peut viser le local, son contenu, la responsabilité d’exploitation ou des options ; une autre répartit ces besoins. Comparez l’inventaire des biens et des activités aux garanties décrites dans les documents.",
      "Distinguez murs, agencements, matériel, marchandises, biens confiés et biens mobiles. Valeurs déclarées, mesures de protection, délais et exclusions influencent la prise en charge. La RC professionnelle, les véhicules, la cyberprotection et la protection sociale peuvent relever d’autres contrats : ne les supposez pas inclus."
    ],
    risques: [
      { titre: "Dommage au bâtiment ou aux aménagements", detail: "Un incendie, une fuite ou un événement garanti peut toucher le local et les travaux réalisés par l’entreprise. Clarifiez qui possède le bâtiment et ce que le bail ou la copropriété demande d’assurer." },
      { titre: "Perte de matériel et de stock", detail: "Les équipements, matières premières et marchandises n’ont pas la même valeur ni le même lieu de conservation. Vérifiez les biens déclarés, leur emplacement et les limites appliquées à chaque catégorie." },
      { titre: "Vol ou effraction", detail: "Une disparition peut dépendre des circonstances, des moyens de protection et des justificatifs disponibles. Demandez les conditions prévues pour le vol, le vandalisme et les biens laissés hors des locaux." },
      { titre: "Responsabilité liée à l’exploitation", detail: "Un client, un livreur ou un visiteur peut subir un dommage dans le cadre de l’activité. Confirmez si cette responsabilité est incluse ou si elle doit faire l’objet d’une garantie séparée." },
      { titre: "Fermeture après un sinistre", detail: "Un dommage aux biens peut limiter l’accès au site ou empêcher de travailler. Une garantie de pertes d’exploitation peut être proposée, mais son déclencheur et sa durée sont contractuels." }
    ],
    comparaison: {
      titre: "Lire la multirisque garantie par garantie",
      introduction: "Demandez une liste des biens et événements couverts ; le tableau ne présume pas qu’une ligne figure dans chaque offre.",
      colonnes: ["Élément à examiner", "Situation possible", "À comparer"],
      lignes: [
        { garantie: "Incendie et événements associés", situation: "Dommage au local, au mobilier ou au matériel.", comparaison: "Définition du sinistre, biens inclus et règles d’indemnisation." },
        { garantie: "Dégâts des eaux", situation: "Fuite ou écoulement qui atteint des locaux ou des biens.", comparaison: "Recherche de fuite, origine, biens et exclusions éventuelles." },
        { garantie: "Vol et détériorations", situation: "Disparition ou dégradation de matériel et marchandises.", comparaison: "Conditions d’accès, protections exigées et plafonds par catégorie." },
        { garantie: "Responsabilité d’exploitation", situation: "Dommage causé à un tiers dans la vie de l’entreprise.", comparaison: "Personnes, lieux, activité et articulation avec la RC professionnelle." },
        { garantie: "Pertes d’exploitation", situation: "Baisse ou interruption après un événement garanti.", comparaison: "Déclencheur, période, frais admis et pièces justificatives." }
      ],
      note: "Comparez franchises, limites, exclusions et conditions de déclaration dans le contrat, pas seulement dans la brochure."
    },
    obligations: {
      titre: "Obligatoire vs recommandé",
      obligatoire: "Aucune obligation générale n’impose une multirisque au contenu uniforme. Service Public indique qu’une société locataire doit assurer son local ; d’autres obligations peuvent viser les véhicules, les professions réglementées ou le bâtiment. Confirmez que chaque garantie requise figure au contrat.",
      recommande: "Évaluez les conséquences d’un dommage aux locaux, aux biens ou à l’exploitation. Comparez les valeurs déclarées à l’inventaire et demandez si les options répondent à un scénario précis. Une couverture plus large doit correspondre au fonctionnement et aux capacités de reprise de l’entreprise.",
      sources: [
        { label: "Assurances de la société — Entreprendre.Service-Public.fr", url: "https://entreprendre.service-public.gouv.fr/vosdroits/F37365" },
        { label: "Professionnels : quelles sont les assurances obligatoires ? — Ministère de l’Économie", url: "https://www.economie.gouv.fr/entreprises/gerer-ses-ressources-humaines-et-ses-salaries/professionnels-quelles-sont-les-assurances-obligatoires" }
      ]
    },
    casPratique: {
      etiquette: "Exemple illustratif",
      titre: "Un atelier qui vend aussi des pièces en stock",
      texte: "Un atelier conserve du matériel et des pièces à vendre. Son responsable sépare équipements, marchandises, aménagements et biens appartenant aux clients. Il décrit les mesures de fermeture et l’importance de l’atelier pour l’activité, puis compare plafonds, exclusions et options sans présumer que chaque catégorie est couverte."
    },
    faq: [
      { question: "La multirisque professionnelle a-t-elle un contenu identique chez tous les assureurs ?", reponse: "Non. Les garanties, définitions, options, limites et exclusions varient. Comparez les documents contractuels et non seulement le titre de la formule." },
      { question: "La multirisque comprend-elle toujours la responsabilité civile professionnelle ?", reponse: "Pas nécessairement. Demandez si la responsabilité professionnelle et celle d’exploitation sont présentes, et vérifiez la définition de chacune." },
      { question: "La perte d’exploitation est-elle automatique ?", reponse: "Ne le présumez pas. Vérifiez si elle est incluse ou proposée en option, quel événement la déclenche et quelles conséquences elle vise." },
      { question: "Comment déclarer le matériel et les stocks ?", reponse: "Établissez un inventaire par catégorie et lieu, puis demandez comment les valeurs doivent être déclarées et mises à jour selon le contrat." },
      { question: "La multirisque remplace-t-elle les assurances obligatoires de l’activité ?", reponse: "Seulement si les garanties requises sont effectivement incluses et adaptées à l’activité. Faites confirmer le périmètre réglementaire et contractuel." }
    ],
    liensInternes: [
      { label: "Décrire le besoin pour les locaux professionnels", url: "/assurances/multirisque-pro/locaux-professionnels" },
      { label: "Examiner la responsabilité civile professionnelle", url: "/assurances/rc-pro" },
      { label: "Voir les véhicules professionnels", url: "/assurances/vehicules-pro" },
      { label: "Comparer la garantie perte d’exploitation", url: "/assurances/multirisque-pro/perte-exploitation" }
    ]
  };
})(window);
