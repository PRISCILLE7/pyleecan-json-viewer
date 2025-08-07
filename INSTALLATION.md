# Installation et Utilisation Rapide

##  Démarrage rapide

1. **Vérifiez Python** : Assurez-vous d'avoir Python 3.8+ installé
   ```bash
   python --version
   ```

2. **Lancez l'application** :
   ```bash
   python app.py
   ```

3. **Testez l'application** :
   ```bash
   python test_app.py
   ```

##  Structure du projet

```
App_Json/
├── app.py                    # Interface graphique principale
├── utils.py                  # Fonctions de validation et parsing
├── test_app.py              # Script de test
├── debug_test.py            # Script de debug (optionnel)
├── exemple_machine.json     # Fichier JSON d'exemple valide
├── exemple_erreur.json      # Fichier JSON avec erreurs
├── requirements.txt         # Dépendances (vide - modules standard)
├── README.md               # Documentation complète
└── INSTALLATION.md         # Ce fichier
```

##  Fonctionnalités testées

- **Validation des fichiers JSON** : Extraction et validation des paramètres critiques
-  **Interface graphique** : Interface Tkinter fonctionnelle avec onglets
-  **Affichage arborescent** : Visualisation de la structure JSON
-  **Validation des plages** : Vérification des valeurs selon les standards Pyleecan
-  **Gestion des erreurs** : Messages d'erreur clairs et informatifs
-  **Comparaison multiple** : Possibilité de valider plusieurs fichiers

##  Paramètres validés

| Paramètre | Plage | Statut |
|-----------|-------|--------|
| `stator.slot.H0` | 0.1 - 50.0 mm |  
| `stator.slot.W0` | 0.1 - 20.0 mm |  
| `rotor.hole[0].H0` | 0.1 - 50.0 mm |  
| `rotor.hole[0].W0` | 0.1 - 20.0 mm |  
| `Ntcoil` | Toute valeur |  

##  Tests inclus

- **exemple_machine.json** : Fichier valide avec tous les paramètres
- **exemple_erreur.json** : Fichier avec valeurs hors plage pour tester la validation

##  Interface utilisateur

L'application propose 3 onglets principaux :

1. **Structure JSON** : Affichage arborescent du fichier
2. **Paramètres critiques** : Valeurs des paramètres avec indicateurs visuels
3. **Validation** : Résumé des erreurs et avertissements

##  Résolution de problèmes

### Erreur "Module not found"
- Vérifiez que vous êtes dans le bon dossier
- Assurez-vous que Python 3.8+ est installé

### Interface ne s'affiche pas
- Vérifiez que Tkinter est disponible : `python -c "import tkinter"`

### Fichiers JSON non reconnus
- Vérifiez la syntaxe JSON
- Assurez-vous que les sections `stator` et `rotor` sont présentes

##  Support

Pour toute question, consultez le fichier `README.md` pour la documentation complète. 