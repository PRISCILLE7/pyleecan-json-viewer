# Guide des Améliorations - Application Pyleecan JSON Viewer v2.0

##  Vue d'ensemble des Améliorations

L'application a été considérablement améliorée pour résoudre les problèmes d'export et offrir une meilleure expérience utilisateur.

##  Corrections Majeures

### 1. **Résolution du Déséquilibre 128/2048 Points**

**Problème identifié :**
- Fichier JSON : 2048 points angulaires (discretisation spatiale)
- Export CSV : 128 points temporels (discretisation temporelle)
- Incohérence dans l'extraction des données

**Solution appliquée :**
```python
#  CORRECTION - Calcul cohérent de l'angle
for i in range(len(currents)):  # 128 itérations
    # Angle instantané selon la vitesse de rotation
    current_angle = omega * current_time
    # omega = 2π * vitesse_rotor / 60 (rad/s)
```

**Résultat :**
- **128 lignes cohérentes** dans le CSV
- **Angle calculé** selon la physique de rotation
- **Pas de déséquilibre** des données

### 2. **Gestion d'Erreurs Robuste**

**Nouvelles vérifications pré-export :**
-  Espace disque (minimum 100 MB)
-  Permissions d'écriture
-  Création automatique des répertoires
-  Test d'écriture avant export

**Messages d'erreur informatifs :**
```
 Espace disque insuffisant: 50.2 MB
 Permissions insuffisantes pour écrire le fichier
 Export réussi: 128 lignes écrites
```

##  Nouvelles Fonctionnalités

### 1. **Diagnostic Système Automatique**

**Barre de statut :**
```
 Système OK | Espace: 15.2 GB | Permissions: 
```

**Onglet Diagnostic :**
- Statut du système en temps réel
- Détails de l'espace disque
- Vérification des permissions
- Informations Python et plateforme
- Recommandations automatiques

### 2. **Export Multi-Format**

**Types d'export disponibles :**

#### A. **Export Temporel (Recommandé)**
```csv
Temps (s),Angle_Instantane (rad),Vitesse_Rotor (rpm),Frequence_Electrique (Hz),Courant_Phase_1 (A),Courant_Phase_2 (A),Courant_Phase_3 (A)
0.000,0.000,3000,200.0,100.0,150.0,200.0
0.001,0.314,3000,200.0,110.0,160.0,210.0
...
```
- **128 lignes** (une par pas temporel)
- **Angle cohérent** avec la vitesse de rotation
- **Données équilibrées**

#### B. **Export Spatial Complet**
```csv
Index,Angle (rad),Angle (deg),Position_Spatiale,Description
1,0.000,0.00,Point_0001,Point angulaire 1 sur 2048
2,0.003,0.18,Point_0002,Point angulaire 2 sur 2048
...
```
- **2048 lignes** (tous les points angulaires)
- **Résolution géométrique complète**
- **Informations détaillées**

#### C. **Export Magnétique**
```csv
Type_Resultat,Valeur,Unite,Description
Couple_Electromagnetique,Disponible,N.m,Couple électromagnétique
Flux_Magnetique,Disponible,T,Densité de flux magnétique
Temperature_Magnetique,60,°C,Température magnétique
...
```

#### D. **Export Hybride**
- **3 fichiers séparés** : temporel, spatial, magnétique
- **Fichier de résumé** avec explications
- **Données complémentaires**

### 3. **Interface Utilisateur Améliorée**

**Nouveaux boutons :**
-  **Diagnostic** : Vérification système
-  **Exporter CSV** : Export amélioré
-  **Résumé** : Vue d'ensemble

**Barre de statut :**
- Informations système en temps réel
- Statut des opérations
- Messages d'erreur détaillés

##  Structure des Données

### **Fichier `FEMM_simulation.json` (Entrée)**
```json
{
  "input": {
    "Na_tot": 2048,    // ← Points angulaires
    "Nt_tot": 128,     // ← Points temporels
    "Is": { "value": [[courants]] },  // ← 128 lignes
    "angle": { "value": [...] },      // ← 2048 valeurs
    "OP": { "N0": 3000, "felec": 200 }
  }
}
```

### **Fichier `out.json` (Résultats)**
```json
{
  "mag": {
    "Tem": { ... },    // ← Couple électromagnétique
    "B": { ... },      // ← Flux magnétique
    "Em": { ... }      // ← Énergie magnétique
  }
}
```

##  Utilisation de l'Application

### **1. Lancement**
```bash
cd App_Json
python app.py
```

### **2. Diagnostic Système**
1. Cliquer sur **"Diagnostic"**
2. Vérifier le statut dans l'onglet
3. Suivre les recommandations si nécessaire

### **3. Export CSV**
1. Sélectionner les fichiers à analyser
2. Cliquer sur **"Analyser Simulation"**
3. Cliquer sur **"Exporter CSV"**
4. Choisir le type d'export :
   - **Séries temporelles** : 128 points cohérents
   - **Analyse complète** : Résumé détaillé
   - **Résumé validation** : Validation des fichiers

### **4. Types d'Export Recommandés**

#### **Pour Analyse Temporelle :**
- Choisir **"Séries temporelles"**
- Résultat : 128 lignes avec courants, temps, angle

#### **Pour Analyse Spatiale :**
- Utiliser l'export hybride
- Consulter le fichier `*_spatial.csv`

#### **Pour Résultats Complets :**
- Utiliser l'export hybride
- Consulter les 3 fichiers + résumé

## 🔍 Résolution des Problèmes

### **Erreur "Espace disque insuffisant"**
```bash
# Vérifier l'espace disponible
df -h  # Linux/Mac
dir     # Windows
```

### **Erreur "Permissions insuffisantes"**
```bash
# Vérifier les permissions du répertoire
ls -la  # Linux/Mac
dir     # Windows
```

### **Erreur "Fichier manquant"**
- Vérifier que `FEMM_simulation.json` est présent
- Vérifier que `out/out.json` est présent
- Relancer l'analyse si nécessaire

### **Export qui échoue**
1. Cliquer sur **"Diagnostic"**
2. Vérifier l'espace disque (> 100 MB)
3. Vérifier les permissions d'écriture
4. Essayer un chemin simple (ex: `C:\temp\export.csv`)

##  Avantages des Améliorations

### **1. Cohérence des Données**
-  128 points temporels cohérents
-  Angle calculé selon la physique
-  Pas de déséquilibre 128/2048

### **2. Robustesse**
-  Gestion d'erreurs complète
-  Vérifications pré-export
-  Messages informatifs

### **3. Flexibilité**
-  Export temporel pur
-  Export spatial complet
-  Export hybride
-  Export magnétique

### **4. Diagnostic**
-  Vérification système automatique
-  Barre de statut informative
-  Recommandations automatiques

##  Résumé des Corrections

| Problème | Solution | Résultat |
|----------|----------|----------|
| Déséquilibre 128/2048 | Calcul angle selon vitesse | 128 lignes cohérentes |
| Erreurs d'export | Vérifications pré-export | Export robuste |
| Messages d'erreur | Messages détaillés | Diagnostic facile |
| Permissions | Test d'écriture | Gestion automatique |
| Espace disque | Vérification préalable | Prévention d'erreurs |

##  Prochaines Étapes

1. **Tester l'application** avec vos fichiers
2. **Utiliser l'export temporel** pour les analyses
3. **Consulter le diagnostic** en cas de problème
4. **Utiliser l'export hybride** pour des données complètes

L'application est maintenant **robuste, cohérente et facile à utiliser** ! 