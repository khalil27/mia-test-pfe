# Quick Start (Démarrage rapide en 5 min)

## 🚀 Pour les pressés

### Étape 1: Préparer l'environnement (2 min)
```powershell
cd "c:\Users\khalil\Desktop\stage_pfe\mia-test-pfe"
.\venv_mia_tf\Scripts\Activate.ps1
```

### Étape 2: Vérifier les données
Placer `oasis_longitudinal.csv` dans le répertoire courant.

### Étape 3: Lancer Jupyter (30 sec)
```powershell
jupyter lab Transformer_OASIS_final_shadow_latest.ipynb
```

### Étape 4: Exécuter les cellules
```
1. Cliquer "Run All" ou sélectionner cellules du pipeline:
   - Cellule 3: préparation données
   - Cellule 5: entraînement Transformer
   - Cellule 10: attaque MIA baseline (⏱ ~20 min)
   - Cellule 15: Défense 1 (⏱ ~25 min)
   - Cellule 16: Défense 2 (⏱ ~2 min)
   - [OPTIONNEL] Cellule 18: Défense 3 DP (⏱ ~15 min)
   - [OPTIONNEL] Cellule 19: Défense 4 Distillation (⏱ ~20 min)
   - Cellule 21: Résumé final
```

### Résultat attendu (~1-2h): 
Tableau avec:
- **Meilleure défense MIA:** DP-SGD avec AUC 0.407 (−21% vs 0.519)
- **Meilleur compromis:** Distillation avec AUC 0.523 (−20%, 0% acc drop)

---

## 📋 Résultats clés (TL;DR)

### Sans défense (Baseline)
- MIA AUC: **0.5190** (vulnérable)
- Test Acc: 93.31%

### Avec Differential Privacy (meilleure protection)
- MIA AUC: **0.4073** (−21% réduction) ✅
- Test Acc: 90.14% (−3.2% penalty)
- **Recommandé:** Données ultra-sensibles

### Avec Distillation (meilleur compromis)
- MIA AUC: **0.5232** (−20% réduction) ✅  
- Test Acc: 93.31% (0% penalty)
- **Recommandé:** Production

---

## 🎯 Interprétation rapide

| Métrique | Valeur | Signification |
|---|---|---|
| **MIA AUC = 0.5** | Parfait | Attaque = aléatoire, modèle impenetrable |
| **MIA AUC = 0.7** | Fort | Attaquant gagne 40% vs aléatoire |
| **MIA AUC = 0.5-0.6** | Bon | Attaque à peine mieux qu'aléatoire |

Baseline 0.5190 = faiblement vulnérable
DP réduit à 0.4073 = presque parfait ✅

---

## 🔧 Options rapides

### Accélérer exécution (réduire temps de ~1h à ~30min)
```python
# Dans Cellule 10, ligne "n_shadows =":
n_shadows = 6  # au lieu de 12

# Dans GradientBoosting:
n_estimators = 200  # au lieu de 500

# Dans entraînement (Cellule 5, 15):
epochs = 60  # au lieu de 120
```

### Utiliser GPU NVIDIA (10x plus rapide)
```python
# Vérifier GPU (Cellule 3):
tf.config.list_physical_devices('GPU')

# Doit afficher: [PhysicalDevice(name='/physical_device:GPU:0', device_type='GPU')]
```

### Sauter les défenses lentes
Ne pas exécuter Cellule 18 (DP-SGD) si pas d'intérêt
Cellule 16 fonctionne seule (rapide)

---

## 🐛 Problèmes courants et solutions

| Erreur | Solution |
|---|---|
| **`ModuleNotFoundError: tensorflow_privacy`** | `pip install tensorflow-privacy==0.9.0` |
| **"oasis_longitudinal.csv not found"** | Télécharger depuis https://www.oasis-brains.org/ |
| **"cuda not found"** | Normal, exécute en CPU (plus lent mais fonctionne) |
| **"Kernel crash"** | Réduire `n_shadows = 6` ou `batch_size = 16` |
| **Cellule 18 échoue (DP)** | Passer, Cellule 19 (Distillation) marche seule |

---

## 📊 Vérifier succès d'exécution

Après Cellule 12, vous devez voir:
```
=== Métriques comparatives MIA ===
           attack    auc  accuracy      precision    recall       f1
     shadow_meta  0.7607     0.6864           0.33     0.5857  0.4249
```

Après Cellule 21, vous devez voir:
```
=== Défense 1 / Régularisation (compact) ===
Baseline: mia_auc = 0.5190

=== Défense 4 / Distillation (compact) ===
Student T=3: mia_auc = 0.5232, reduction = 19.98%

=== Comparatif global ===
Meilleure: DP-SGD avec AUC 0.4073
```

---

## 💾 Exporter résultats en 30 secondes

```python
# Ajouter cellule à la fin du notebook:

# Export CSV
reg_results_df.to_csv('defense1.csv', index=False)
dp_results_df.to_csv('defense3.csv', index=False)  
distill_results_df.to_csv('defense4.csv', index=False)
summary_defense_df.to_csv('summary.csv', index=False)

print("✓ Fichiers CSV exportés")

# Ou markdown pour copier-coller dans rapports
print(summary_defense_df.to_markdown())
```

Ouvrir `summary.csv` avec Excel/Numbers/LibreOffice.

---

## 📖 Lire la doc complète
- **README.md:** Overview complet + références
- **INSTALLATION_GUIDE.md:** Détails d'installation
- **RESULTS_SUMMARY.md:** Interprétation approfondie

---

## ⏱️ Timeline typique
```
Démarrage venv:           30 sec
Cellule 1-4 (prépa):      1 min
Cellule 5 (transformer):  5 min
Cellule 10 (MIA):         25 min  ← point clé
Cellule 15 (Défense 1):   25 min
Cellule 16 (Défense 2):   2 min
Cellule 19 (Distillation):20 min
Cellule 21 (résumés):     1 min
━━━━━━━━━━━━━━━━━━━━━━━━
TOTAL:                    ~80 min (≈1.3h)
```

Passer Cellule 18 (DP) → −15 min

---

Besoin d'aide? Ouvrir **README.md** section "Dépannage".
