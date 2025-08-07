# 🔧 Guide de Dépannage - Erreurs Courantes

## ❌ Erreur AttributeError: 'CondType12' object has no attribute 'sigma'

### 🔍 **Cause du problème**
L'objet `winding.conductor` est de type `CondType12` et n'a pas d'attribut `sigma` directement accessible.

### ✅ **Solutions**

#### **Solution 1 : Utiliser la version finale corrigée**
Copiez le contenu de `notebook_block_18_final.py` dans votre bloc 18. Cette version :
- Essaie plusieurs méthodes d'accès à la conductivité
- Gère les erreurs gracieusement
- Continue même si certaines propriétés ne sont pas modifiables

#### **Solution 2 : Diagnostic manuel**
Ajoutez ce code dans un bloc séparé pour comprendre la structure :

```python
# Diagnostic de la structure winding
winding = simu_defect1.machine.stator.winding
print(f"Type de winding: {type(winding)}")
print(f"Attributs: {dir(winding)}")

if hasattr(winding, 'conductor'):
    conductor = winding.conductor
    print(f"Type de conductor: {type(conductor)}")
    print(f"Attributs conductor: {dir(conductor)}")
```

#### **Solution 3 : Modification manuelle**
Si le diagnostic révèle la structure, modifiez manuellement :

```python
# Exemple selon la structure trouvée
if hasattr(winding.conductor, 'cond_mat'):
    winding.conductor.cond_mat.elec.sigma = 3.5e7
elif hasattr(winding.conductor, 'elec'):
    winding.conductor.elec.sigma = 3.5e7
```

## ❌ Erreur lors de la simulation FEMM

### 🔍 **Causes possibles**
1. Dimensions encore trop petites
2. Problèmes de maillage
3. Propriétés de matériaux non définies

### ✅ **Solutions**

#### **Vérifier les dimensions**
```python
# Vérification des dimensions
slot = simu_defect1.machine.stator.slot
hole = simu_defect1.machine.rotor.hole[0]

print(f"stator.slot.H0: {slot.H0} mm")
print(f"stator.slot.W0: {slot.W0} mm")
print(f"rotor.hole.H0: {hole.H0} mm")
print(f"rotor.hole.W0: {hole.W0} mm")

# Toutes doivent être ≥ 0.01 mm
```

#### **Augmenter le seuil FEMM**
Si les erreurs persistent, augmentez le seuil :

```python
FEMM_MIN = 0.02  # Au lieu de 0.01
```

## ❌ Erreur de comparaison des résultats

### 🔍 **Cause**
La fonction `compare_simulation_results` n'existe pas ou a des paramètres différents.

### ✅ **Solutions**

#### **Solution 1 : Vérifier la fonction**
```python
# Vérifier si la fonction existe
if 'compare_simulation_results' in globals():
    print("Fonction disponible")
else:
    print("Fonction non trouvée")
```

#### **Solution 2 : Comparaison manuelle**
```python
# Comparaison manuelle des résultats
print("Résultats de la simulation corrigée:")
print(f"Couple: {out_defect1_fixed.mag.Tem_av}")
print(f"Courant: {out_defect1_fixed.elec.Irms}")
```

## ❌ Erreur de propriétés manquantes

### 🔍 **Causes**
- Structure de machine différente
- Version de Pyleecan différente
- Propriétés non initialisées

### ✅ **Solutions**

#### **Vérification de la structure**
```python
# Vérifier la structure complète
print("Structure de la machine:")
print(f"Stator: {dir(simu_defect1.machine.stator)}")
print(f"Rotor: {dir(simu_defect1.machine.rotor)}")
```

#### **Initialisation des propriétés**
```python
# Initialiser les propriétés manquantes
if not hasattr(simu_defect1.machine.stator, 'mat_type'):
    # Créer la structure manquante
    pass
```

## 🎯 **Recommandations générales**

### **1. Utiliser la version finale**
Le fichier `notebook_block_18_final.py` est conçu pour gérer tous les cas d'erreur.

### **2. Exécuter étape par étape**
Testez chaque section séparément pour identifier le problème exact.

### **3. Vérifier les versions**
Assurez-vous d'utiliser une version compatible de Pyleecan.

### **4. Sauvegarder avant modification**
Toujours sauvegarder votre machine avant de la modifier.

## 📞 **Support**

Si vous rencontrez encore des problèmes :

1. **Exécutez le diagnostic** : `diagnostic_winding.py`
2. **Vérifiez les logs** : Regardez les messages d'erreur détaillés
3. **Testez avec la version simple** : `notebook_block_18_simple.py`
4. **Consultez la documentation** : `SOLUTION_FEMM_DEFECTS.md`

---

**✅ La plupart des erreurs sont résolues avec la version finale corrigée !** 