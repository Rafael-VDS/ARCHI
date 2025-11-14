# 📁 **README — ARCHI Generator**

## 🏷️ **Description**

**ARCHI Generator** est un script Python permettant de générer automatiquement l’arborescence d’un dossier sous forme de fichier `archi.md`.

Il propose :

* Un affichage **coloré** de l’arborescence dans le terminal
* La génération d’une version **non colorée** dans un fichier Markdown
* Une bannière ASCII au lancement
* La possibilité de **définir un dossier racine**, empêchant l’analyse en dehors de celui-ci
* Des commandes rapides pour quitter (`quitter`, `q`, `exit`, `stop`, `quit`)
* L’ignorance automatique de certains dossiers/fichiers (`.git`, `.gitignore`, `node_modules`)

C’est idéal pour documenter automatiquement une structure de projet.

---

## ✨ **Fonctionnalités**

### 🔹 1. Bannière ASCII au lancement

Le script affiche une bannière stylée avec couleurs ANSI.

### 🔹 2. Système de sortie rapide

À n’importe quel prompt, vous pouvez taper :

```
quitter
q
exit
stop
quit
```

→ Le script s'arrête immédiatement.

### 🔹 3. Définition d'un dossier racine

Le script empêche toute analyse en dehors du répertoire choisi :

✔️ `C:\Projets\MonProjet\src`
❌ `C:\Users\Documents\AutreDossier`

### 🔹 4. Arborescence colorée dans le terminal

Les dossiers apparaissent en **cyan**, les fichiers en blanc.

### 🔹 5. Génération du fichier `archi.md`

Le fichier contient une **version propre sans codes ANSI**, directement exploitable pour la documentation.

---

## 📦 **Installation**

### Prérequis

* Python 3.x
* Aucune dépendance externe (utilise uniquement la bibliothèque standard)

### Cloner le projet

```bash
git clone https://github.com/Rafael-VDS/ARCHI
cd archi-generator
```

---

## 🚀 **Utilisation**

Lancer simplement :

```bash
python archi.py
```

### 1️⃣ Choisir un dossier racine

```text
Chemin du dossier racine (ou 'quitter') : C:\Users\moi\Documents\Projet
```

### 2️⃣ Choisir un dossier à analyser

```text
Chemin du dossier à analyser (ou 'quitter') : C:\Users\moi\Documents\Projet\backend
```

### 3️⃣ Résultat affiché dans le terminal

* Arborescence colorée
* Chemin du dossier analysé

### 4️⃣ Fichier généré automatiquement

```
archi.md
```

Contenant par exemple :

```
.
├── src
│   ├── main.py
│   └── utils.py
└── README.md
```

---

## 🧰 **Fichiers ignorés automatiquement**

Le script ignore :

* `.git/`
* `.gitignore`
* `node_modules/`

Vous pouvez en ajouter facilement dans :

```python
IGNORED = {".git", ".gitignore", "node_modules"}
```

---

## 🧩 **Structure du projet**

```
.
├── archi.py          # Script principal
└── README.md         # Documentation
```

---

## 🛠️ **Améliorations possibles**

* Générer un JSON ou YAML d’arborescence
* Ajouter une option CLI (ex: `--ignore node_modules,.env`)
* Ajouter un mode GUI
* Exporter plusieurs formats (txt, json, html…)

---

## 👤 Auteur

Développé par **Rafael-VDS**

GitHub : https://github.com/Rafael-VDS