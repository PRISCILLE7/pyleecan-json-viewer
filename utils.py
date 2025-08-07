import json
import os
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass

@dataclass
class ValidationResult:
    """Classe pour stocker les résultats de validation"""
    is_valid: bool
    errors: List[str]
    warnings: List[str]
    extracted_params: Dict[str, Any]
    machine_name: str
    defect_type: str
    femm_compatible: bool

class PyleecanValidator:
    """Classe pour valider les fichiers JSON de Pyleecan avec détection de défauts"""
    
    # Plages de valeurs acceptables pour les paramètres critiques (ajustées)
    PARAM_RANGES = {
        'stator.slot.H0': (0.001, 50.0),  # mm - Ajusté pour inclure les petites valeurs
        'stator.slot.W0': (0.001, 20.0),  # mm - Ajusté pour inclure les petites valeurs
        'rotor.hole[0].H0': (0.001, 50.0),  # mm - Ajusté pour inclure les petites valeurs
        'rotor.hole[0].W0': (0.001, 20.0),  # mm - Ajusté pour inclure les petites valeurs
    }
    
    # Seuils critiques pour FEMM (en mm)
    FEMM_MIN_DIMENSIONS = {
        'stator.slot.H0': 0.01,  # mm - Minimum pour FEMM
        'stator.slot.W0': 0.01,  # mm - Minimum pour FEMM
        'rotor.hole[0].H0': 0.01,  # mm - Minimum pour FEMM
        'rotor.hole[0].W0': 0.01,  # mm - Minimum pour FEMM
    }
    
    # Plages pour détecter les défauts électriques
    ELECTRICAL_DEFECT_RANGES = {
        'stator.winding.Ntcoil': (8, 16),  # Nombre de tours anormal
        'stator.winding.resistance': (0.5, 2.0),  # Résistance augmentée
        'stator.winding.conductor.sigma': (3.0e7, 6.0e7),  # Conductivité dégradée
    }
    
    # Plages pour détecter les défauts magnétiques
    MAGNETIC_DEFECT_RANGES = {
        'stator.mat_type.mag.mur_lin': (500, 1200),  # Perméabilité réduite
        'stator.mat_type.mag.Bs': (1.5, 2.2),  # Induction de saturation
        'stator.mat_type.mag.Hc': (100, 300),  # Champ coercitif
    }
    
    # Plages pour détecter les défauts thermiques
    THERMAL_DEFECT_RANGES = {
        'stator.mat_type.HT.lambda_x': (0.3, 0.8),  # Conductivité thermique
        'stator.mat_type.HT.Cp': (200, 500),  # Capacité calorifique
        'stator.mat_type.HT.alpha': (1.0e-5, 2.0e-5),  # Coefficient de dilatation
    }
    
    # Types de défauts possibles
    DEFECT_TYPES = {
        'GEOMETRIC': 'Défaut géométrique (dimensions hors plage)',
        'ELECTRICAL': 'Défaut électrique (propriétés électriques anormales)',
        'MAGNETIC': 'Défaut magnétique (propriétés magnétiques dégradées)',
        'THERMAL': 'Défaut thermique (propriétés thermiques anormales)',
        'FEMM_INCOMPATIBLE': 'Incompatible avec FEMM (dimensions trop petites)',
        'MULTIPLE': 'Défauts multiples',
        'NONE': 'Aucun défaut détecté'
    }
    
    @staticmethod
    def load_json_file(file_path: str) -> Dict[str, Any]:
        """Charge un fichier JSON"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Erreur de décodage JSON: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Fichier non trouvé: {file_path}")
        except Exception as e:
            raise Exception(f"Erreur lors de la lecture du fichier: {e}")
    
    @staticmethod
    def extract_machine_name(data: Dict[str, Any]) -> str:
        """Extrait le nom de la machine depuis le JSON"""
        # Essayer différents chemins possibles pour le nom de la machine
        possible_paths = [
            'name',
            'machine.name',
            'machine_name',
            'config.name',
            'parameters.name'
        ]
        
        for path in possible_paths:
            if path in data:
                value = data[path]
                if value and isinstance(value, str):
                    return value
        
        return "Machine sans nom"
    
    @staticmethod
    def extract_critical_parameters(data: Dict[str, Any]) -> Dict[str, Any]:
        """Extrait les paramètres critiques du JSON"""
        extracted = {}
        
        # Paramètres géométriques
        if 'stator' in data and 'slot' in data['stator'] and 'H0' in data['stator']['slot']:
            extracted['stator.slot.H0'] = data['stator']['slot']['H0']
        
        if 'stator' in data and 'slot' in data['stator'] and 'W0' in data['stator']['slot']:
            extracted['stator.slot.W0'] = data['stator']['slot']['W0']
        
        if ('rotor' in data and 'hole' in data['rotor'] and 
            isinstance(data['rotor']['hole'], list) and 
            len(data['rotor']['hole']) > 0 and 
            'H0' in data['rotor']['hole'][0]):
            extracted['rotor.hole[0].H0'] = data['rotor']['hole'][0]['H0']
        
        if ('rotor' in data and 'hole' in data['rotor'] and 
            isinstance(data['rotor']['hole'], list) and 
            len(data['rotor']['hole']) > 0 and 
            'W0' in data['rotor']['hole'][0]):
            extracted['rotor.hole[0].W0'] = data['rotor']['hole'][0]['W0']
        
        # Paramètres électriques
        if 'Ntcoil' in data:
            extracted['Ntcoil'] = data['Ntcoil']
        elif ('stator' in data and 'Ntcoil' in data['stator']):
            extracted['Ntcoil'] = data['stator']['Ntcoil']
        elif ('stator' in data and 'winding' in data['stator'] and 'Ntcoil' in data['stator']['winding']):
            extracted['Ntcoil'] = data['stator']['winding']['Ntcoil']
        
        # Extraire les paramètres électriques avancés
        if ('stator' in data and 'winding' in data['stator'] and 
            'conductor' in data['stator']['winding'] and 
            'sigma' in data['stator']['winding']['conductor']):
            extracted['stator.winding.conductor.sigma'] = data['stator']['winding']['conductor']['sigma']
        
        # Extraire les paramètres magnétiques
        if ('stator' in data and 'mat_type' in data['stator'] and 
            'mag' in data['stator']['mat_type']):
            mag_data = data['stator']['mat_type']['mag']
            if 'mur_lin' in mag_data:
                extracted['stator.mat_type.mag.mur_lin'] = mag_data['mur_lin']
            if 'Bs' in mag_data:
                extracted['stator.mat_type.mag.Bs'] = mag_data['Bs']
            if 'Hc' in mag_data:
                extracted['stator.mat_type.mag.Hc'] = mag_data['Hc']
        
        # Extraire les paramètres thermiques
        if ('stator' in data and 'mat_type' in data['stator'] and 
            'HT' in data['stator']['mat_type']):
            ht_data = data['stator']['mat_type']['HT']
            if 'lambda_x' in ht_data:
                extracted['stator.mat_type.HT.lambda_x'] = ht_data['lambda_x']
            if 'Cp' in ht_data:
                extracted['stator.mat_type.HT.Cp'] = ht_data['Cp']
            if 'alpha' in ht_data:
                extracted['stator.mat_type.HT.alpha'] = ht_data['alpha']
        
        return extracted
    
    @staticmethod
    def detect_defect_type(extracted_params: Dict[str, Any]) -> Tuple[str, List[str]]:
        """Détecte le type de défaut présent dans la machine"""
        defect_indicators = []
        defect_types = set()
        
        # Vérifier les défauts géométriques
        geometric_defects = 0
        for param_path, value in extracted_params.items():
            if param_path in PyleecanValidator.PARAM_RANGES:
                min_val, max_val = PyleecanValidator.PARAM_RANGES[param_path]
                try:
                    num_value = float(value)
                    if num_value < min_val or num_value > max_val:
                        geometric_defects += 1
                        defect_indicators.append(f"Géométrie: {param_path} = {value}")
                except (ValueError, TypeError):
                    pass
        
        if geometric_defects > 0:
            defect_types.add('GEOMETRIC')
        
        # Vérifier les défauts électriques
        electrical_defects = 0
        for param_path, value in extracted_params.items():
            if param_path in PyleecanValidator.ELECTRICAL_DEFECT_RANGES:
                min_val, max_val = PyleecanValidator.ELECTRICAL_DEFECT_RANGES[param_path]
                try:
                    num_value = float(value)
                    if num_value < min_val or num_value > max_val:
                        electrical_defects += 1
                        defect_indicators.append(f"Électrique: {param_path} = {value}")
                except (ValueError, TypeError):
                    pass
        
        if electrical_defects > 0:
            defect_types.add('ELECTRICAL')
        
        # Vérifier les défauts magnétiques
        magnetic_defects = 0
        for param_path, value in extracted_params.items():
            if param_path in PyleecanValidator.MAGNETIC_DEFECT_RANGES:
                min_val, max_val = PyleecanValidator.MAGNETIC_DEFECT_RANGES[param_path]
                try:
                    num_value = float(value)
                    if num_value < min_val or num_value > max_val:
                        magnetic_defects += 1
                        defect_indicators.append(f"Magnétique: {param_path} = {value}")
                except (ValueError, TypeError):
                    pass
        
        if magnetic_defects > 0:
            defect_types.add('MAGNETIC')
        
        # Vérifier les défauts thermiques
        thermal_defects = 0
        for param_path, value in extracted_params.items():
            if param_path in PyleecanValidator.THERMAL_DEFECT_RANGES:
                min_val, max_val = PyleecanValidator.THERMAL_DEFECT_RANGES[param_path]
                try:
                    num_value = float(value)
                    if num_value < min_val or num_value > max_val:
                        thermal_defects += 1
                        defect_indicators.append(f"Thermique: {param_path} = {value}")
                except (ValueError, TypeError):
                    pass
        
        if thermal_defects > 0:
            defect_types.add('THERMAL')
        
        # Déterminer le type de défaut principal
        if len(defect_types) > 1:
            defect_type = 'MULTIPLE'
        elif len(defect_types) == 1:
            defect_type = list(defect_types)[0]
        else:
            defect_type = 'NONE'
        
        return defect_type, defect_indicators
    
    @staticmethod
    def validate_parameter_ranges(extracted_params: Dict[str, Any]) -> Tuple[bool, List[str], List[str]]:
        """Valide les plages de valeurs des paramètres"""
        errors = []
        warnings = []
        is_valid = True
        
        for param_path, value in extracted_params.items():
            if param_path in PyleecanValidator.PARAM_RANGES:
                min_val, max_val = PyleecanValidator.PARAM_RANGES[param_path]
                
                try:
                    num_value = float(value)
                    if num_value < min_val or num_value > max_val:
                        errors.append(f"{param_path}: {value} (hors plage [{min_val}, {max_val}])")
                        is_valid = False
                    elif num_value == min_val or num_value == max_val:
                        warnings.append(f"{param_path}: {value} (valeur limite)")
                except (ValueError, TypeError):
                    errors.append(f"{param_path}: {value} (valeur non numérique)")
                    is_valid = False
        
        return is_valid, errors, warnings
    
    @staticmethod
    def validate_femm_compatibility(extracted_params: Dict[str, Any]) -> Tuple[bool, List[str], List[str]]:
        """Valide la compatibilité avec FEMM (détection des problèmes de maillage)"""
        errors = []
        warnings = []
        is_valid = True
        
        for param_path, value in extracted_params.items():
            if param_path in PyleecanValidator.FEMM_MIN_DIMENSIONS:
                try:
                    num_value = float(value)
                    min_femm = PyleecanValidator.FEMM_MIN_DIMENSIONS[param_path]
                    
                    if num_value < min_femm:
                        errors.append(f"{param_path}: {value} mm (trop petit pour FEMM, minimum: {min_femm} mm)")
                        is_valid = False
                    elif num_value < min_femm * 2:
                        warnings.append(f"{param_path}: {value} mm (peut causer des problèmes de maillage FEMM)")
                        
                except (ValueError, TypeError):
                    errors.append(f"{param_path}: {value} (valeur non numérique)")
                    is_valid = False
        
        return is_valid, errors, warnings
    
    @staticmethod
    def validate_json_structure(data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Valide la structure générale du JSON"""
        errors = []
        is_valid = True
        
        # Vérifier la présence des sections principales
        required_sections = ['stator', 'rotor']
        for section in required_sections:
            if section not in data:
                errors.append(f"Section '{section}' manquante")
                is_valid = False
        
        # Vérifier la présence des sous-sections critiques
        if 'stator' in data and 'slot' not in data['stator']:
            errors.append("Section 'stator.slot' manquante")
            is_valid = False
        
        if 'rotor' in data and 'hole' not in data['rotor']:
            errors.append("Section 'rotor.hole' manquante")
            is_valid = False
        
        return is_valid, errors
    
    @staticmethod
    def validate_file(file_path: str) -> ValidationResult:
        """Valide complètement un fichier JSON Pyleecan avec détection de défauts"""
        errors = []
        warnings = []
        
        try:
            # Charger le fichier JSON
            data = PyleecanValidator.load_json_file(file_path)
            
            # Extraire le nom de la machine
            machine_name = PyleecanValidator.extract_machine_name(data)
            
            # Valider la structure
            structure_valid, structure_errors = PyleecanValidator.validate_json_structure(data)
            errors.extend(structure_errors)
            
            # Extraire les paramètres critiques
            extracted_params = PyleecanValidator.extract_critical_parameters(data)
            
            # Vérifier les paramètres manquants
            critical_params = ['stator.slot.H0', 'stator.slot.W0', 'rotor.hole[0].H0', 'rotor.hole[0].W0', 'Ntcoil']
            for param_path in critical_params:
                if param_path not in extracted_params:
                    errors.append(f"Paramètre manquant: {param_path}")
            
            # Détecter le type de défaut
            defect_type, defect_indicators = PyleecanValidator.detect_defect_type(extracted_params)
            
            # Valider les plages de valeurs
            ranges_valid, range_errors, range_warnings = PyleecanValidator.validate_parameter_ranges(extracted_params)
            errors.extend(range_errors)
            warnings.extend(range_warnings)
            
            # Valider la compatibilité FEMM
            femm_valid, femm_errors, femm_warnings = PyleecanValidator.validate_femm_compatibility(extracted_params)
            errors.extend(femm_errors)
            warnings.extend(femm_warnings)
            
            # Ajouter les indicateurs de défaut aux warnings
            warnings.extend(defect_indicators)
            
            # Déterminer si le fichier est valide
            is_valid = structure_valid and ranges_valid and len(errors) == 0
            
            return ValidationResult(
                is_valid=is_valid,
                errors=errors,
                warnings=warnings,
                extracted_params=extracted_params,
                machine_name=machine_name,
                defect_type=defect_type,
                femm_compatible=femm_valid
            )
            
        except Exception as e:
            return ValidationResult(
                is_valid=False,
                errors=[f"Erreur lors de la validation: {str(e)}"],
                warnings=[],
                extracted_params={},
                machine_name="Erreur",
                defect_type="ERROR",
                femm_compatible=False
            )

class JsonTreeBuilder:
    """Classe pour construire une représentation arborescente du JSON"""
    
    @staticmethod
    def build_tree(data: Any, max_depth: int = 5, current_depth: int = 0) -> List[Tuple[str, Any, str]]:
        """Construit une liste de tuples (chemin, valeur, type) pour l'affichage arborescent"""
        tree = []
        
        if current_depth >= max_depth:
            return tree
        
        if isinstance(data, dict):
            for key, value in data.items():
                path = key
                if current_depth > 0:
                    path = f"{'.' * current_depth} {key}"
                
                if isinstance(value, (dict, list)) and current_depth < max_depth - 1:
                    tree.append((path, "...", type(value).__name__))
                    subtree = JsonTreeBuilder.build_tree(value, max_depth, current_depth + 1)
                    tree.extend(subtree)
                else:
                    tree.append((path, str(value)[:50], type(value).__name__))
        
        elif isinstance(data, list):
            for i, value in enumerate(data):
                path = f"[{i}]"
                if current_depth > 0:
                    path = f"{'.' * current_depth} [{i}]"
                
                if isinstance(value, (dict, list)) and current_depth < max_depth - 1:
                    tree.append((path, "...", type(value).__name__))
                    subtree = JsonTreeBuilder.build_tree(value, max_depth, current_depth + 1)
                    tree.extend(subtree)
                else:
                    tree.append((path, str(value)[:50], type(value).__name__))
        
        return tree 