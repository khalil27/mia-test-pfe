# Guide d'installation et exécution détaillé
# MIA Defense Experiments with Transformer on OASIS-2

## 1. PRÉPARATION DE L'ENVIRONNEMENT

### 1.1 Créer un environnement virtuel Python 3.9+

Sur Windows (PowerShell):
```powershell
cd "c:\Users\khalil\Desktop\stage_pfe\mia-test-pfe"

# Créer venv
python -m venv venv_mia_tf

# Activer venv
.\venv_mia_tf\Scripts\Activate.ps1

# Vérifier activation (prompt doit commencer par (venv_mia_tf))
python --version
```

### 1.2 Installer les dépendances

```powershell
# Mise à jour pip
python -m pip install --upgrade pip

# Installation packages
pip install tensorflow==2.12.0
pip install tensorflow-privacy==0.9.0
pip install pandas numpy scikit-learn scipy
pip install matplotlib seaborn
pip install jupyterlab ipykernel

# Vérification
python -c "import tensorflow as tf; print(f'TensorFlow: {tf.__version__}')"
python -c "import tensorflow_privacy; print('TensorFlow Privacy OK')"
```

Alternativement:
```powershell
pip install -r requirements.txt
```

## 2. PRÉPARATION DES DONNÉES

### 2.1 Télécharger OASIS-2

1. Aller sur https://www.oasis-brains.org/
2. Créer un compte (gratuit, académique)
3. Télécharger `oasis_longitudinal.csv`
4. Placer le fichier dans: `c:\Users\khalil\Desktop\stage_pfe\mia-test-pfe\`

Structure finale:
```
mia-test-pfe/
  ├── Transformer_OASIS_final_shadow_latest.ipynb
  ├── oasis_longitudinal.csv                    ← Placer ici
  ├── venv_mia_tf/
  └── README.md
```

### 2.2 Vérifier les données

```python
import pandas as pd
df = pd.read_csv('oasis_longitudinal.csv')
print(f"Shape: {df.shape}")
print(df.head())
```

Attendu: 373 lignes, 15 colonnes
Colonnes importantes: Age, MMSE, Group (Nondemented/Demented)

## 3. EXÉCUTER LE NOTEBOOK

### 3.1 Option A: Visual Studio Code (Recommandé)

1. Ouvrir VS Code
2. Ouvrir dossier: `File → Open Folder → c:\Users\khalil\Desktop\stage_pfe\mia-test-pfe`
3. Chercher l'extension Jupyter (Microsoft)
4. Ouvrir: `Transformer_OASIS_final_shadow_latest.ipynb`
5. Sélectionner le kernel: `venv_mia_tf` (python 3.9.13)
6. Exécuter cellules dans l'ordre (▶ Run)

### 3.2 Option B: Jupyter Lab

```powershell
# Lancer Jupyter Lab
jupyter lab

# Ouvrir le notebook dans le navigateur
# Sélectionner kernel Python venv_mia_tf
```

### 3.3 Option C: Jupyter Notebook classique

```powershell
jupyter notebook Transformer_OASIS_final_shadow_latest.ipynb
```

## 4. ORDRE D'EXÉCUTION DES CELLULES

**Exécution recommandée (13 cellules principales):**

```
SECTION 1: Préparation
  Cellule 1  │ Verification environnement TensorFlow
  Cellule 2  │ Import pandas, données CSV de base
  Cellule 3  │ Pipeline net: chargement, nettoyage
  Cellule 4  │ Fonctions build_transformer, mia_features, attack_row

SECTION 2: Entraînement Transformer
  Cellule 5  │ Transformer + Early Stopping + validation split
  Cellule 6  │ K-Fold validation (5 splits) - LONG (~3-5 min)
  Cellule 7  │ Extraction features MIA (loss, confiance, entropie...)

SECTION 3: Attaques MIA de baseline
  Cellule 8  │ Attaque Threshold Loss
  Cellule 9  │ Attaque Logistic Regression
  Cellule 10 │ Attaque Shadow Meta avec 12 modèles - TRÈS LONG (~20 min)
  Cellule 11 │ Tableau comparatif final MIA
  Cellule 12 │ Diagnostic compact (baseline AUC, accuracy)

SECTION 4: Défenses MIA
  Cellule 13 │ [MARKDOWN] Intro défenses
  
  --- DÉFENSE 1: Régularisation ---
  Cellule 14 │ Utilitaires: build_transformer_defense, safe_mia_features
  Cellule 15 │ Défense 1 - L2, Dropout, EarlyStopping+Mixup - LONG (~25 min)
  
  --- DÉFENSE 2: Limitation sorties ---
  Cellule 16 │ Défense 2 - Temperature scaling, label-only, arrondi - RAPIDE (~2 min)
  
  --- DÉFENSE 3: Differential Privacy ---
  Cellule 18 │ Défense 3 - DP-SGD avec bruit - LONG (~15 min) [OPTIONNEL]
  
  --- DÉFENSE 4: Distillation ---
  Cellule 19 │ Défense 4 - Teacher/Student - LONG (~20 min)
  
  --- COMPARATIFS ---
  Cellule 20 │ Tableau comparatif global (meilleure variante par défense)
  Cellule 21 │ Récapitulatif texte compact de tous les résultats
```

## 5. DURÉE ESTIMÉE

- **Minimum (Défenses 1+2 seulement):** ~30 min
- **Complet (toutes défenses):** ~1.5-2 heures
- **K-Fold + Shadow Meta seuls:** ~30 min

## 6. PARAMÈTRES À AJUSTER

### Pour GPU NVIDIA:
```python
# Vérifier GPU disponible
tf.config.list_physical_devices('GPU')

# Exécution accélérée (dans cellule 3)
tf.config.set_visible_devices(gpus[0], 'GPU')  # Si GPU détecté
```

### Pour réduire temps (datasets petit):
```python
# Cellule 10 (Shadow Meta):
n_shadows = 6  # ← réduire de 12 à 6

# Cellule 10 GradientBoosting:
n_estimators = 200  # ← réduire de 500 à 200

# Cellule 5/19 (entraînement):
epochs = 60  # ← réduire de 120 à 60
```

## 7. INTERPRÉTATION DES RÉSULTATS

### Tableau Défense 1 (Régularisation)

| Colonne | Signification | Bon signe |
|---------|---|---|
| `mia_auc` | AUC de l'attaque MIA | < 0.55 (proche 0.5 = aléatoire) |
| `target_test_acc` | Accuracy Transformer | > 0.90 |
| `target_test_auc` | AUC Transformer | > 0.98 |
| `mia_auc_reduction_pct` | % réduction vs baseline | > 10% |

### Tableau Défense 3 (DP-SGD)

| Colonne | Signification | Interprétation |
|---------|---|---|
| `noise_multiplier` | Niveau bruit aux gradients | Plus élevé = plus de bruit = plus de privacy |
| `epsilon_est` | Estimation du budget privacy ε | Doit être ≤ 5 pour protection décente |
| `acc_drop_vs_baseline_pct` | Perte accuracy | Inévitable avec DP, < 5% acceptable |

### Tableau Défense 4 (Distillation)

| Colonne | Signification | Bon signe |
|---------|---|---|
| `temperature` | T pour distillation | T > 2 pour protection optimale |
| `mia_auc_reduction_pct` | % réduction MIA | 15-20% = bon compromis |
| `acc_drop_vs_teacher_pct` | Perte accuracy | Près de 0% = excellent |

## 8. EXPORTER LES RÉSULTATS

```python
# Après exécution complète, exporter en CSV:

reg_results_df.to_csv('results_defense1_regularization.csv', index=False)
output_results_df.to_csv('results_defense2_outputs.csv', index=False)
dp_results_df.to_csv('results_defense3_dp.csv', index=False)
distill_results_df.to_csv('results_defense4_distillation.csv', index=False)
summary_defense_df.to_csv('results_summary_all.csv', index=False)

print("✓ Résultats exportés dans results_*.csv")
```

Ouvrir les CSV avec Excel/LibreOffice pour visualiser les tableaux.

## 9. DÉPANNAGE

### Erreur: "cuda not found" (GPU)
→ Normal si pas de GPU NVIDIA. Le code fonctionne aussi en CPU.

### Erreur: "File not found: oasis_longitudinal.csv"
→ Vérifier le fichier existe dans le bon répertoire
→ Chemin attendu: `./oasis_longitudinal.csv`

### Erreur: "tensorflow_privacy not found"
```powershell
pip install --force-reinstall tensorflow-privacy==0.9.0
```

### Erreur: "Invalid microbatch size" (DP-SGD)
→ Vérifier batch_size divise exactement n_samples
→ Utiliser `drop_remainder=True` en Dataset

### Kernel crash / Out of Memory
→ Réduire `n_shadows = 6` (au lieu de 12)
→ Réduire `batch_size = 16` (au lieu de 32)
→ Réduire `epochs = 60` (au lieu de 120)

## 10. POINTS DE CONTRÔLE

Après exécution, vérifier:

✓ Cellule 3: Data shape (354, 9), y ratio 0.3588
✓ Cellule 5: test_acc ≥ 0.92, test_auc ≥ 0.98
✓ Cellule 10: shadow_meta AUC ≥ 0.70 (attaque forte)
✓ Cellule 15: Défense 1 tableau complet
✓ Cellule 16: Défense 2 tableau complet
✓ Cellule 18/19: DP/Distillation (si lancé)
✓ Cellule 21: Récap texte lisible

---

**Besoin d'aide?** Consulter README.md pour références et contacts.
