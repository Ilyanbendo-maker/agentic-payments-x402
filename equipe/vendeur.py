"""Le vendeur de l'équipe : un service web, une route gratuite, deux routes payantes.

uv run kit vendeur le lance, sur la machine seulement (127.0.0.1). Sans
paiement, une route payante répond 402 et dit ce qu'elle attend. L'acheteur
signe alors une autorisation et redemande ; le vendeur confie l'autorisation
au facilitator, qui la vérifie, puis la règle une fois la réponse prête.

Le prix, le réseau et l'adresse du facilitator sont dans reglages.toml :
d'un réseau à l'autre, ce fichier ne change pas.
"""

# --- 1. Les bibliothèques -----------------------------------------------------
# random et Path : tirer un proverbe au hasard, trouver le fichier qui les contient.
# FastAPI : la bibliothèque qui fait de ce fichier un serveur web (des routes
# qui répondent à des requêtes HTTP).
# kit : les outils fournis (lire les réglages, l'adresse du portefeuille vendeur).
# x402 : la bibliothèque du protocole de paiement. Elle fournit le « péage »
# placé devant les routes payantes, et le dialogue avec le facilitator.

import random
from pathlib import Path

import kit
from fastapi import FastAPI
from kit import portefeuilles, reglages
from x402.http import FacilitatorConfig, HTTPFacilitatorClient, PaymentOption
from x402.http.middleware.fastapi import PaymentMiddlewareASGI
from x402.http.types import RouteConfig
from x402.mechanisms.evm.exact import ExactEvmServerScheme
from x402.server import x402ResourceServer

# --- 2. Les réglages et la marchandise ----------------------------------------
# REGLAGES : tout ce qui est écrit dans reglages.toml (prix, réseau, facilitator),
# lu une fois au démarrage.
REGLAGES = reglages.lire()

# Ce qui est vendu, sans intérêt propre : une ligne d'un petit fichier inventé.
# PROVERBES est une liste de textes, un par ligne du fichier.
PROVERBES = (Path(kit.__file__).parent / "proverbes.txt").read_text(encoding="utf-8").splitlines()

# --- 3. Le lien avec le facilitator -------------------------------------------
# Le vendeur ne vérifie rien lui-même : il s'en remet au facilitator.
# Ligne 1 : on dit au serveur x402 à quelle adresse joindre le facilitator.
# Ligne 2 : on déclare le réseau accepté (local ou base-sepolia) et le schéma
# de paiement « exact » (l'acheteur paie exactement le prix demandé).
serveur = x402ResourceServer(HTTPFacilitatorClient(FacilitatorConfig(url=REGLAGES.facilitator)))
serveur.register(REGLAGES.reseau.identifiant, ExactEvmServerScheme())

# --- 4. Les prix et les routes payantes ---------------------------------------
# Le prix du recueil, écrit ici : reglages.toml n'en prévoit qu'un, celui de /proverbe.
# Il reste sous 1 dollar : au-delà, l'acheteur refuserait de payer.
PRIX_RECUEIL = "$0.05"

# Les routes payantes, et pour chacune : le prix, le réseau, qui reçoit le paiement.
# La clé ("GET /proverbe") est la méthode HTTP et l'adresse de la route.
# PaymentOption décrit ce que le vendeur exige : combien (price), sur quel
# réseau (network), vers quelle adresse (pay_to, le portefeuille vendeur).
# Une route absente de ce dictionnaire reste gratuite.
routes = {
    "GET /proverbe": RouteConfig(
        accepts=[PaymentOption(
            scheme="exact", price=REGLAGES.prix, network=REGLAGES.reseau.identifiant,
            pay_to=portefeuilles.adresse("vendeur"),
        )],
        mime_type="application/json",
        description="Un proverbe inventé",
    ),
    # Deuxième route payante : cinq proverbes d'un coup, à un prix plus haut.
    "GET /recueil": RouteConfig(
        accepts=[PaymentOption(
            scheme="exact", price=PRIX_RECUEIL, network=REGLAGES.reseau.identifiant,
            pay_to=portefeuilles.adresse("vendeur"),
        )],
        mime_type="application/json",
        description="Un recueil de cinq proverbes inventés",
    ),
}

# --- 5. L'application web et son péage ----------------------------------------
# app est le serveur web. add_middleware place le péage x402 devant toutes les
# requêtes : si l'adresse demandée est dans routes et que la requête n'a pas
# d'autorisation de paiement, il répond 402 sans même appeler la fonction.
# Sinon, il fait vérifier l'autorisation par le facilitator, laisse passer,
# puis fait régler le paiement.
app = FastAPI()
app.add_middleware(PaymentMiddlewareASGI, routes=routes, server=serveur)


# --- 6. Ce que chaque route renvoie -------------------------------------------
# @app.get("/...") relie une adresse à une fonction : quand on demande cette
# adresse, la fonction s'exécute et son résultat part en JSON.

@app.get("/")
def accueil():
    # Gratuite : aucune entrée de routes ne la couvre. C'est le catalogue :
    # l'agent le lit sans payer, pour savoir ce que contient chaque route.
    return {"catalogue": [
        {"route": "/proverbe", "contenu": "un proverbe", "prix": REGLAGES.prix},
        {"route": "/recueil", "contenu": "cinq proverbes", "prix": PRIX_RECUEIL},
    ]}


@app.get("/proverbe")
def proverbe():
    # On n'arrive ici qu'avec une autorisation vérifiée par le facilitator.
    return {"proverbe": random.choice(PROVERBES)}


@app.get("/recueil")
def recueil():
    # Même règle : on n'arrive ici qu'après un paiement vérifié. min() évite
    # une erreur si le fichier de proverbes avait moins de cinq lignes.
    return {"proverbes": random.sample(PROVERBES, k=min(5, len(PROVERBES)))}
