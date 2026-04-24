# Akra Barka — Plateforme éducative 3ème Secondaire

## Description
Plateforme d'apprentissage pour les élèves de 3ème année secondaire (Sciences Informatique) en Tunisie.
Matières : Mathématiques, Physique, Chimie, Programmation, STI.

---

## Installation rapide

### 1. Prérequis
- Python 3.8 ou plus récent
- pip

### 2. Cloner / télécharger le projet
```bash
# Télécharge et décompresse le dossier akrabarka
cd akrabarka
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Lancer le serveur
```bash
python app.py
```

### 5. Ouvrir dans le navigateur
```
http://localhost:5000
```

---

## Structure du projet
```
akrabarka/
├── app.py                  ← Application Flask principale
├── requirements.txt        ← Dépendances Python
├── README.md
├── templates/
│   ├── base.html           ← Template de base (navbar, footer)
│   ├── index.html          ← Page d'accueil
│   ├── login.html          ← Connexion
│   ├── register.html       ← Inscription
│   ├── dashboard.html      ← Tableau de bord
│   ├── tarifs.html         ← Page tarifs
│   ├── profil.html         ← Profil utilisateur
│   └── matieres/
│       ├── maths.html
│       ├── physique.html
│       ├── chimie.html
│       ├── programmation.html
│       └── sti.html
└── static/
    ├── css/
    │   └── style.css       ← Styles CSS (thème sombre)
    └── js/
        └── main.js         ← JavaScript
```

---

## Comptes de démonstration
| Email | Mot de passe | Plan |
|-------|-------------|------|
| demo@akrabarka.tn | demo123 | Gratuit |
| premium@akrabarka.tn | premium123 | Premium |

---

## Prochaines étapes recommandées

### Base de données
Pour un vrai site, remplace le dictionnaire USERS par une vraie base de données :
```bash
pip install flask-sqlalchemy flask-login
```

### Déploiement en ligne
Options gratuites :
- **PythonAnywhere** (pythonanywhere.com) — gratuit pour Flask
- **Render** (render.com) — gratuit
- **Railway** (railway.app) — gratuit

### Paiement
Pour les abonnements Premium, intégrer :
- **Konnect** (konnect.network) — solution tunisienne
- **Flouci** — paiement mobile tunisien

---

## Développé avec ❤️ pour les élèves tunisiens
