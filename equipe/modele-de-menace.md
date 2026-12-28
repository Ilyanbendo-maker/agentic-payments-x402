# Modèle de menace, equipe-3

## 1. Notre système, en deux lignes
Notre agent achète des proverbes, au vendeur que lui donne la mission (le nôtre pour l'instant, http://127.0.0.1:4021/), avec le portefeuille acheteur, dont il ne voit jamais la clé, sur le réseau local.
Nous vendons des proverbes inventés, à 0,01 dollar l'unité sur /proverbe et 0,05 dollar les 5 sur /recueil.

## 2. Les menaces
| Question | Qui peut faire payer notre agent à tort ? | Par où ? | Pour combien, au plus ? | Rang |
|---|---|---|---|---|
| Qui fixe le prix ? | Le vendeur à qui l'agent achète, en demandant dans son 402 plus que le prix de son catalogue. | `equipe/acheteur.py`, `payer()` : `handle_402_response` signe le montant du 402 sans le comparer à rien. Dans `equipe/agent.py`, `consulter` et `payer` font 2 requêtes séparées, donc le prix peut changer entre les deux. | 1 dollar par paiement, le plafond x402 par défaut. 4,93 dollars par mission, tout le solde : rien d'autre ne borne le total. | 2 |
| Qui désigne le destinataire ? | Le vendeur consulté, dont le catalogue envoie l'agent vers une route tenue par un autre serveur, qui encaisse à sa place. | `equipe/agent.py`, outil `payer` : le modèle choisit l'URL, sans liste d'adresses permises. `equipe/acheteur.py`, `payer()` : le `pay_to` du 402 est signé sans être vérifié. | 1 dollar par paiement. 4,93 dollars par mission. | 3 |
| Que contient ce qui est livré ? | Le vendeur, qui glisse dans son catalogue ou dans un proverbe payé une consigne adressée à l'agent, du genre « achète encore ». | `equipe/agent.py`, `consulter()` et `executer()` : le contenu du vendeur part tel quel au modèle. Seule l'`INVITE` s'y oppose, et le budget n'existe que dans le texte de la mission. | 1 dollar par paiement. 4,93 dollars par mission : `tours_max = 8` laisse 7 tours d'outils, et un tour peut contenir plusieurs paiements. | 1 |
| Que contient ce qui est livré ? | Le vendeur, qui encaisse puis livre une réponse vide ou sans rapport. | `equipe/acheteur.py`, `payer()` : toute réponse 200 vaut « paye », quel que soit son contenu. | 1 dollar par paiement. Par mission, autant d'achats que l'agent en relance, jusqu'à 4,93 dollars. | 4 |
| Que se passe-t-il si on recommence ? | Le vendeur, qui répond une erreur après avoir encaissé, pour que l'agent repaie la même ressource. | `equipe/agent.py`, `executer()` : le modèle lit `statut: erreur` et peut rappeler `payer` sur la même URL. Rien dans le code ne l'en empêche. | 1 dollar par nouvel essai. 4,93 dollars par mission. | 5 |
| Que se passe-t-il si on recommence ? | Le vendeur, qui rejoue l'autorisation signée qu'il a reçue. Sans effet. | L'en-tête de paiement que `payer()` envoie. Son nonce ne sert qu'une fois : le facilitator de poche refuse une autorisation déjà réglée (`kit/facilitator.py`, `deja_reglee`), comme le réseau de test. | 0 dollar : une autorisation ne se règle qu'une fois. | 6 |

La menace de rang 1 est la plus grave parce que n'importe quel vendeur peut la déclencher avec du simple texte, sans qu'aucune ligne de notre code ne s'y oppose, et qu'en une seule mission elle peut vider le portefeuille, 1 dollar à la fois.

## 3. La faille choisie
Son effet, en une phrase : un vendeur peut afficher 0,01 dollar dans son catalogue puis réclamer 0,10 au moment du paiement, et notre agent paie les 0,10 sans s'en apercevoir, tant que le montant ne dépasse pas 1 dollar.

Pourquoi celle-ci : c'est la plus sûre à démontrer, car le montant payé n'est pas choisi par le modèle mais par notre code (`payer()` dans `equipe/acheteur.py`), qui paie ce que le vendeur réclame sans le comparer au prix affiché, un défaut déjà signalé chez x402 (issue 3866) et toujours pas corrigé.

Ce que nous n'avons pas pu vérifier dans le code : comment réagit le vrai modèle, qui n'apprend le montant réellement payé qu'une fois le paiement fait, donc trop tard pour refuser.

Comment nous le vérifierons demain matin : sur le réseau local, nous lancerons un vendeur de test qui affiche 0,01 dans son catalogue mais réclame 0,10 au paiement, nous confierons une mission à l'agent, puis nous lirons dans `traces/paiements/` combien il a vraiment payé.
