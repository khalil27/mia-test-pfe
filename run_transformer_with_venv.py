#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script pour exécuter le notebook Transformer avec un environnement virtuel local.
Fonctionne même si le dossier du projet a été renommé.
"""

import subprocess
import sys
import os


PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


def resolve_venv_python():
    """Trouve un interpréteur Python local (.venv prioritaire, puis venv_mia_tf)."""
    candidates = [
        os.path.join(PROJECT_ROOT, ".venv", "Scripts", "python.exe"),
        os.path.join(PROJECT_ROOT, "venv_mia_tf", "Scripts", "python.exe"),
    ]
    for candidate in candidates:
        if os.path.exists(candidate):
            return candidate
    return None


def resolve_notebook_path():
    """Choisit le notebook principal si présent, sinon fallback."""
    candidates = [
        os.path.join(PROJECT_ROOT, "Transformer_OASIS_final_shadow_latest.ipynb"),
        os.path.join(PROJECT_ROOT, "Transformer_OASIS_final.ipynb"),
        os.path.join(PROJECT_ROOT, "Transformer_OASIS.ipynb"),
    ]
    for candidate in candidates:
        if os.path.exists(candidate):
            return candidate
    return None

def run_with_venv():
    """Exécute Jupyter avec le kernel du venv"""
    venv_python = resolve_venv_python()
    notebook_path = resolve_notebook_path()

    if not venv_python:
        print("Aucun Python de venv trouvé.")
        print("Crée/active .venv ou venv_mia_tf dans le dossier du projet.")
        return False

    if not notebook_path:
        print("Aucun notebook Transformer trouvé dans le dossier du projet.")
        return False

    # D'abord, vérifions que le venv Python fonctionne
    print("=" * 70)
    print("VÉRIFICATION DE L'ENVIRONNEMENT VIRTUEL")
    print("=" * 70)
    print(f"Projet: {PROJECT_ROOT}")
    print(f"Python venv: {venv_python}")
    print(f"Notebook: {notebook_path}")
    
    # Test d'import avec le venv Python
    test_cmd = [
        venv_python, '-c',
        """
import sys
print(f'Python: {sys.executable}')
import tensorflow as tf
import numpy as np
import pandas as pd
import sklearn
print(f'TensorFlow: {tf.__version__}')
print(f'NumPy: {np.__version__}')
print(f'Pandas: {pd.__version__}')
print(f'Scikit-learn: {sklearn.__version__}')
print('✓ Tous les packages se chargent correctement!')
"""
    ]
    
    result = subprocess.run(test_cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print("Erreur lors de la vérification:")
        print(result.stderr)
        return False
    
    print("=" * 70)
    print("LANCEMENT DU JUPYTER NOTEBOOK AVEC LE BON KERNEL")
    print("=" * 70)
    
    # Lancer Jupyter avec le kernel du venv
    jupyter_cmd = [
        venv_python, '-m', 'jupyter', 'notebook',
        notebook_path,
        '--no-browser'
    ]
    
    print(f"\nCommande: {' '.join(jupyter_cmd)}\n")
    subprocess.run(jupyter_cmd)
    
    return True

if __name__ == '__main__':
    success = run_with_venv()
    sys.exit(0 if success else 1)
