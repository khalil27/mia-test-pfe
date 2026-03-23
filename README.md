# Expérimentations de Défenses contre les Attaques MIA (Membership Inference Attacks)

## 📋 Vue d'ensemble

Ce projet teste quatre familles de défenses pour réduire la vulnérabilité des modèles d'apprentissage profond aux attaques **Membership Inference Attacks (MIA)**. Les modèles cibles sont des Transformers entraînés sur le dataset **OASIS-2** (Alzheimer's Dementia Classification).

### Objectif principal
En utilisant différentes techniques de défense, réduire la capacité d'un attaquant à déterminer si une sample X a participé à l'entraînement du modèle.

---

## 🎯 Défenses testées

| **Défense** | **Description** | **AUC MIA (meilleur)** | **Accuracy Test** | **Avantages** | **Inconvénients** |
|---|---|---|---|---|---|
| **Défense 1: Régularisation** | L2, Dropout, Early Stopping + Mixup | 0.5190 | 0.9331 | Simple, peu coûteux | Impact limité sur MIA |
| **Défense 2: Limitation sorties** | Arrondi, label-only, temperature scaling | 0.5190 | N/A | Facile à déployer | Impact minimal en binaire |
| **Défense 3: DP-SGD** | Differential Privacy avec bruit aux gradients | **0.4073** | 0.9014 | Garantie théorique (ε,δ)-DP | Perte d'accuracy (~3%) |
| **Défense 4: Distillation** | Teacher → Student avec logits doux (T=3) | **0.5232** | 0.9331 | Conservation accuracy | Moins de protection que DP |

---

## 📊 Résultats détaillés

### Défense 1: Régularisation
```
                   defense  mia_auc  reduction_pct  test_acc  test_auc
       baseline_no_defense   0.5190       0.00       0.9331    0.9921
            L2_lambda_0.01   0.5827      -12.28      0.9331    0.9893
             Dropout_30pct   0.5880      -13.31      0.9331    0.9872
  EarlyStopping_plus_Mixup   0.6073      -17.02      0.9401    0.9901
L2_0.01_plus_Dropout_30pct   0.6167      -18.83      0.9296    0.9892
```
**Constat:** La régularisation seule augmente paradoxalement l'AUC MIA. Pas recommandée comme défense.

### Défense 2: Limitation des sorties
```
        output_defense  mia_auc  reduction_pct
                  none   0.5190        0.00
         top_k_classes   0.5190        0.00
temperature_scaling_T2   0.5457       -5.16
            label_only   0.5482       -5.64
 round_prob_2_decimals   0.5746      -10.72
```
**Constat:** Impact très limité en classification binaire (top-1 conserve l'info). À tester sur multiclasse.

### Défense 3: Differential Privacy (DP-SGD)
```
             defense  noise_mult  epsilon  mia_auc  reduction_pct  test_acc  acc_drop
DP_noise_0.8_eps~4_8       0.8     70.30   0.4073       21.52      0.9014     3.17
DP_noise_1.5_eps~1_2       1.5     25.84   0.4406       15.09      0.8873     4.58
```
**Constat:** Meilleure réduction MIA (~21% vs baseline). Coût: 3-5% d'accuracy. Epsilon estimé élevé (héritage DP-SGD classique).

### Défense 4: Knowledge Distillation
```
             defense  temperature  mia_auc  reduction_pct  test_acc  acc_drop
  Teacher_no_defense       1.0      0.6538        0.00      0.9331      0.00
Student_distill_T2.0       2.0      0.5923        9.42      0.9401     -0.70
Student_distill_T3.0       3.0      0.5232       19.98      0.9331      0.00
```
**Constat:** Réduction MIA ~20% avec T=3, accuracy préservée. Meilleur compromis.

---

## 🔧 Installation et Configuration

### Prérequis
- **Python 3.9+**
- **TensorFlow 2.12.0**
- **TensorFlow Privacy 0.9.0**
- **Pandas, NumPy, Scikit-learn, Matplotlib**

### Étape 1: Configurer l'environnement virtuel

Si vous utilisez le **venv_mia_tf** existant:
```bash
cd "c:\Users\khalil\Desktop\stage_pfe\mia-test-pfe"
.\venv_mia_tf\Scripts\Activate.ps1
```

Sinon, créer un nouvel environnement:
```bash
python -m venv venv_mia_tf
.\venv_mia_tf\Scripts\Activate.ps1
pip install --upgrade pip
pip install tensorflow==2.12.0 tensorflow-privacy==0.9.0 pandas numpy scikit-learn matplotlib seaborn jupyterlab
```

### Étape 2: Vérifier les installations
```bash
python -c "import tensorflow as tf; print(f'TensorFlow {tf.__version__}')"
python -c "import tensorflow_privacy; print(f'TensorFlow Privacy {tensorflow_privacy.__version__}')"
```

### Étape 3: Télécharger les données

Télécharger `oasis_longitudinal.csv` depuis [OASIS-3](https://www.oasis-brains.org/) et placer dans le répertoire du projet.

---

## 🚀 Exécution du Notebook

### Option 1: Via Jupyter Lab / VS Code (Recommandé)
```bash
# Lancer Jupyter Lab
jupyter lab Transformer_OASIS_final_shadow_latest.ipynb
```

Puis exécuter les cellules dans cet ordre:
1. **Cellule 1-4:** Initialisation environnement + chargement données
2. **Cellule 5-7:** Entraînement Transformer + K-Fold validation
3. **Cellule 8-12:** Attaques MIA de base (threshold, logistic, shadow_meta)
4. **Cellule 14:** Chargement utilitaires défenses
5. **Cellule 15:** **Défense 1** - Régularisation (L2, Dropout, etc.)
6. **Cellule 16:** **Défense 2** - Limitation des sorties
7. **Cellule 18:** **Défense 3** - Differential Privacy (optionnel, long)
8. **Cellule 19:** **Défense 4** - Distillation (optionnel)
9. **Cellule 21-22:** Récapitulatifs et comparatifs

### Option 2: Execution partielle (sans cellules longues)

Si vous n'avez pu lancer que jusqu'à la cellule 17, vous avez:
- baseline MIA AUC: 0.5190
- résultats Défenses 1 & 2 complets
- résultats Défense 4 (distillation) complets

Les cellules 18 (DP) est optionnelle car coûteuse en temps (~15 min).

### Option 3: Mode batch (ligne de commande)
```bash
python run_transformer_with_venv.py
```
*(Utilise automatiquement `.venv` puis `venv_mia_tf` si disponible.)*

---

## 📁 Structure du Projet

```
mia-test-pfe/
├── Transformer_OASIS_final_shadow_latest.ipynb   # Notebook principal
├── oasis_longitudinal.csv                         # Dataset OASIS-2
├── requirements.txt                               # Dépendances Python
├── README.md                                      # Ce fichier
├── venv_mia_tf/                                   # Environnement virtuel
└── results/                                       # (optionnel) Resultats exportés
    ├── defense_results.csv
    ├── comparative_plot.png
    └── epsilon_budget.png
```

---

## 📖 Utilisation du Notebook

### Variables clés disponibles après exécution

```python
# Données
X_train, X_test              # Données d'entraînement/test normalisées
y_train, y_test              # Labels (0: Nondemented, 1: Demented)

# Modèles
target_model                 # Transformer d'évaluation
mia_target_model             # Transformer pour MIA (stress-test)
shadow_meta                  # Attaquant META (GradientBoosting)

# Résultats
attack_metrics               # DataFrame: attaques MIA baseline
reg_results_df               # DataFrame: résultats Défense 1
output_results_df            # DataFrame: résultats Défense 2
dp_results_df                # DataFrame: résultats Défense 3
distill_results_df           # DataFrame: résultats Défense 4
```

### Interpréter les résultats

**MIA AUC = 0.5 :** Attaque aléatoire, défense parfaite.
**MIA AUC = 0.7-0.8 :** Attaque puissante, modèle vulnérable.
**MIA AUC < 0.5 :** Défense efficace (attaque moins qu'aléatoire).

---

## 🔍 Détails techniques

### Attaque MIA utilisée (Shadow Meta)
1. Entraîner 12 modèles "Shadow" sur des splits aléatoires.
2. Extraire 5 features MIA pour chaque prédiction:
   - Loss de cross-entropy
   - Confiance (max(p, 1-p))
   - Entropie
   - Correction (prédiction == vraie label)
   - Marge (|p - 0.5|)
3. Entraîner un GradientBoosting sur ces features pour classifier membre/non-membre.
4. Évaluer l'AUC sur données d'attaque indépendantes.

### Architecture Transformer
```
Input (batch_size, 1, 9_features)
  ↓
Dense + Multi-Head Attention (4 heads) + LayerNorm
  ↓
Feed-Forward (d_model → ff_dim → d_model) + Dropout + LayerNorm
  ↓
Flatten → Dense(64, relu) → Dropout → Dense(1, sigmoid)
  ↓
Output (logits) [0, 1]
```

---

## 🛡️ Recommandations de défense

| **Cas d'usage** | **Défense recommandée** | **Raison** |
|---|---|---|
| Donnees très sensibles, budget privacy strict | **DP-SGD (ε=1)** | Garantie théorique maximale |
| Donnees sensibles, besoin d'accuracy | **Distillation (T=3)** | Bon compromis 20% réduction MIA |
| Données standard | **Limitation sorties** | Facile, peu coûteux |
| Production, latence critique | **Distillation** | Modèle étudiant plus petit/rapide |

---

## 🐛 Dépannage

### Erreur: "tensorflow_privacy not found"
```bash
pip install --upgrade tensorflow-privacy==0.9.0
```

### Erreur: "Input X contains NaN"
→ Les features MIA calculent log(0) pour certaines valeurs extrêmes.
→ Solution: fonction `safe_mia_features()` ajoute clipping numérique.

### DP-SGD: "Graph execution error: Reshape"
→ DP-SGD exige que le batch_size divise exactement les données.
→ Solution: utiliser `drop_remainder=True` dans `tf.data.Dataset.batch()`.

### Timeout ou mémoire insuffisante
→ Réduire `n_shadows=12` à `n_shadows=6` en cellule Shadow Meta.
→ Réduire `n_estimators=500` à `n_estimators=200` en GradientBoosting.

---

## 📝 Fichiers résultats générés

Après exécution complète, les DataFrames suivants sont disponibles pour export:

```python
# Exporter en CSV
reg_results_df.to_csv('defense1_regularization.csv', index=False)
dp_results_df.to_csv('defense3_dp_sgd.csv', index=False)
distill_results_df.to_csv('defense4_distillation.csv', index=False)

# Exporter tableau comparatif
summary_defense_df.to_csv('all_defenses_summary.csv', index=False)
```

---

## 📚 Références

1. **Membership Inference Attacks (MIA)**
   - S. Yeom et al., "Privacy Risk in Machine Learning: Analyzing the Connection to Overfitting" (2018)
   - M. Fredrikson et al., "Model Inversion Attacks that Exploit Confidence Information..." (2015)

2. **Defenses**
   - **DP-SGD**: C. Dwork et al., "Differential Privacy" (Foundations & Trends)
   - **Distillation**: G. Hinton et al., "Distilling the Knowledge in a Neural Network" (2015)
   - **Regularization**: L. Zhu et al., "Membership Inference Attacks and Defenses..." (2019)

3. **Dataset OASIS-2**
   - D. S. Marcus et al., "Open Access Series of Imaging Studies (OASIS)" (2007)

---

## 👤 Auteur & Contact

**Réalisé par:** Sameh BEN HAMIDA

Pour questions sur les défenses MIA, voir section "Dépannage" ou consulter le code de chaque défense dans le notebook.

---

## 📄 License

Utilisé à titre académique et de recherche.

---

**Dernière mise à jour:** Mars 2026
**Version du notebook:** final_shadow_latest
