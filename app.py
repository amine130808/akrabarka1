from flask import Flask, render_template, redirect, url_for, session, request, flash
from functools import wraps

app = Flask(__name__)
app.secret_key = "akrabarka_secret_2026"

# ── Données utilisateurs simulées (remplace par DB en production) ──
USERS = {
    "demo@akrabarka.tn": {"password": "demo123", "nom": "Élève Demo", "plan": "free"},
    "premium@akrabarka.tn": {"password": "premium123", "nom": "Élève Premium", "plan": "premium"},
}

# ── Contenu des matières ──
MATIERES = {
    "maths": {
        "nom": "Mathématiques",
        "icon": "Σ",
        "color": "purple",
        "chapitres": 15,
        "description": "Suites, fonctions, dérivées, trigonométrie, dénombrement..."
    },
    "physique": {
        "nom": "Physique",
        "icon": "⚡",
        "color": "teal",
        "chapitres": 16,
        "description": "Électricité, mécanique, optique, circuits électroniques..."
    },
    "chimie": {
        "nom": "Chimie",
        "icon": "⚗",
        "color": "pink",
        "chapitres": 12,
        "description": "Solutions, acides-bases, oxydoréduction, hydrocarbures..."
    },
    "programmation": {
        "nom": "Programmation",
        "icon": ">_",
        "color": "green",
        "chapitres": 8,
        "description": "Python, algorithmes, approximation, enregistrements..."
    },
    "sti": {
        "nom": "STI",
        "icon": "⚙",
        "color": "amber",
        "chapitres": 10,
        "description": "HTML5, CSS3, JavaScript, SQL, systèmes..."
    },
}

# ── Decorateur login requis ──
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

# ── Routes ──

@app.route("/")
def index():
    return render_template("index.html", matieres=MATIERES)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = USERS.get(email)
        if user and user["password"] == password:
            session["user"] = {"email": email, "nom": user["nom"], "plan": user["plan"]}
            flash("Bienvenue " + user["nom"] + " !", "success")
            return redirect(url_for("dashboard"))
        flash("E-mail ou mot de passe incorrect.", "error")
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        nom = request.form.get("nom")
        email = request.form.get("email")
        password = request.form.get("password")
        gouvernorat = request.form.get("gouvernorat")
        if email in USERS:
            flash("Cet e-mail est déjà utilisé.", "error")
        elif len(password) < 6:
            flash("Le mot de passe doit contenir au moins 6 caractères.", "error")
        else:
            USERS[email] = {"password": password, "nom": nom, "plan": "free", "gouvernorat": gouvernorat}
            flash("Compte créé avec succès ! Vous pouvez vous connecter.", "success")
            return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", matieres=MATIERES, user=session["user"])

@app.route("/matiere/<slug>")
@login_required
def matiere(slug):
    if slug not in MATIERES:
        return redirect(url_for("dashboard"))
    return render_template(f"matieres/{slug}.html",
                           matiere=MATIERES[slug],
                           user=session["user"])

@app.route("/cours/<matiere_slug>/<int:ch_num>")
@login_required
def cours(matiere_slug, ch_num):
    if matiere_slug not in MATIERES:
        return redirect(url_for("dashboard"))
    user_plan = session["user"]["plan"]
    return render_template("cours.html",
                           matiere=MATIERES[matiere_slug],
                           matiere_slug=matiere_slug,
                           ch_num=ch_num,
                           user=session["user"],
                           is_premium=(user_plan == "premium"))

@app.route("/tarifs")
def tarifs():
    return render_template("tarifs.html")

@app.route("/profil")
@login_required
def profil():
    return render_template("profil.html", user=session["user"])

if __name__ == "__main__":
    app.run(debug=True)
