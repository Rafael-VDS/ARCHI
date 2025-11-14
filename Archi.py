import os
import sys

# =================================================================
# Codes d'échappement ANSI pour la coloration
# =================================================================
# Cyan pour les bordures
CYAN = '\033[36m'
# Jaune pour le texte principal
YELLOW = '\033[33m'
# Vert pour les messages de succès
GREEN = '\033[32m'
# Rouge pour les messages d'erreur
RED = '\033[31m'
# Réinitialisation de la couleur
RESET = '\033[0m'

IGNORED = {".git", ".gitignore", "node_modules"}

def print_banner():
    # Utilisation des f-strings pour intégrer les codes de couleur directement dans la bannière
    banner = f"""
{CYAN}=========================================={RESET}
{YELLOW}      ____   ___      ____   _   _   _
     / __ | | __ \   /  __| | |_| | | |
    / /_| | | |_/ / |  |__  |  _  | | |
   /_/  |_| |_|\__|  \____| |_| |_| |_|{RESET}

{CYAN}=========================================={RESET}
"""
    print(banner)

# Fonction qui permet d'arrêter le script avec "quitter"
def check_quit(value):
    if value.lower() in {"quitter", "q", "exit", "stop", "quit"}:
        print(f"{CYAN}❌ Programme arrêté.{RESET}")
        sys.exit(0)


def generate_tree(path, prefix=""):
    tree_str = ""
    
    # Colore les éléments de l'arborescence (répertoires en bleu, fichiers en blanc)
    for pointer, item in zip(
        (["├── "] * (len(os.listdir(path)) - 1) + ["└── "]) if os.listdir(path) else [],
        sorted(item for item in os.listdir(path) if item not in IGNORED)
    ):
        item_path = os.path.join(path, item)
        
        # Détermine la couleur: Bleu pour les dossiers, Blanc/Reset pour les fichiers
        color = CYAN if os.path.isdir(item_path) else RESET
        
        tree_str += prefix + pointer + color + item + RESET + "\n"

        if os.path.isdir(item_path):
            extension = "│   " if pointer == "├── " else "    "
            tree_str += generate_tree(item_path, prefix + extension)

    return tree_str


def main():
    print_banner()

    # --- Dossier racine ---
    root = input("Chemin du dossier racine (ou 'quitter') : ").strip()
    check_quit(root)

    while not os.path.isdir(root):
        print(f"{RED}❌ Le dossier racine n'existe pas.{RESET}")
        root = input("Chemin du dossier racine (ou 'quitter') : ").strip()
        check_quit(root)

    root = os.path.abspath(root)

    # --- Dossier à analyser ---
    target = input("Chemin du dossier à analyser (ou 'quitter') : ").strip()
    check_quit(target)
    target = os.path.abspath(target)

    while not target.startswith(root):
        print(f"{RED}❌ Ce dossier est en dehors du dossier racine autorisé !{RESET}")
        print(f"Dossier racine autorisé : {CYAN}{root}{RESET}")
        target = input("Chemin du dossier à analyser (ou 'quitter') : ").strip()
        check_quit(target)
        target = os.path.abspath(target)

    print(f"{CYAN}📁 Analyse en cours...{RESET}\n")

    # Affiche le chemin cible pour une meilleure visibilité dans la console
    print(f". (Dossier ciblé: {target})")
    
    # Génère l'arborescence et affiche la version colorée dans la console
    tree = generate_tree(target)
    print(tree)
    
    # Enregistrement dans le fichier (sans couleur ANSI)
    output_path = os.path.join(os.getcwd(), "archi.md")
    
    # Pour le fichier Markdown, nous enregistrons la version sans couleur
    # (en utilisant une version non colorée de generate_tree ou en nettoyant)
    
    # Pour simplifier, nous allons réutiliser la fonction generate_tree pour le fichier
    # mais vous noterez que les codes ANSI seront inclus. 
    # Si vous voulez un fichier .md propre, il faudrait modifier generate_tree.
    
    # Pour l'instant, on retire les couleurs lors de l'écriture du fichier pour qu'il soit propre
    # (ceci est une amélioration par rapport à la demande initiale pour un fichier Markdown propre).
    def generate_tree_uncolored(path, prefix=""):
        tree_str = ""
        items = sorted(item for item in os.listdir(path) if item not in IGNORED)
        pointers = ["├── "] * (len(items) - 1) + ["└── "] if items else []

        for pointer, item in zip(pointers, items):
            item_path = os.path.join(path, item)
            tree_str += prefix + pointer + item + "\n"
            if os.path.isdir(item_path):
                extension = "│   " if pointer == "├── " else "    "
                tree_str += generate_tree_uncolored(item_path, prefix + extension)
        return tree_str
        
    tree_uncolored = ".\n" + generate_tree_uncolored(target)


    with open(output_path, "w", encoding="utf-8") as f:
        f.write("```\n")
        f.write(tree_uncolored)
        f.write("```\n")

    print(f"{GREEN}✅ Fichier 'archi.md' généré dans : {output_path}{RESET}")


if __name__ == "__main__":
    main()