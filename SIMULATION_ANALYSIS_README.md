# Analyse de Simulation Pyleecan - Guide d'Utilisation

## 🎯 Vue d'ensemble

Ce module ajoute des fonctionnalités d'analyse de simulation à l'application Pyleecan JSON Viewer. Il permet d'explorer et d'extraire les informations des fichiers de simulation Pyleecan, y compris les paramètres d'entrée, les configurations magnétiques et les résultats de simulation.

## 🚀 Nouvelles Fonctionnalités

### 1. **Analyseur de Simulation** (`simulation_analyzer.py`)
- **Classe `PyleecanSimulationAnalyzer`** : Analyseur principal pour les fichiers de simulation
- **Classe `SimulationResult`** : Structure de données pour stocker les résultats d'analyse
- **Méthodes d'extraction** : Paramètres d'entrée, magnétiques, électriques et structuraux

### 2. **Interface Utilisateur Intégrée**
- **Nouvel onglet "Analyse Simulation"** : Interface dédiée à l'analyse de simulation
- **Bouton "Analyser Simulation"** : Lance l'analyse des fichiers sélectionnés
- **Affichage structuré** : Paramètres d'entrée, magnétiques, résultats et erreurs

### 3. **Fonctionnalités d'Analyse**

#### 📊 **Paramètres d'Entrée**
- Courants statoriques (RMS, phases, pas temporels)
- Discretisation temporelle et angulaire
- Point de fonctionnement (vitesse rotor, fréquence électrique)
- Configuration des périodicités

#### 🧲 **Paramètres Magnétiques**
- Type de calcul (MagFEMM)
- Température magnétique
- Nombre de workers
- Configuration des slices
- Paramètres de maillage

#### ⚡ **Résultats de Simulation**
- Détection des résultats disponibles (B, Tem, Em)
- Analyse des erreurs et avertissements
- Validation de la compatibilité FEMM

## 📁 Structure des Fichiers

```
App_Json/
├── app.py                          # Application principale (modifiée)
├── simulation_analyzer.py          # Module d'analyse de simulation
├── test_simulation_integration.py  # Script de test
├── SIMULATION_ANALYSIS_README.md   # Ce fichier
└── utils.py                        # Utilitaires existants
```

## 🔧 Utilisation

### 1. **Lancement de l'Application**
```bash
cd App_Json
python app.py
```

### 2. **Analyse de Simulation**
1. Cliquer sur "Sélectionner fichier(s)" pour choisir des fichiers JSON de simulation
2. Cliquer sur "Analyser Simulation" pour lancer l'analyse
3. Consulter l'onglet "Analyse Simulation" pour voir les résultats

### 3. **Interprétation des Résultats**

#### ✅ **Fichier d'Entrée Valide**
- Contient les paramètres de configuration de simulation
- Inclut les courants, discretisation, point de fonctionnement
- Configuration magnétique complète

#### ❌ **Problèmes Détectés**
- Courants anormalement élevés
- Fréquences électriques hors plage
- Paramètres magnétiques manquants
- Erreurs de structure JSON

## 📋 Exemples de Sortie

### **Paramètres d'Entrée Extraits**
```
=== PARAMÈTRES D'ENTRÉE ===

time_steps: 128
time_duration: 0.019844
time_step: 0.00015625
angle_steps: 2048
angle_range: 6.283185307179586
current_phases: 3
current_time_steps: 128
current_rms: [176.78, 176.78, 176.78]
rotor_speed: 3000
electrical_frequency: 200.0
is_generator: False
Na_tot: 2048
Nt_tot: 128
```

### **Paramètres Magnétiques**
```
=== PARAMÈTRES MAGNÉTIQUES ===

calculation_type: MagFEMM
temperature: 60
workers: 4
torque_calculation: True
fast_draw: True
get_meshsolution: True
mmfr: True
mmfs: True
periodicity_a: True
periodicity_t: True
sliding_band: True
slice_length: 0.08382
slice_count: 2
kgeo_fineness: 1
kmesh_fineness: 1
```

## 🧪 Tests

### **Exécution des Tests**
```bash
python test_simulation_integration.py
```

### **Tests Inclus**
1. **Test du module d'analyse** : Vérification du parsing des fichiers
2. **Test avec plusieurs fichiers** : Analyse en lot
3. **Test d'intégration** : Vérification de l'intégration avec l'application

## 🔍 Fonctionnalités Avancées

### **Analyse en Lot**
```python
from simulation_analyzer import PyleecanSimulationAnalyzer

analyzer = PyleecanSimulationAnalyzer()
results = analyzer.analyze_multiple_files(file_paths)
summary = analyzer.generate_summary_report(results)
```

### **Extraction de Données Spécifiques**
```python
result = analyzer.analyze_simulation_file("simulation.json")

# Paramètres d'entrée
input_params = result.input_parameters
current_rms = input_params.get('current_rms', [])

# Paramètres magnétiques
mag_params = result.magnetic_parameters
temperature = mag_params.get('temperature', 0)
```

## ⚠️ Limitations et Notes

### **Fichiers d'Entrée vs Résultats**
- Le module distingue les fichiers d'entrée (configuration) des fichiers de résultats
- Les fichiers d'entrée contiennent les paramètres de simulation
- Les fichiers de résultats contiennent les valeurs calculées (B, Tem, Em)

### **Compatibilité**
- Compatible avec les fichiers JSON de simulation Pyleecan
- Support des structures Simu1, InputCurrent, MagFEMM
- Validation des paramètres critiques pour FEMM

### **Performance**
- Analyse rapide des fichiers JSON
- Support de l'analyse en lot
- Interface utilisateur réactive avec barre de progression

## 🛠️ Développement

### **Ajout de Nouvelles Fonctionnalités**
1. Étendre la classe `PyleecanSimulationAnalyzer`
2. Ajouter les méthodes d'extraction dans `_extract_*_parameters`
3. Mettre à jour l'interface utilisateur dans `app.py`
4. Créer des tests dans `test_simulation_integration.py`

### **Structure des Données**
```python
@dataclass
class SimulationResult:
    file_path: str
    simulation_name: str
    machine_name: str
    is_input_file: bool
    has_results: bool
    input_parameters: Dict[str, Any]
    magnetic_parameters: Dict[str, Any]
    electrical_parameters: Dict[str, Any]
    structural_parameters: Dict[str, Any]
    simulation_results: Dict[str, Any]
    errors: List[str]
    warnings: List[str]
```

## 📞 Support

Pour toute question ou problème :
1. Vérifier les logs d'erreur dans l'interface
2. Exécuter les tests de validation
3. Consulter la documentation Pyleecan pour la structure des fichiers

---

**Version** : 1.0  
**Date** : 2024  
**Compatibilité** : Pyleecan JSON Simulation Files 