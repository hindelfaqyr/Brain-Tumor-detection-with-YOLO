# Person 2 – Model Training & Development

## 1. Présentation

Cette partie du projet **Brain Tumor Detection with YOLO** est consacrée à l'entraînement du modèle de Deep Learning pour détecter et classifier les tumeurs cérébrales à partir d'images IRM.

Person 2 est responsable de la configuration, de l'entraînement et de la sauvegarde du modèle YOLO11n.

Le modèle entraîné est ensuite transmis à Person 3 pour effectuer l'évaluation des performances et développer l'interface utilisateur.

## 2. Objectifs

Les principaux objectifs sont :

- Configurer l'environnement d'entraînement.
- Utiliser le dataset préparé par Person 1.
- Configurer le modèle YOLO11n.
- Entraîner le modèle sur les quatre classes.
- Sauvegarder les meilleurs poids du modèle.
- Générer les résultats et les graphiques d'entraînement.
- Fournir le modèle entraîné à Person 3 pour l'évaluation.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| YOLO11n | Modèle de détection |
| Ultralytics | Entraînement et gestion du modèle |
| PyTorch | Framework Deep Learning |
| Google Colab | Environnement d'entraînement |
| OpenCV | Traitement des images |
| NumPy | Manipulation des données |
| Matplotlib | Visualisation des résultats |

## 4. Dataset utilisé

Le modèle utilise le dataset préparé par Person 1 :

**YOLO Dataset – 4 Classes**

Les quatre classes sont :

| ID | Classe |
|---|---|
| 0 | Glioma |
| 1 | Meningioma |
| 2 | No Tumor |
| 3 | Pituitary |

Répartition du dataset :

| Ensemble | Nombre d'images |
|---|---:|
| Training | 4 737 |
| Validation | 512 |
| Total | 5 249 |

## 5. Modèle utilisé

**Architecture : YOLO11n**

YOLO11n est une version légère de YOLO11 adaptée à la détection d'objets avec un nombre relativement réduit de paramètres.

Caractéristiques du modèle :

- Architecture : YOLO11n
- Nombre de paramètres : 2 597 780
- Nombre de couches après fusion : 101
- Complexité : 6.4 GFLOPs

## 6. Structure du dossier

```text
person_2_model_training/
│
├── weights/
│   ├── best.pt
│   └── last.pt
│
├── results/
│   ├── results.csv
│   ├── results.png
│   └── confusion_matrix.png
│
├── notebooks/
│   └── brain_tumor_yolo11n_training.ipynb
│
└── README.md
```

## 7. Entraînement du modèle

L'entraînement a été réalisé avec Ultralytics YOLO11n dans Google Colab.

Le processus comprend :

1. Installation des bibliothèques nécessaires.
2. Chargement du dataset.
3. Configuration du fichier `data.yaml`.
4. Initialisation du modèle YOLO11n.
5. Entraînement sur les images de Training.
6. Validation pendant l'entraînement.
7. Sauvegarde des poids et des résultats.

Exemple de code d'entraînement :

```python
from ultralytics import YOLO

# Charger le modèle YOLO11n
model = YOLO("yolo11n.pt")

# Entraînement
results = model.train(
    data="data.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    project="runs/detect",
    name="brain_tumor_training"
)
```

*Les paramètres ci-dessus représentent un exemple de configuration ; ils ne constituent pas une confirmation des paramètres exacts utilisés pendant l'entraînement.*

## 8. Fichiers générés

### best.pt

Contient les poids du meilleur modèle obtenu pendant l'entraînement. Ce fichier est utilisé par Person 3 pour l'évaluation et la détection.

### last.pt

Contient les poids enregistrés à la dernière époque d'entraînement.

### results.csv

Contient les valeurs des métriques enregistrées pendant les différentes époques.

### results.png

Présente les courbes d'évolution des performances et des pertes pendant l'entraînement.

### confusion_matrix.png

Présente la matrice de confusion générée pendant le processus d'entraînement ou de validation.

## 9. Collaboration avec Person 3

Après l'entraînement, Person 2 fournit les fichiers nécessaires à Person 3 :

- `best.pt` : modèle utilisé pour l'évaluation.
- `last.pt` : sauvegarde du dernier état du modèle.
- `results.csv` : historique des métriques.
- `results.png` : visualisation de l'entraînement.

Person 3 utilise ensuite `best.pt` pour calculer les métriques finales et développer l'interface Streamlit.

## 10. Conclusion

Le travail de Person 2 consiste à développer et entraîner le modèle YOLO11n sur le dataset de quatre classes de tumeurs cérébrales.

Le modèle entraîné constitue une étape essentielle du projet, puisqu'il permet à Person 3 de réaliser l'évaluation des performances et de mettre en place une interface interactive de détection.

---

**Responsable : Person 2 – Model Training & Development**

**Projet : Brain Tumor Detection with YOLO**