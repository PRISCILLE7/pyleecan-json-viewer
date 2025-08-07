# 📊 Guide d'Export CSV - Fonctionnalités d'Export et Téléchargement

## 🎯 Vue d'ensemble

Ce guide explique comment utiliser les nouvelles fonctionnalités d'**export et téléchargement au format CSV** intégrées dans l'application Pyleecan JSON Viewer. Ces fonctionnalités permettent de sauvegarder les résultats d'analyse et les séries temporelles pour une utilisation ultérieure.

## 🚀 Fonctionnalités d'Export Disponibles

### **1. Export de l'Analyse Complète**
- **Contenu** : Tous les paramètres extraits de la simulation
- **Format** : CSV structuré avec sections
- **Utilisation** : Documentation complète des paramètres

### **2. Export des Séries Temporelles** ⭐
- **Contenu** : Courants statoriques, temps, angle rotor
- **Format** : CSV avec colonnes temporelles
- **Utilisation** : Analyse des courants dans le temps

### **3. Export du Résumé de Validation**
- **Contenu** : Résumé de plusieurs fichiers analysés
- **Format** : CSV avec statistiques comparatives
- **Utilisation** : Comparaison entre simulations

## 🔧 Utilisation dans l'Application

### **Étape 1 : Sélectionner des Fichiers**
1. Lancer l'application : `python app.py`
2. Cliquer sur "Sélectionner fichier(s)"
3. Choisir des fichiers JSON de simulation Pyleecan

### **Étape 2 : Analyser les Données**
1. Cliquer sur "Analyser Simulation" pour extraire les données
2. Vérifier les résultats dans l'onglet "Analyse Simulation"

### **Étape 3 : Exporter au Format CSV**
1. Cliquer sur "Exporter CSV"
2. Choisir le type d'export dans la fenêtre de dialogue :
   - **Analyse complète de simulation**
   - **Séries temporelles (courants, temps, angle)**
   - **Résumé de validation**
3. Choisir l'emplacement de sauvegarde
4. Confirmer l'export

## 📊 Types d'Export Détaillés

### **1. Export des Séries Temporelles** ⭐

#### **Structure du Fichier CSV**
```csv
Temps (s),Angle (rad),Courant_Phase_1 (A),Courant_Phase_2 (A),Courant_Phase_3 (A)
0.0,0.0,-191.51,-43.41,234.92
0.00015625,0.003068,-180.23,-50.12,230.35
0.0003125,0.006136,-168.45,-56.78,225.23
...
```

#### **Données Extraites**
- **128 pas temporels** sur ~19.8 ms
- **3 phases de courant** (système triphasé)
- **2048 pas angulaires** pour la résolution spatiale
- **Fréquence d'échantillonnage** : 6400 Hz

#### **Caractéristiques des Courants**
- **RMS par phase** : ~176.78 A
- **Amplitude max** : ~249 A
- **Fréquence estimée** : ~201.57 Hz
- **Forme d'onde** : Sinusoïdale triphasée

### **2. Export de l'Analyse Complète**

#### **Structure du Fichier CSV**
```csv
=== INFORMATIONS GÉNÉRALES ===
Nom de simulation,FEMM_simulation
Machine,Toyota_Prius.json
Type de fichier,Entrée
Résultats disponibles,Oui

=== PARAMÈTRES D'ENTRÉE ===
time_steps,128
time_duration,0.01984375
current_phases,3
rotor_speed,3000
electrical_frequency,200.0

=== PARAMÈTRES MAGNÉTIQUES ===
calculation_type,MagFEMM
temperature,60
workers,4
torque_calculation,True
...
```

### **3. Export du Résumé de Validation**

#### **Structure du Fichier CSV**
```csv
Fichier,Simulation,Machine,Type,Résultats,Courants_RMS,Fréquence_Hz,Vitesse_RPM,Température_°C,Workers,Erreurs,Avertissements
FEMM_simulation.json,FEMM_simulation,Toyota_Prius.json,Entrée,Oui,176.78,200.0,3000,60,4,0,0
```

## 📈 Exemples d'Utilisation

### **Exemple 1 : Analyse des Courants Statoriques**
```python
# Après export des séries temporelles
import pandas as pd

# Charger les données CSV
df = pd.read_csv('series_temporelles.csv')

# Analyser les courants
print(f"Durée de simulation: {df['Temps (s)'].max():.3f} s")
print(f"Courant RMS Phase 1: {df['Courant_Phase_1 (A)'].std():.2f} A")
print(f"Fréquence estimée: {1/(df['Temps (s)'].diff().mean()*2):.1f} Hz")
```

### **Exemple 2 : Visualisation des Courants**
```python
import matplotlib.pyplot as plt

# Tracer les courants des 3 phases
plt.figure(figsize=(12, 6))
plt.plot(df['Temps (s)'], df['Courant_Phase_1 (A)'], label='Phase 1')
plt.plot(df['Temps (s)'], df['Courant_Phase_2 (A)'], label='Phase 2')
plt.plot(df['Temps (s)'], df['Courant_Phase_3 (A)'], label='Phase 3')
plt.xlabel('Temps (s)')
plt.ylabel('Courant (A)')
plt.title('Courants Statoriques - Simulation Pyleecan')
plt.legend()
plt.grid(True)
plt.show()
```

### **Exemple 3 : Analyse Statistique**
```python
# Statistiques des courants
stats = df[['Courant_Phase_1 (A)', 'Courant_Phase_2 (A)', 'Courant_Phase_3 (A)']].describe()
print("Statistiques des courants:")
print(stats)
```

## 🔍 Validation des Données Exportées

### **Vérifications Automatiques**
- ✅ **En-têtes corrects** : Colonnes temps, angle, courants
- ✅ **Données numériques** : Toutes les valeurs sont des nombres
- ✅ **Nombre de lignes** : 128 lignes de données temporelles
- ✅ **Cohérence** : 3 phases de courant, 1 colonne temps, 1 colonne angle

### **Tests de Qualité**
```python
# Vérification de la qualité des données
def validate_csv_export(file_path):
    df = pd.read_csv(file_path)
    
    # Vérifications
    assert len(df) == 128, "Nombre de lignes incorrect"
    assert len(df.columns) == 5, "Nombre de colonnes incorrect"
    assert df['Temps (s)'].is_monotonic_increasing, "Temps non croissant"
    assert df['Angle (rad)'].max() > 6.0, "Angle insuffisant"
    
    print("✅ Validation réussie")
```

## ⚠️ Limitations et Notes

### **Compatibilité**
- ✅ **Format CSV standard** : Compatible avec Excel, Python, R
- ✅ **Encodage UTF-8** : Support des caractères spéciaux
- ✅ **Séparateur virgule** : Standard international

### **Taille des Fichiers**
- **Séries temporelles** : ~10-50 KB (128 lignes)
- **Analyse complète** : ~5-20 KB (paramètres)
- **Résumé** : ~1-5 KB (statistiques)

### **Performance**
- **Export rapide** : < 1 seconde pour 128 points
- **Mémoire optimisée** : Pas de chargement complet en mémoire
- **Gestion d'erreurs** : Validation des données avant export

## 🛠️ Dépannage

### **Problèmes Courants**

#### **1. Erreur de Permission**
```
Erreur: Permission denied
Solution: Vérifier les droits d'écriture dans le dossier
```

#### **2. Fichier CSV Vide**
```
Problème: Aucune donnée exportée
Solution: Vérifier que l'analyse a été effectuée avant l'export
```

#### **3. Données Manquantes**
```
Problème: Colonnes vides dans le CSV
Solution: Vérifier que le fichier JSON contient les données temporelles
```

### **Solutions**

#### **Vérification des Données**
```python
# Vérifier que les données sont disponibles
if not self.simulation_results:
    print("❌ Aucune analyse effectuée")
    return False
```

#### **Test d'Export Manuel**
```python
# Test d'export manuel
analyzer = PyleecanSimulationAnalyzer()
result = analyzer.analyze_simulation_file("FEMM_simulation.json")
success = analyzer.export_time_series_to_csv(result, "test.csv")
print(f"Export réussi: {success}")
```

## 📞 Support

### **Logs d'Erreur**
- Vérifier la console pour les messages d'erreur détaillés
- Les erreurs sont affichées dans l'interface utilisateur

### **Tests Automatisés**
```bash
# Exécuter les tests d'export
python test_csv_export.py
```

### **Documentation**
- Guide complet : `GUIDE_EXPORT_CSV.md`
- Tests de validation : `test_csv_export.py`
- Exemples d'utilisation : Scripts de démonstration

---

**Version** : 1.0  
**Date** : 2024  
**Compatibilité** : Pyleecan JSON Simulation Files  
**Format** : CSV Standard (UTF-8) 