# Gestion des commandes d'un restaurant (Python, Tkinter, MySQL)

Projet universitaire : application de bureau pour gérer les commandes d'un restaurant, connectée à une base de données MySQL. Le fonctionnement de l'application est détaillé dans le rapport `rapport_complet_application (1).pdf`.

## Fonctionnalités

- Ajouter une commande (client, plat, quantité, date, statut).
- Rechercher les commandes d'un client.
- Modifier une commande sélectionnée.
- Supprimer une ou plusieurs commandes, avec confirmation.
- Raccourcis clavier : `Ctrl+A` (ajouter), `Ctrl+R` (rechercher), `Suppr` (supprimer).
- Thème sombre, sélecteur de date, barre de statut.

## Architecture (MVC)

| Fichier | Rôle |
|---|---|
| `model.py` | Accès à MySQL (requêtes paramétrées) |
| `new_view.py` | Interface Tkinter |
| `app_controller.py` | Lie les actions de l'interface au modèle |
| `main.py` | Point d'entrée |
| `restaurant.sql` | Création de la base et de la table `commandes` |

## Installation

Prérequis : Python 3, un serveur MySQL.

```bash
pip install mysql-connector-python tkcalendar
```

1. Créer la base : exécuter `restaurant.sql` dans MySQL.
2. Adapter dans `model.py` les paramètres de connexion à ton serveur (hôte, utilisateur, mot de passe, **port**, actuellement `3307`).
3. Lancer l'application :

```bash
python main.py
```

## Limites connues

- Les paramètres de connexion sont écrits dans `model.py`.
- Pas de tests automatisés dans le dépôt.
