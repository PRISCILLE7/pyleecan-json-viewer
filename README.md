#  Pyleecan JSON Viewer & Validator - Enhanced v2.0

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

Application Python avancée avec interface graphique pour visualiser, analyser, valider et exporter des fichiers JSON générés avec Pyleecan. Cette application offre une suite complète d'outils pour l'analyse de machines électriques et de simulations.

##  Fonctionnalités principales

###  **Gestion de fichiers**
- **Sélection multiple** : Ouverture et analyse de plusieurs fichiers JSON simultanément
- **Support complet** : Fichiers d'entrée et de sortie Pyleecan
- **Validation automatique** : Vérification de l'intégrité des fichiers
- **Interface intuitive** : Navigation facile avec onglets organisés

###  **Validation et analyse**
- **Validation structurelle** : Vérification de la structure JSON
- **Validation des paramètres** : Contrôle des plages de valeurs selon les standards Pyleecan
- **Analyse des défauts** : Détection automatique des problèmes courants
- **Diagnostic système** : Vérification de l'environnement d'exécution

###  **Analyse de simulation**
- **Analyse magnétique** : Extraction et visualisation des données magnétiques
- **Analyse électrique** : Paramètres électriques et de bobinage
- **Analyse structurelle** : Géométrie stator/rotor et matériaux
- **Séries temporelles** : Données temporelles et spatiales

###  **Export et reporting**
- **Export CSV** : Export des données d'analyse en format CSV
- **Export temporel** : Séries temporelles pour analyse externe
- **Export spatial** : Données spatiales pour visualisation
- **Rapports détaillés** : Résumés complets avec statistiques

###  **Paramètres critiques validés**

| Paramètre | Plage | Unité | Description |
|-----------|-------|-------|-------------|
| `stator.slot.H0` | 0.1 - 50.0 | mm | Hauteur d'ouverture d'encoche stator |
| `stator.slot.W0` | 0.1 - 20.0 | mm | Largeur d'ouverture d'encoche stator |
| `rotor.hole[0].H0` | 0.1 - 50.0 | mm | Hauteur d'ouverture d'alésage rotor |
| `rotor.hole[0].W0` | 0.1 - 20.0 | mm | Largeur d'ouverture d'alésage rotor |
| `Ntcoil` | 1 - 1000 | - | Nombre de spires par bobine |

##  Installation

### Prérequis
- **Python 3.8** ou supérieur
- **Modules standard** : Aucune dépendance externe requise
- **Espace disque** : 100 MB minimum pour les fichiers d'exemple

### Installation rapide
```bash
# 1. Cloner le projet
git clone https://github.com/votre-username/pyleecan-json-viewer.git
cd pyleecan-json-viewer

# 2. Lancer l'application
python app.py
```

### Installation manuelle
1. Téléchargez le projet
2. Naviguez vers le dossier : `cd App_Json`
3. Lancez l'application : `python app.py`

##  Guide d'utilisation

###  **Démarrage rapide**

1. **Lancez l'application** : `python app.py`
2. **Sélectionnez vos fichiers** : Cliquez sur "Sélectionner fichier(s)"
3. **Validez les données** : Cliquez sur "Valider"
4. **Analysez les simulations** : Cliquez sur "Analyser Simulation"
5. **Exportez les résultats** : Utilisez les boutons d'export

###  **Navigation dans les onglets**

####  **Onglet "Structure JSON"**
- **Arborescence interactive** : Navigation dans la structure JSON
- **Recherche rapide** : Trouvez facilement les paramètres
- **Affichage hiérarchique** : Organisation claire des données

####  **Onglet "Paramètres critiques"**
- **Validation visuelle** : Indicateurs colorés ( OK,  Erreur)
- **Valeurs détaillées** : Affichage des paramètres avec unités
- **Statut global** : Vue d'ensemble de la validation

####  **Onglet "Validation"**
- **Résumé des erreurs** : Liste détaillée des problèmes
- **Avertissements** : Informations importantes
- **Statut final** : Sain/Défectueux avec pourcentage

####  **Onglet "Analyse des défauts"**
- **Détection automatique** : Identification des problèmes courants
- **Solutions proposées** : Suggestions de correction
- **Analyse approfondie** : Diagnostic détaillé

####  **Onglet "Analyse de simulation"**
- **Données magnétiques** : Flux, induction, forces
- **Paramètres électriques** : Courants, tensions, puissances
- **Séries temporelles** : Évolution temporelle des grandeurs

####  **Onglet "Diagnostic système"**
- **État du système** : Espace disque, permissions
- **Vérifications** : Environnement Python, modules
- **Recommandations** : Optimisations possibles

###  **Export des données**

#### Export CSV standard
```python
# Export des résultats de validation
# Export des séries temporelles
# Export des données spatiales
```

#### Formats supportés
- **CSV** : Compatible Excel, Python, MATLAB
- **JSON** : Données structurées
- **Rapports** : Résumés textuels

##  Architecture du projet

```
App_Json/
├──  app.py                          # Application principale (Interface Tkinter)
├──  utils.py                        # Utilitaires de validation et parsing
├──  simulation_analyzer.py          # Analyseur de simulations avancé
├──  requirements.txt                # Dépendances Python
├──  README.md                       # Documentation principale
├──  INSTALLATION.md                 # Guide d'installation détaillé
├──  GUIDE_AMELIORATIONS.md          # Guide d'améliorations
├──  GUIDE_EXPORT_CSV.md             # Guide d'export CSV
├──  INTEGRATION_SIMULATION_COMPLETE.md # Documentation d'intégration
├──  SIMULATION_ANALYSIS_README.md   # Documentation d'analyse
├──  SOLUTION_FEMM_DEFECTS.md        # Solutions pour les défauts FEMM
├──  TROUBLESHOOTING.md              # Guide de dépannage
├──  exemple_*.json                  # Fichiers d'exemple
├──  FEMM_simulation.json            # Données de simulation d'exemple
└──  .gitignore                      # Fichiers à ignorer par Git
```

###  **Classes principales**

#### `PyleecanJsonViewer` (app.py)
- **Interface graphique** : Gestion complète de l'UI
- **Gestion des événements** : Interactions utilisateur
- **Coordination** : Orchestration des analyses

#### `PyleecanValidator` (utils.py)
- **Validation** : Contrôle de la structure et des valeurs
- **Extraction** : Récupération des paramètres critiques
- **Analyse** : Diagnostic des problèmes

#### `PyleecanSimulationAnalyzer` (simulation_analyzer.py)
- **Analyse magnétique** : Traitement des données magnétiques
- **Analyse électrique** : Paramètres électriques
- **Export** : Génération de rapports CSV

#### `JsonTreeBuilder` (utils.py)
- **Construction d'arborescence** : Visualisation JSON
- **Navigation** : Interface de parcours des données

##  Exemples d'utilisation

###  **Validation d'un fichier simple**
```python
# 1. Lancez l'application
python app.py

# 2. Sélectionnez un fichier JSON Pyleecan
# 3. Cliquez sur "Valider"
# 4. Consultez les résultats dans les onglets
```

###  **Analyse de simulation complète**
```python
# 1. Sélectionnez un fichier de simulation
# 2. Cliquez sur "Analyser Simulation"
# 3. Explorez les données magnétiques et électriques
# 4. Exportez les séries temporelles
```

###  **Comparaison de plusieurs fichiers**
```python
# 1. Sélectionnez plusieurs fichiers JSON
# 2. Validez tous les fichiers
# 3. Cliquez sur "Résumé" pour la comparaison
# 4. Exportez le rapport comparatif
```

##  Gestion des erreurs

### Types d'erreurs gérées
- ** Fichiers JSON malformés** : Parsing et validation
- ** Paramètres manquants** : Détection et signalement
- ** Valeurs hors plage** : Validation selon standards Pyleecan
- ** Erreurs de structure** : Vérification des sections requises
- ** Problèmes d'export** : Gestion robuste des fichiers

### Messages d'erreur
- **Clairs et informatifs** : Description précise des problèmes
- **Solutions suggérées** : Conseils de correction
- **Localisation** : Indication de l'emplacement des erreurs

##  Support et dépannage

### Vérifications préliminaires
1. **Python 3.8+** : `python --version`
2. **Fichiers JSON valides** : Vérifiez la syntaxe
3. **Permissions** : Droits d'écriture dans le dossier
4. **Espace disque** : Au moins 100 MB disponibles

### Ressources d'aide
- ** Documentation** : Consultez les guides détaillés
- ** Diagnostic** : Utilisez l'onglet "Diagnostic système"
- ** Dépannage** : Voir `TROUBLESHOOTING.md`
- ** Améliorations** : Consultez `GUIDE_AMELIORATIONS.md`

##  Contribution

### Comment contribuer
1. **Fork** le projet
2. **Créez** une branche pour votre fonctionnalité
3. **Commitez** vos changements
4. **Poussez** vers la branche
5. **Ouvrez** une Pull Request

### Standards de code
- **PEP 8** : Style de code Python
- **Docstrings** : Documentation des fonctions
- **Tests** : Validation des nouvelles fonctionnalités
- **README** : Mise à jour de la documentation

##  Licence

Ce projet est fourni sous licence MIT pour l'utilisation avec Pyleecan.

##  Remerciements

- **Pyleecan** : Pour l'excellent framework de simulation
- **Python** : Pour l'écosystème de développement
- **Tkinter** : Pour l'interface graphique native
- **Contributeurs** : Pour les améliorations continues

---

**⭐ Si ce projet vous aide, n'hésitez pas à le star sur GitHub !**

** Contact** : Pour toute question ou suggestion, ouvrez une issue sur GitHub. 