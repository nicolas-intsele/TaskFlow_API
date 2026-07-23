# TaskFlow API

API REST de gestion de tâches pour petites équipes.

## Stack technique

- Python 3
- Django 5.1
- Django REST Framework 3.15
- django-filter
- SQLite

## Installation

```bash
# 1. Cloner le dépôt
git clone <url-du-depot>
cd taskflow

# 2. Créer et activer un environnement virtuel
python3 -m venv venv
venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Appliquer les migrations
python manage.py makemigrations
python manage.py migrate

# 5. Lancer le serveur
python manage.py runserver
```

L'API est alors disponible sur `http://127.0.0.1:8000/api/`.

Aucune authentification n'est requise : tous les endpoints sont accessibles librement, conformément à l'énoncé.

## Modèle de données

- **Member** (`name`, `email`) — rattaché à plusieurs `Team` (many-to-many).
- **Team** (`name`, `description`, `created_at`) — regroupe des `Member`.
- **Project** (`title`, `description`, `status`: `actif`/`archivé`) — rattaché à une `Team` (ForeignKey).
- **Task** (`title`, `description`, `status`: `à faire`/`en cours`/`terminée`, `priority`: `basse`/`moyenne`/`haute`, `due_date`) — rattachée à un `Project`, assignée à un `Member`.
- **Comment** (`content`, `created_at`, `author`) — rattaché à une `Task`.

## Endpoints

| Méthode | URL | Description |
|---|---|---|
| GET/POST | `/api/members/` | Lister / créer des membres |
| GET/PUT/DELETE | `/api/members/{id}/` | Détail, modification, suppression |
| GET/POST | `/api/teams/` | Lister / créer des équipes |
| GET/PUT/DELETE | `/api/teams/{id}/` | Détail, modification, suppression |
| POST | `/api/teams/{id}/members/` | Ajouter un membre à l'équipe (`{"member_id": <id>}`) |
| DELETE | `/api/teams/{id}/members/{member_id}/` | Retirer un membre de l'équipe |
| GET/POST | `/api/projects/` | Lister / créer des projets |
| GET/PUT/DELETE | `/api/projects/{id}/` | Détail, modification, suppression |
| GET/POST | `/api/tasks/` | Lister (paginé) / créer des tâches |
| GET/PUT/PATCH/DELETE | `/api/tasks/{id}/` | Détail, modification, suppression |
| GET | `/api/tasks/?status=&priority=&assignee=` | Filtrage combiné |
| GET/POST | `/api/tasks/{id}/comments/` | Lister / ajouter des commentaires |
| DELETE | `/api/comments/{id}/` | Suppression d'un commentaire |

