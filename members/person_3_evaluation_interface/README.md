# Person 3 – Model Evaluation & User Interface

## 1. Présentation

Cette partie du projet **Brain Tumor Detection with YOLO** est consacrée à l'évaluation du modèle de détection des tumeurs cérébrales et au développement d'une interface utilisateur permettant de tester le modèle sur des images IRM.

Le travail de Person 3 intervient après la préparation du dataset (Person 1) et l'entraînement du modèle YOLO11n (Person 2).

## 2. Objectifs

Les principaux objectifs sont :

- Évaluer les performances du modèle YOLO11n.
- Calculer les métriques de détection.
- Générer les graphiques et la matrice de confusion.
- Développer une interface graphique avec Streamlit.
- Permettre à l'utilisateur de charger une image IRM.
- Afficher les prédictions et les scores de confiance.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| YOLO11n | Détection des tumeurs |
| Ultralytics | Chargement et évaluation du modèle |
| Streamlit | Interface utilisateur |
| OpenCV | Traitement des images |
| Pillow | Chargement et manipulation des images |
| JSON | Sauvegarde des métriques |

## 4. Structure du dossier

```text
person_3_evaluation_interface/
│
├── app/
│   └── app.py
│
├── outputs/
│   ├── evaluation_metrics.json
│   └── evaluation/
│       ├── confusion_matrix.png
│       ├── confusion_matrix_normalized.png
│       ├── BoxPR_curve.png
│       ├── BoxP_curve.png
│       └── BoxR_curve.png
│
├── src/
│   └── evaluation.py
│
├── tests/
│
└── README.md
```

## 5. Évaluation du modèle

Le modèle entraîné par Person 2 est utilisé pour effectuer l'évaluation sur l'ensemble de validation.

**Modèle utilisé :** YOLO11n (`best.pt`)

**Dataset :** YOLO Dataset – 4 Classes

**Nombre d'images de validation :** 512

### Métriques globales

| Métrique | Résultat |
|---|---:|
| Precision | 96.29 % |
| Recall | 92.81 % |
| mAP50 | 97.34 % |
| mAP50-95 | 77.52 % |

### Résultats par classe

| Classe | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| Glioma | 94.3 % | 86.1 % | 94.9 % | 75.1 % |
| Meningioma | 98.0 % | 98.6 % | 99.9 % | 82.4 % |
| No Tumor | 97.9 % | 99.0 % | 98.5 % | 79.1 % |
| Pituitary | 95.0 % | 87.6 % | 96.1 % | 73.4 % |

## 6. Interface utilisateur

Une interface interactive a été développée avec Streamlit.

Elle permet de :

1. Charger une image IRM au format JPG, JPEG ou PNG.
2. Afficher l'image originale.
3. Lancer la détection avec YOLO11n.
4. Afficher l'image annotée avec les prédictions.
5. Afficher les classes détectées et leurs scores de confiance.

### Lancement de l'interface

Depuis la racine du projet :

```bash
python -m streamlit run members/person_3_evaluation_interface/app/app.py
```

## 7. Exécution de l'évaluation

Pour lancer l'évaluation du modèle :

```bash
python members/person_3_evaluation_interface/src/evaluation.py
```

Les métriques et les graphiques sont sauvegardés dans le dossier `outputs/`.

## 8. Dépendances

Les principales bibliothèques nécessaires sont :

```bash
pip install ultralytics streamlit pillow opencv-python
```

## 9. Résultats et livrables

Les livrables de Person 3 comprennent :

- Le script d'évaluation `evaluation.py`.
- Le fichier des métriques `evaluation_metrics.json`.
- Les graphiques d'évaluation.
- La matrice de confusion.
- L'application Streamlit `app.py`.
- La documentation du travail réalisé.

## 10. Conclusion

Le travail de Person 3 permet de mesurer les performances du modèle YOLO11n et de rendre son utilisation plus accessible grâce à une interface interactive.

L'évaluation obtenue montre de bonnes performances sur le dataset de validation, avec un mAP50 de 97.34 %.

Cette interface constitue un prototype académique de détection assistée sur des images IRM. Elle ne remplace pas un diagnostic médical réalisé par un professionnel de santé.

---

**Responsable : Person 3 – Evaluation & Interface**  
**Projet : Brain Tumor Detection with YOLO**
