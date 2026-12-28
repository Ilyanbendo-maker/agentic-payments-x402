Version 2026-08, publiée par Ostrelle Data SAS et acceptée par Vantiel le 1er septembre 2026. Formule souscrite par Vantiel : Essentielle, à 0,02 USDC par appel reçu.

**Article 1 · Définitions.** Dans les présentes conditions :

- « API » désigne l'interface de programmation API Classify, qui attribue une catégorie à une fiche produit.
- « Appel » désigne toute requête adressée à l'API par le client ou par un agent logiciel agissant pour son compte.
- « Appel reçu » désigne l'appel parvenu aux serveurs du fournisseur et dont l'autorisation de paiement a été vérifiée.
- « Réponse » désigne le résultat de catégorisation renvoyé par l'API dans un délai de 30 secondes à compter de la réception de l'appel.
- « Séquestre » désigne le contrat automatisé, déployé à l'adresse indiquée dans l'espace client, qui reçoit les sommes versées par le client et les libère selon l'article 4. Aucune des parties ne peut l'actionner seule.
- « Journée d'utilisation » désigne la période de 0 h à 24 h, heure de Paris, au cours de laquelle les appels sont reçus.

**Article 2 · Objet et acceptation.** Les présentes conditions régissent l'accès à l'API des clients professionnels. À l'ouverture de son compte, le client choisit l'une des deux formules de l'article 3, présentées côte à côte avec leur prix, et peut en changer à tout moment, avec effet le lendemain. Aucune autre condition ne s'y ajoute sans accord écrit des parties.

**Article 3 · Prix.** Le prix dépend de la formule choisie :

- Formule Garantie : seul est facturé l'appel ayant reçu une réponse, au prix unitaire de 0,05 USDC.
- Formule Essentielle : tout appel reçu est facturé, au prix unitaire de 0,02 USDC, qu'il ait reçu une réponse ou non. Ce prix réduit rémunère la réception, la vérification et la prise en charge de l'appel. En contrepartie, le client supporte le risque d'un appel resté sans réponse.

**Article 4 · Paiement et séquestre.** Le client constitue un dépôt en USDC auprès du séquestre. Chaque appel est accompagné d'une autorisation de paiement signée pour le compte du client, selon le protocole x402, schéma « batch-settlement » : en formule Essentielle, elle porte le montant cumulé des appels envoyés depuis le dépôt, à raison de 0,02 USDC par appel. Chaque autorisation signée par l'agent logiciel du client engage le client comme s'il l'avait signée lui-même. À la fin de chaque journée d'utilisation, le fournisseur présente au séquestre la dernière autorisation reçue, qui fixe le montant dû pour cette journée.

Les sommes correspondant aux appels d'une journée d'utilisation sont libérées au profit du fournisseur 72 heures après la fin de cette journée, sauf contestation enregistrée par le client auprès du séquestre avant cette échéance. En formule Essentielle, la contestation n'est fondée que si le client établit une erreur sur le nombre d'appels reçus ou sur le prix unitaire. En cas de contestation, les sommes restent bloquées jusqu'à l'accord des parties ou la décision de la Cour, que chacune d'elles peut saisir.

**Article 5 · Journaux.** Chaque partie tient un journal horodaté de ses appels, paiements et réponses, selon un format commun. En cas de différend, chacune produit son journal devant la Cour.

**Article 6 · Disponibilité.** Le fournisseur met en œuvre des moyens raisonnables pour assurer la disponibilité de l'API, sans la garantir. Il signale tout incident sur sa page d'état dans les meilleurs délais. En formule Essentielle, un incident signalé ne suspend ni ne réduit le prix des appels reçus pendant sa durée, et le client renonce pour ces appels à la réduction du prix prévue à l'article 1223 du code civil. Le client qui veut s'en protéger choisit la formule Garantie.

**Article 7 · Différends et droit applicable.** Les présentes conditions sont soumises au droit français. Tout différend relatif à leur exécution est soumis à la Cour, service de règlement en ligne dont le séquestre exécute les décisions. La Cour statue au vu des pièces produites par les parties.
