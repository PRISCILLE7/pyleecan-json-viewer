import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import shutil
import sys
from typing import List, Dict, Any
from utils import PyleecanValidator, JsonTreeBuilder, ValidationResult
from simulation_analyzer import PyleecanSimulationAnalyzer, SimulationResult
import json

class PyleecanJsonViewer:
    """Application principale pour visualiser et valider les fichiers JSON Pyleecan"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Pyleecan JSON Viewer & Validator - Enhanced v2.0")
        self.root.geometry("1400x900")
        
        # Variables
        self.selected_files = []
        self.current_results = {}
        self.simulation_analyzer = PyleecanSimulationAnalyzer()
        self.simulation_results = []
        
        # Configuration du style
        self.setup_styles()
        
        # Création de l'interface
        self.create_widgets()
        
        # Diagnostic initial
        self.perform_system_diagnostic()
        
    def setup_styles(self):
        """Configure les styles de l'interface"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configuration des couleurs
        style.configure('Success.TLabel', foreground='green')
        style.configure('Error.TLabel', foreground='red')
        style.configure('Warning.TLabel', foreground='orange')
        style.configure('Defect.TLabel', foreground='purple')
        style.configure('Info.TLabel', foreground='blue')
        
    def perform_system_diagnostic(self):
        """Effectue un diagnostic système initial"""
        try:
            # Vérifier l'espace disque
            disk_usage = shutil.disk_usage(".")
            free_space_gb = disk_usage.free / (1024**3)
            
            # Vérifier les permissions
            test_file = "test_permissions.tmp"
            can_write = False
            try:
                with open(test_file, 'w') as f:
                    f.write("test")
                os.remove(test_file)
                can_write = True
            except:
                pass
            
            # Afficher le statut dans la barre de statut
            status_text = f"V Système OK | Espace: {free_space_gb:.1f} GB | Permissions: {'V' if can_write else 'X'}"
            if hasattr(self, 'status_label'):
                self.status_label.config(text=status_text)
                
        except Exception as e:
            print(f"Erreur diagnostic système: {e}")
        
    def create_widgets(self):
        """Crée tous les widgets de l'interface"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuration du grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Titre
        title_label = ttk.Label(main_frame, text="Pyleecan JSON Viewer & Validator - Enhanced v2.0", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame pour la sélection de fichiers
        file_frame = ttk.LabelFrame(main_frame, text="Sélection de fichiers", padding="10")
        file_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        # Boutons de sélection
        ttk.Button(file_frame, text="Sélectionner fichier(s)", 
                  command=self.select_files).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(file_frame, text="Valider", 
                  command=self.validate_files).grid(row=0, column=2, padx=(10, 0))
        ttk.Button(file_frame, text="Analyser Simulation", 
                  command=self.analyze_simulation).grid(row=0, column=3, padx=(10, 0))
        ttk.Button(file_frame, text="Exporter CSV", 
                  command=self.export_to_csv).grid(row=0, column=4, padx=(10, 0))
        ttk.Button(file_frame, text="Diagnostic", 
                  command=self.show_system_diagnostic).grid(row=0, column=5, padx=(10, 0))
        ttk.Button(file_frame, text="Résumé", 
                  command=self.show_summary).grid(row=0, column=6, padx=(10, 0))
        
        # Liste des fichiers sélectionnés
        self.files_listbox = tk.Listbox(file_frame, height=3)
        self.files_listbox.grid(row=1, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Barre de statut
        self.status_label = ttk.Label(file_frame, text="Prêt", style='Info.TLabel')
        self.status_label.grid(row=2, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Notebook pour les onglets
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        # Onglet Structure JSON
        self.create_structure_tab()
        
        # Onglet Paramètres critiques
        self.create_parameters_tab()
        
        # Onglet Validation
        self.create_validation_tab()
        
        # Nouvel onglet Analyse des défauts
        self.create_defect_analysis_tab()
        
        # Nouvel onglet Analyse de Simulation
        self.create_simulation_analysis_tab()
        
        # Nouvel onglet Diagnostic Système
        self.create_diagnostic_tab()
        
    def create_structure_tab(self):
        """Crée l'onglet pour afficher la structure JSON"""
        structure_frame = ttk.Frame(self.notebook)
        self.notebook.add(structure_frame, text="Structure JSON")
        
        # Treeview pour la structure
        columns = ('Path', 'Value', 'Type')
        self.tree = ttk.Treeview(structure_frame, columns=columns, show='tree headings')
        
        # Configuration des colonnes
        self.tree.heading('Path', text='Chemin')
        self.tree.heading('Value', text='Valeur')
        self.tree.heading('Type', text='Type')
        
        self.tree.column('Path', width=300)
        self.tree.column('Value', width=400)
        self.tree.column('Type', width=100)
        
        # Scrollbars
        tree_scroll_y = ttk.Scrollbar(structure_frame, orient=tk.VERTICAL, command=self.tree.yview)
        tree_scroll_x = ttk.Scrollbar(structure_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=tree_scroll_y.set, xscrollcommand=tree_scroll_x.set)
        
        # Layout
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_scroll_y.grid(row=0, column=1, sticky=(tk.N, tk.S))
        tree_scroll_x.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        structure_frame.columnconfigure(0, weight=1)
        structure_frame.rowconfigure(0, weight=1)
        
    def create_parameters_tab(self):
        """Crée l'onglet pour afficher les paramètres critiques"""
        params_frame = ttk.Frame(self.notebook)
        self.notebook.add(params_frame, text="Paramètres critiques")
        
        # Frame pour les paramètres
        params_inner_frame = ttk.Frame(params_frame, padding="10")
        params_inner_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Labels pour les paramètres
        self.param_labels = {}
        param_names = {
            'stator.slot.H0': 'Stator Slot H0 (mm)',
            'stator.slot.W0': 'Stator Slot W0 (mm)',
            'rotor.hole[0].H0': 'Rotor Hole H0 (mm)',
            'rotor.hole[0].W0': 'Rotor Hole W0 (mm)',
            'Ntcoil': 'Nombre de tours de bobine'
        }
        
        for i, (param_key, param_name) in enumerate(param_names.items()):
            ttk.Label(params_inner_frame, text=f"{param_name}:").grid(row=i, column=0, sticky=tk.W, pady=2)
            value_label = ttk.Label(params_inner_frame, text="Non défini", style='Error.TLabel')
            value_label.grid(row=i, column=1, sticky=tk.W, padx=(10, 0), pady=2)
            self.param_labels[param_key] = value_label
        
        # Configuration du grid
        params_frame.columnconfigure(0, weight=1)
        params_frame.rowconfigure(0, weight=1)
        
    def create_validation_tab(self):
        """Crée l'onglet pour afficher les résultats de validation"""
        validation_frame = ttk.Frame(self.notebook)
        self.notebook.add(validation_frame, text="Validation")
        
        # Frame pour les résultats
        validation_inner_frame = ttk.Frame(validation_frame, padding="10")
        validation_inner_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Statut général
        self.status_label = ttk.Label(validation_inner_frame, text="Aucun fichier validé", 
                                     font=('Arial', 12, 'bold'))
        self.status_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Erreurs
        ttk.Label(validation_inner_frame, text="Erreurs:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W)
        self.errors_text = scrolledtext.ScrolledText(validation_inner_frame, height=8, width=60)
        self.errors_text.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 10))
        
        # Avertissements
        ttk.Label(validation_inner_frame, text="Avertissements:", font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W)
        self.warnings_text = scrolledtext.ScrolledText(validation_inner_frame, height=6, width=60)
        self.warnings_text.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Configuration du grid
        validation_frame.columnconfigure(0, weight=1)
        validation_frame.rowconfigure(0, weight=1)
        validation_inner_frame.columnconfigure(1, weight=1)
        
    def create_defect_analysis_tab(self):
        """Crée l'onglet pour l'analyse des défauts"""
        defect_frame = ttk.Frame(self.notebook)
        self.notebook.add(defect_frame, text="Analyse des défauts")
        
        # Frame pour l'analyse
        defect_inner_frame = ttk.Frame(defect_frame, padding="10")
        defect_inner_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Type de défaut
        ttk.Label(defect_inner_frame, text="Type de défaut détecté:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.defect_type_label = ttk.Label(defect_inner_frame, text="Aucun défaut", style='Success.TLabel', font=('Arial', 10))
        self.defect_type_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        # Compatibilité FEMM
        ttk.Label(defect_inner_frame, text="Compatibilité FEMM:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.femm_compat_label = ttk.Label(defect_inner_frame, text="Non testé", font=('Arial', 10))
        self.femm_compat_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        # Détails des défauts
        ttk.Label(defect_inner_frame, text="Détails des défauts:", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=(10, 5))
        self.defect_details_text = scrolledtext.ScrolledText(defect_inner_frame, height=12, width=70)
        self.defect_details_text.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Configuration du grid
        defect_frame.columnconfigure(0, weight=1)
        defect_frame.rowconfigure(0, weight=1)
        defect_inner_frame.columnconfigure(1, weight=1)
        
    def create_simulation_analysis_tab(self):
        """Crée l'onglet pour l'analyse de simulation"""
        simulation_frame = ttk.Frame(self.notebook)
        self.notebook.add(simulation_frame, text="Analyse Simulation")
        
        # Frame principal avec scrollbar
        main_sim_frame = ttk.Frame(simulation_frame)
        main_sim_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame pour les informations générales
        info_frame = ttk.LabelFrame(main_sim_frame, text="Informations de Simulation", padding="10")
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Informations de base
        ttk.Label(info_frame, text="Nom de la simulation:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.sim_name_label = ttk.Label(info_frame, text="", style='Success.TLabel')
        self.sim_name_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        ttk.Label(info_frame, text="Machine:").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.machine_name_label = ttk.Label(info_frame, text="", style='Success.TLabel')
        self.machine_name_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        ttk.Label(info_frame, text="Type de fichier:").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.file_type_label = ttk.Label(info_frame, text="", style='Success.TLabel')
        self.file_type_label.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        ttk.Label(info_frame, text="Résultats disponibles:").grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        self.results_available_label = ttk.Label(info_frame, text="", style='Success.TLabel')
        self.results_available_label.grid(row=3, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        # Frame pour les paramètres d'entrée
        input_frame = ttk.LabelFrame(main_sim_frame, text="Paramètres d'Entrée", padding="10")
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.input_params_text = scrolledtext.ScrolledText(input_frame, height=8, width=70)
        self.input_params_text.pack(fill=tk.BOTH, expand=True)
        
        # Frame pour les paramètres magnétiques
        magnetic_frame = ttk.LabelFrame(main_sim_frame, text="Paramètres Magnétiques", padding="10")
        magnetic_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.magnetic_params_text = scrolledtext.ScrolledText(magnetic_frame, height=8, width=70)
        self.magnetic_params_text.pack(fill=tk.BOTH, expand=True)
        
        # Frame pour les résultats de simulation
        results_frame = ttk.LabelFrame(main_sim_frame, text="Résultats de Simulation", padding="10")
        results_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.simulation_results_text = scrolledtext.ScrolledText(results_frame, height=6, width=70)
        self.simulation_results_text.pack(fill=tk.BOTH, expand=True)
        
        # Frame pour les erreurs et avertissements
        errors_frame = ttk.LabelFrame(main_sim_frame, text="Erreurs et Avertissements", padding="10")
        errors_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.simulation_errors_text = scrolledtext.ScrolledText(errors_frame, height=6, width=70)
        self.simulation_errors_text.pack(fill=tk.BOTH, expand=True)
        
        # Configuration du grid
        info_frame.columnconfigure(1, weight=1)
        
    def create_diagnostic_tab(self):
        """Crée l'onglet pour le diagnostic système"""
        diagnostic_frame = ttk.Frame(self.notebook)
        self.notebook.add(diagnostic_frame, text="Diagnostic Système")
        
        # Frame pour le diagnostic
        diagnostic_inner_frame = ttk.Frame(diagnostic_frame, padding="10")
        diagnostic_inner_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Statut du système
        ttk.Label(diagnostic_inner_frame, text="Statut du système:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.system_status_label = ttk.Label(diagnostic_inner_frame, text="Chargement...", style='Info.TLabel')
        self.system_status_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=(0, 5))
        
        # Détails du système
        ttk.Label(diagnostic_inner_frame, text="Détails du système:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=(10, 5))
        self.system_details_text = scrolledtext.ScrolledText(diagnostic_inner_frame, height=10, width=70)
        self.system_details_text.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Configuration du grid
        diagnostic_frame.columnconfigure(0, weight=1)
        diagnostic_frame.rowconfigure(0, weight=1)
        diagnostic_inner_frame.columnconfigure(1, weight=1)
        
        # Mettre à jour le diagnostic
        self.update_system_diagnostic()
        
        return diagnostic_frame

    def show_system_diagnostic(self):
        """Affiche l'onglet de diagnostic système"""
        # Trouver l'onglet diagnostic
        for i, tab in enumerate(self.notebook.tabs()):
            if "Diagnostic Système" in self.notebook.tab(tab, "text"):
                self.notebook.select(i)
                self.update_system_diagnostic()
                return
        
        # Si l'onglet n'existe pas, le créer
        self.notebook.select(len(self.notebook.tabs()) - 1)

    def update_system_diagnostic(self):
        """Met à jour le diagnostic système"""
        try:
            # Informations système
            disk_usage = shutil.disk_usage(".")
            free_space_gb = disk_usage.free / (1024**3)
            total_space_gb = disk_usage.total / (1024**3)
            
            # Test des permissions
            test_file = "test_permissions.tmp"
            can_write = False
            try:
                with open(test_file, 'w') as f:
                    f.write("test")
                os.remove(test_file)
                can_write = True
            except:
                pass
            
            # Statut général
            if free_space_gb > 1.0 and can_write:
                status = "V Système OK"
                status_style = 'Success.TLabel'
            elif free_space_gb < 0.1:
                status = "X Espace disque insuffisant"
                status_style = 'Error.TLabel'
            elif not can_write:
                status = "X Permissions insuffisantes"
                status_style = 'Error.TLabel'
            else:
                status = "⚠️ Système dégradé"
                status_style = 'Warning.TLabel'
            
            self.system_status_label.config(text=status, style=status_style)
            
            # Détails système
            details = f"""DIAGNOSTIC SYSTÈME
{'='*50}

ESPACE DISQUE:
- Espace total: {total_space_gb:.1f} GB
- Espace libre: {free_space_gb:.1f} GB
- Espace utilisé: {total_space_gb - free_space_gb:.1f} GB
- Statut: {'V Suffisant' if free_space_gb > 1.0 else 'X Insuffisant'}

PERMISSIONS:
- Écriture dans le répertoire courant: {'V OK' if can_write else 'X ÉCHEC'}
- Test d'écriture: {'V Réussi' if can_write else 'X Échoué'}

PYTHON:
- Version: {sys.version}
- Plateforme: {sys.platform}
- Répertoire de travail: {os.getcwd()}

FICHIERS CRITIQUES:
- FEMM_simulation.json: {'V Présent' if os.path.exists('FEMM_simulation.json') else 'X Absent'}
- out.json: {'V Présent' if os.path.exists('out/out.json') else 'X Absent'}

RECOMMANDATIONS:
"""
            
            if free_space_gb < 1.0:
                details += "- Libérez de l'espace disque (minimum 1 GB recommandé)\n"
            if not can_write:
                details += "- Vérifiez les permissions du répertoire\n"
            if not os.path.exists('FEMM_simulation.json'):
                details += "- Assurez-vous que les fichiers de simulation sont présents\n"
            
            self.system_details_text.delete(1.0, tk.END)
            self.system_details_text.insert(1.0, details)
            
        except Exception as e:
            self.system_status_label.config(text=f"X Erreur diagnostic: {str(e)}", style='Error.TLabel')
            self.system_details_text.delete(1.0, tk.END)
            self.system_details_text.insert(1.0, f"Erreur lors du diagnostic: {str(e)}")
        
    def select_files(self):
        """Ouvre le dialogue de sélection de fichiers"""
        files = filedialog.askopenfilenames(
            title="Sélectionner des fichiers JSON",
            filetypes=[("Fichiers JSON", "*.json"), ("Tous les fichiers", "*.*")]
        )
        
        if files:
            self.selected_files = list(files)
            self.update_files_list()
            
    def update_files_list(self):
        """Met à jour la liste des fichiers sélectionnés"""
        self.files_listbox.delete(0, tk.END)
        for file_path in self.selected_files:
            filename = os.path.basename(file_path)
            self.files_listbox.insert(tk.END, filename)
            
    def validate_files(self):
        """Valide tous les fichiers sélectionnés"""
        if not self.selected_files:
            messagebox.showwarning("Attention", "Aucun fichier sélectionné")
            return
        
        self.current_results = {}
        
        # Afficher une barre de progression
        progress_window = tk.Toplevel(self.root)
        progress_window.title("Validation en cours...")
        progress_window.geometry("300x150")
        progress_window.transient(self.root)
        progress_window.grab_set()
        
        # Centrer la fenêtre de progression
        progress_window.update_idletasks()
        x = (progress_window.winfo_screenwidth() // 2) - (progress_window.winfo_width() // 2)
        y = (progress_window.winfo_screenheight() // 2) - (progress_window.winfo_height() // 2)
        progress_window.geometry(f"+{x}+{y}")
        
        # Widgets de progression
        progress_label = ttk.Label(progress_window, text="Validation des fichiers...", font=('Arial', 10))
        progress_label.pack(pady=(20, 10))
        
        progress_bar = ttk.Progressbar(progress_window, mode='determinate', length=200)
        progress_bar.pack(pady=(0, 10))
        
        status_label = ttk.Label(progress_window, text="", font=('Arial', 9))
        status_label.pack()
        
        try:
            for i, file_path in enumerate(self.selected_files):
                # Mettre à jour la progression
                progress = (i / len(self.selected_files)) * 100
                progress_bar['value'] = progress
                status_label.config(text=f"Validation de {os.path.basename(file_path)}...")
                progress_window.update()
                
            try:
                result = PyleecanValidator.validate_file(file_path)
                self.current_results[file_path] = result
            except Exception as e:
                    error_msg = f"Erreur lors de la validation de {os.path.basename(file_path)}: {str(e)}"
                    messagebox.showerror("Erreur", error_msg)
                    # Créer un résultat d'erreur par défaut
                    from utils import ValidationResult
                    self.current_results[file_path] = ValidationResult(
                        is_valid=False,
                        errors=[error_msg],
                        warnings=[],
                        extracted_params={},
                        defect_type='ERROR',
                        femm_compatible=False,
                        machine_name='Erreur'
                    )
            
            # Finaliser la progression
            progress_bar['value'] = 100
            status_label.config(text="Validation terminée!")
            progress_window.update()
            
        finally:
            # Fermer la fenêtre de progression après un délai
            progress_window.after(1000, progress_window.destroy)
        
        if self.current_results:
            self.display_results()
            messagebox.showinfo("Validation terminée", 
                              f"Validation terminée pour {len(self.current_results)} fichier(s)")
        else:
            messagebox.showwarning("Aucun résultat", "Aucun fichier n'a pu être validé")
            
    def display_results(self):
        """Affiche les résultats de validation"""
        if not self.current_results:
            return
        
        # Prendre le premier fichier pour l'affichage
        first_file = list(self.current_results.keys())[0]
        result = self.current_results[first_file]
        
        try:
            # Afficher la structure JSON
            self.display_json_structure(first_file)
            
            # Afficher les paramètres critiques
            self.display_critical_parameters(result)
            
            # Afficher les résultats de validation
            self.display_validation_results(result)
            
            # Afficher l'analyse des défauts
            self.display_defect_analysis(result)
            
        except Exception as e:
            messagebox.showerror("Erreur d'affichage", f"Erreur lors de l'affichage des résultats: {str(e)}")
        
    def display_json_structure(self, file_path: str):
        """Affiche la structure JSON dans le treeview"""
        # Vider le treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            data = PyleecanValidator.load_json_file(file_path)
            tree_data = JsonTreeBuilder.build_tree(data)
            
            for path, value, type_name in tree_data:
                self.tree.insert('', tk.END, text=path, values=(path, value, type_name))
                
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors du chargement de la structure: {str(e)}")
            
    def display_critical_parameters(self, result: ValidationResult):
        """Affiche les paramètres critiques"""
        try:
            extracted_params = getattr(result, 'extracted_params', {})
            
            for param_key, label in self.param_labels.items():
                if param_key in extracted_params:
                    value = extracted_params[param_key]
                    label.config(text=str(value), style='Success.TLabel')
                else:
                    label.config(text="Non défini", style='Error.TLabel')
        except Exception as e:
            # En cas d'erreur, afficher "Erreur" pour tous les paramètres
            for label in self.param_labels.values():
                label.config(text="Erreur", style='Error.TLabel')
                
    def display_validation_results(self, result: ValidationResult):
        """Affiche les résultats de validation"""
        try:
            # Statut général
            is_valid = getattr(result, 'is_valid', False)
            if is_valid:
                self.status_label.config(text="V Fichier sain", style='Success.TLabel')
            else:
                self.status_label.config(text="X Fichier défectueux", style='Error.TLabel')
            
            # Erreurs
            self.errors_text.delete(1.0, tk.END)
            errors = getattr(result, 'errors', [])
            if errors:
                for error in errors:
                    self.errors_text.insert(tk.END, f"• {error}\n")
            else:
                self.errors_text.insert(tk.END, "Aucune erreur détectée")
            
            # Avertissements
            self.warnings_text.delete(1.0, tk.END)
            warnings = getattr(result, 'warnings', [])
            if warnings:
                for warning in warnings:
                    self.warnings_text.insert(tk.END, f"• {warning}\n")
            else:
                self.warnings_text.insert(tk.END, "Aucun avertissement")
                    
        except Exception as e:
            # En cas d'erreur, afficher un message d'erreur
            self.status_label.config(text="X Erreur d'affichage", style='Error.TLabel')
            self.errors_text.delete(1.0, tk.END)
            self.errors_text.insert(tk.END, f"Erreur lors de l'affichage: {str(e)}")
            self.warnings_text.delete(1.0, tk.END)
            self.warnings_text.insert(tk.END, "Impossible d'afficher les avertissements")
    
    def display_defect_analysis(self, result: ValidationResult):
        """Affiche l'analyse des défauts"""
        try:
            # Type de défaut
            defect_type = getattr(result, 'defect_type', 'NONE')
            defect_description = getattr(PyleecanValidator, 'DEFECT_TYPES', {}).get(defect_type, "Type inconnu")
            
            if defect_type == 'NONE':
                self.defect_type_label.config(text=f"V {defect_description}", style='Success.TLabel')
            elif defect_type == 'MULTIPLE':
                self.defect_type_label.config(text=f"⚠️ {defect_description}", style='Warning.TLabel')
            else:
                self.defect_type_label.config(text=f"X {defect_description}", style='Defect.TLabel')
            
            # Compatibilité FEMM
            femm_compatible = getattr(result, 'femm_compatible', False)
            if femm_compatible:
                self.femm_compat_label.config(text="V Compatible avec FEMM", style='Success.TLabel')
            else:
                self.femm_compat_label.config(text="X Incompatible avec FEMM", style='Error.TLabel')
                
        except Exception as e:
            # En cas d'erreur, afficher des messages d'erreur
            self.defect_type_label.config(text="X Erreur d'analyse", style='Error.TLabel')
            self.femm_compat_label.config(text="X Erreur d'analyse", style='Error.TLabel')
    
    def analyze_simulation(self):
        """Analyse les simulations sélectionnées"""
        if not self.selected_files:
            messagebox.showwarning("Aucun fichier", "Aucun fichier sélectionné. Veuillez d'abord sélectionner des fichiers.")
            return
        
        # Effacer les résultats précédents
        self.current_results.clear()
        
        # Afficher une barre de progression
        progress_window = tk.Toplevel(self.root)
        progress_window.title("Analyse en cours...")
        progress_window.geometry("400x150")
        progress_window.transient(self.root)
        progress_window.grab_set()
        
        # Centrer la fenêtre
        progress_window.geometry("+%d+%d" % (self.root.winfo_rootx() + 50, self.root.winfo_rooty() + 50))
        
        # Widgets de progression
        ttk.Label(progress_window, text="Analyse des fichiers...", font=('Arial', 10, 'bold')).pack(pady=10)
        
        progress_var = tk.DoubleVar()
        progress_bar = ttk.Progressbar(progress_window, variable=progress_var, maximum=len(self.selected_files))
        progress_bar.pack(fill=tk.X, padx=20, pady=10)
        
        status_label = ttk.Label(progress_window, text="")
        status_label.pack(pady=5)
        
        # Analyser chaque fichier
        for i, file_path in enumerate(self.selected_files):
            try:
                status_label.config(text=f"Analyse de {os.path.basename(file_path)}...")
                progress_window.update()
                
                # Déterminer le type de fichier et analyser
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                file_class = data.get('__class__', '')
                
                if file_class == 'Simu1':
                    # Fichier d'entrée
                    result = self.simulation_analyzer.analyze_simulation_file(file_path)
                elif file_class == 'Output':
                    # Fichier de résultats
                    result = self.simulation_analyzer.analyze_output_file(file_path)
                else:
                    # Type inconnu, essayer l'analyse générique
                    result = self.simulation_analyzer.analyze_simulation_file(file_path)
                
                self.current_results[file_path] = result
                
                # Mettre à jour la progression
                progress_var.set(i + 1)
                progress_window.update()
                
            except Exception as e:
                # Créer un résultat d'erreur
                error_result = SimulationResult(
                    file_path=file_path,
                    simulation_name="Erreur d'analyse",
                    machine_name="Erreur",
                    is_input_file=False,
                    has_results=False,
                    input_parameters={},
                    magnetic_parameters={},
                    electrical_parameters={},
                    structural_parameters={},
                    simulation_results={},
                    errors=[f"Erreur lors de l'analyse: {str(e)}"],
                    warnings=[]
                )
                self.current_results[file_path] = error_result
        
        # Fermer la fenêtre de progression
        progress_window.destroy()
        
        # Afficher le résumé
        if self.current_results:
            messagebox.showinfo("Analyse terminée", 
                              f"Analyse terminée pour {len(self.current_results)} fichier(s).\n"
                              f"Utilisez le bouton 'Résumé' pour voir les détails.")
        else:
            messagebox.showerror("Erreur", "Aucun fichier n'a pu être analysé.")

    def display_simulation_results(self):
        """Affiche les résultats d'analyse de simulation"""
        if not self.simulation_results:
            return
        
        # Afficher le premier résultat (ou le plus récent)
        result = self.simulation_results[0]
        
        try:
            # Informations générales
            self.sim_name_label.config(text=result.simulation_name)
            self.machine_name_label.config(text=result.machine_name)
            
            file_type = "Fichier d'entrée" if result.is_input_file else "Fichier de résultats"
            self.file_type_label.config(text=file_type)
            
            results_status = " Disponibles" if result.has_results else "X Non disponibles"
            self.results_available_label.config(text=results_status)
            
            # Paramètres d'entrée
            self.input_params_text.delete(1.0, tk.END)
            if result.input_parameters:
                self.input_params_text.insert(tk.END, "=== PARAMÈTRES D'ENTRÉE ===\n\n")
                for key, value in result.input_parameters.items():
                    if isinstance(value, (list, tuple)):
                        self.input_params_text.insert(tk.END, f"{key}: {len(value)} éléments\n")
                    else:
                        self.input_params_text.insert(tk.END, f"{key}: {value}\n")
            else:
                self.input_params_text.insert(tk.END, "Aucun paramètre d'entrée trouvé")
            
            # Paramètres magnétiques
            self.magnetic_params_text.delete(1.0, tk.END)
            if result.magnetic_parameters:
                self.magnetic_params_text.insert(tk.END, "=== PARAMÈTRES MAGNÉTIQUES ===\n\n")
                for key, value in result.magnetic_parameters.items():
                    self.magnetic_params_text.insert(tk.END, f"{key}: {value}\n")
            else:
                self.magnetic_params_text.insert(tk.END, "Aucun paramètre magnétique trouvé")
            
            # Résultats de simulation
            self.simulation_results_text.delete(1.0, tk.END)
            if result.simulation_results:
                self.simulation_results_text.insert(tk.END, "=== RÉSULTATS DE SIMULATION ===\n\n")
                for key, value in result.simulation_results.items():
                    self.simulation_results_text.insert(tk.END, f"{key}: {value}\n")
            else:
                self.simulation_results_text.insert(tk.END, "Aucun résultat de simulation trouvé")
            
            # Erreurs et avertissements
            self.simulation_errors_text.delete(1.0, tk.END)
            
            if result.errors:
                self.simulation_errors_text.insert(tk.END, "=== ERREURS ===\n")
                for error in result.errors:
                    self.simulation_errors_text.insert(tk.END, f"X {error}\n")
                self.simulation_errors_text.insert(tk.END, "\n")
            
            if result.warnings:
                self.simulation_errors_text.insert(tk.END, "=== AVERTISSEMENTS ===\n")
                for warning in result.warnings:
                    self.simulation_errors_text.insert(tk.END, f" {warning}\n")
            
            if not result.errors and not result.warnings:
                self.simulation_errors_text.insert(tk.END, " Aucune erreur ou avertissement détecté")
                
        except Exception as e:
            # En cas d'erreur, afficher un message d'erreur
            self.sim_name_label.config(text="Erreur d'affichage")
            self.machine_name_label.config(text="Erreur d'affichage")
            self.file_type_label.config(text="Erreur d'affichage")
            self.results_available_label.config(text="Erreur d'affichage")
            
            self.input_params_text.delete(1.0, tk.END)
            self.input_params_text.insert(tk.END, f"Erreur lors de l'affichage: {str(e)}")
            
    def show_summary(self):
        """Affiche un résumé des résultats d'analyse"""
        if not self.current_results:
            messagebox.showwarning("Aucun résultat", "Aucun fichier analysé. Veuillez d'abord analyser des fichiers.")
            return
        
        # Créer une nouvelle fenêtre pour le résumé
        summary_window = tk.Toplevel(self.root)
        summary_window.title("Résumé des Analyses")
        summary_window.geometry("800x600")
        
        # Créer un widget de texte avec scrollbar
        text_frame = ttk.Frame(summary_window)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_widget = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, font=('Consolas', 10))
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        # Générer le résumé
        summary_text = " RÉSUMÉ DES ANALYSES\n"
        summary_text += "=" * 50 + "\n\n"
        
        total_files = len(self.current_results)
        input_files = 0
        output_files = 0
        files_with_errors = 0
        files_with_warnings = 0
        
        for file_path, result in self.current_results.items():
            summary_text += f" FICHIER: {os.path.basename(file_path)}\n"
            type_str = "Fichier d'entrée" if result.is_input_file else "Fichier de résultats"
            summary_text += f"   Type: {type_str}\n"
            summary_text += f"   Machine: {result.machine_name}\n"
            
            if result.is_input_file:
                input_files += 1
            else:
                output_files += 1
            
            # Compter les erreurs et avertissements
            if result.errors:
                files_with_errors += 1
                summary_text += f"   X Erreurs: {len(result.errors)}\n"
                for error in result.errors[:3]:  # Afficher seulement les 3 premières erreurs
                    summary_text += f"      - {error}\n"
                if len(result.errors) > 3:
                    summary_text += f"      ... et {len(result.errors) - 3} autres erreurs\n"
            
            if result.warnings:
                files_with_warnings += 1
                summary_text += f"    Avertissements: {len(result.warnings)}\n"
                for warning in result.warnings[:3]:  # Afficher seulement les 3 premiers avertissements
                    summary_text += f"      - {warning}\n"
                if len(result.warnings) > 3:
                    summary_text += f"      ... et {len(result.warnings) - 3} autres avertissements\n"
            
            # Afficher les paramètres disponibles
            if result.input_parameters:
                summary_text += f"    Paramètres d'entrée disponibles: {len(result.input_parameters)}\n"
            
            if result.magnetic_parameters:
                summary_text += f"    Paramètres magnétiques disponibles: {len(result.magnetic_parameters)}\n"
            
            if result.electrical_parameters:
                summary_text += f"    Paramètres électriques disponibles: {len(result.electrical_parameters)}\n"
            
            summary_text += "\n"
        
        # Statistiques globales
        summary_text += " STATISTIQUES GLOBALES\n"
        summary_text += "=" * 30 + "\n"
        summary_text += f"Total de fichiers analysés: {total_files}\n"
        summary_text += f"Fichiers d'entrée: {input_files}\n"
        summary_text += f"Fichiers de résultats: {output_files}\n"
        summary_text += f"Fichiers avec erreurs: {files_with_errors}\n"
        summary_text += f"Fichiers avec avertissements: {files_with_warnings}\n"
        
        # Afficher le résumé
        text_widget.insert(tk.END, summary_text)
        text_widget.config(state=tk.DISABLED)

    def export_to_csv(self):
        """Exporte les données au format CSV (données réelles)"""
        if not self.current_results:
            messagebox.showwarning("Aucun résultat", "Aucun fichier analysé. Veuillez d'abord analyser des fichiers.")
            return
        
        # Créer une fenêtre de dialogue
        dialog = tk.Toplevel(self.root)
        dialog.title("Exporter en CSV - Données Réelles")
        dialog.geometry("500x200")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Centrer la fenêtre
        dialog.geometry("+%d+%d" % (self.root.winfo_rootx() + 100, self.root.winfo_rooty() + 100))
        
        # Widgets
        ttk.Label(dialog, text="Export des données temporelles réelles", font=('Arial', 10, 'bold')).pack(pady=10)
        ttk.Label(dialog, text="(16 points temporels sans répétition cyclique)", font=('Arial', 9)).pack(pady=5)
        
        ttk.Label(dialog, text="Fichier de sortie:").pack(pady=(20, 5))
        
        file_frame = ttk.Frame(dialog)
        file_frame.pack(fill=tk.X, padx=20)
        
        file_var = tk.StringVar(value="donnees_reelles.csv")
        file_entry = ttk.Entry(file_frame, textvariable=file_var, width=40)
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        def browse_file():
            filename = filedialog.asksaveasfilename(
                title="Sauvegarder le fichier CSV",
                defaultextension=".csv",
                filetypes=[("Fichiers CSV", "*.csv"), ("Tous les fichiers", "*.*")]
            )
            if filename:
                file_var.set(filename)
        
        ttk.Button(file_frame, text="Parcourir", command=browse_file).pack(side=tk.RIGHT, padx=(10, 0))
        
        # Boutons
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=20)
        
        def do_export():
            try:
                output_path = file_var.get()
                if not output_path:
                    messagebox.showerror("Erreur", "Veuillez spécifier un fichier de sortie.")
                    return
                
                success_count = 0
                total_count = len(self.current_results)
                
                print(f"🔍 Début de l'export pour {total_count} fichier(s)")
                
                for file_path, result in self.current_results.items():
                    try:
                        print(f" Export du fichier: {file_path}")
                        # Utiliser l'export des données réelles
                        success = self.simulation_analyzer.export_real_time_series_to_csv(result, output_path)
                        
                        if success:
                            success_count += 1
                            print(f"V Export réussi pour: {file_path}")
                        else:
                            print(f"X Échec de l'export pour: {file_path}")
                    
                    except Exception as e:
                        print(f"X Erreur lors de l'export de {file_path}: {e}")
                
                dialog.destroy()
                
                if success_count > 0:
                    messagebox.showinfo("Export réussi", 
                                      f"Export des données réelles terminé avec succès pour {success_count}/{total_count} fichier(s).\n"
                                      f"Fichier sauvegardé: {output_path}\n"
                                      f"Format: 128 points temporels réels (optimisé pour ML)")
                else:
                    messagebox.showerror("Erreur d'export", 
                                       "Aucun fichier n'a pu être exporté. Vérifiez les logs pour plus de détails.")
            
            except Exception as e:
                print(f"X Erreur générale lors de l'export: {e}")
                messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
        
        ttk.Button(button_frame, text="Exporter", command=do_export).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, padx=5)

    def check_export_prerequisites(self):
        """Vérifie les prérequis pour l'export"""
        try:
            # Vérifier l'espace disque
            disk_usage = shutil.disk_usage(".")
            free_space_mb = disk_usage.free / (1024**2)
            
            if free_space_mb < 100:  # Moins de 100 MB
                messagebox.showerror("Erreur", f"Espace disque insuffisant: {free_space_mb:.1f} MB libre\nMinimum requis: 100 MB")
                return False
            
            # Vérifier les permissions
            test_file = "test_export_permissions.tmp"
            try:
                with open(test_file, 'w') as f:
                    f.write("test")
                os.remove(test_file)
            except Exception as e:
                messagebox.showerror("Erreur", f"Permissions insuffisantes: {str(e)}")
                return False
            
            return True
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la vérification: {str(e)}")
            return False

    def _export_simulation_analysis_robust(self, file_path: str) -> bool:
        """Exporte l'analyse de simulation avec gestion d'erreurs robuste"""
        if not self.simulation_results:
            return False
        
        try:
            # Créer le répertoire de destination
            output_dir = os.path.dirname(file_path)
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
            
            # Test d'écriture
            test_path = file_path + ".test"
            with open(test_path, 'w') as f:
                f.write("test")
            os.remove(test_path)
            
            # Export normal
            result = self.simulation_results[0]
            return self.simulation_analyzer.export_to_csv(result, file_path)
            
        except PermissionError:
            messagebox.showerror("Erreur", "Permissions insuffisantes pour écrire le fichier")
            return False
        except OSError as e:
            messagebox.showerror("Erreur", f"Erreur système: {e}")
            return False
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
            return False

    def _export_time_series_robust(self, output_path: str) -> bool:
        """Exporte les séries temporelles avec gestion d'erreurs robuste"""
        try:
            if not self.simulation_results:
                print("X Aucun résultat de simulation disponible")
                return False
            
            # Utiliser le premier résultat pour l'export
            result = self.simulation_results[0]
            
            # Utiliser la nouvelle méthode d'export des données réelles
            success = self.simulation_analyzer.export_real_time_series_to_csv(result, output_path)
            
            if success:
                print(f"V Export des séries temporelles réelles réussi: {output_path}")
                return True
            else:
                print(f"X Échec de l'export des séries temporelles réelles")
                return False
                
        except Exception as e:
            print(f"X Erreur lors de l'export des séries temporelles: {str(e)}")
            return False

    def _export_validation_summary_robust(self, file_path: str) -> bool:
        """Exporte le résumé de validation avec gestion d'erreurs robuste"""
        if not self.current_results:
            return False
        
        try:
            # Créer le répertoire de destination
            output_dir = os.path.dirname(file_path)
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
            
            # Test d'écriture
            test_path = file_path + ".test"
            with open(test_path, 'w') as f:
                f.write("test")
            os.remove(test_path)
            
            # Convertir les résultats de validation en SimulationResult
            simulation_results = []
            for file_path, validation_result in self.current_results.items():
                # Créer un SimulationResult à partir du ValidationResult
                sim_result = SimulationResult(
                    file_path=file_path,
                    simulation_name=validation_result.machine_name,
                    machine_name=validation_result.machine_name,
                    is_input_file=True,
                    has_results=False,
                    input_parameters={},
                    magnetic_parameters={},
                    electrical_parameters={},
                    structural_parameters={},
                    simulation_results={},
                    errors=validation_result.errors,
                    warnings=validation_result.warnings
                )
                simulation_results.append(sim_result)
            
            return self.simulation_analyzer.export_summary_to_csv(simulation_results, file_path)
            
        except PermissionError:
            messagebox.showerror("Erreur", "Permissions insuffisantes pour écrire le fichier")
            return False
        except OSError as e:
            messagebox.showerror("Erreur", f"Erreur système: {e}")
            return False
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {e}")
            return False

    def test_az_extraction(self):
        """Fonction pour tester l'extraction de A_z"""
        if not self.selected_files:
            messagebox.showwarning("Aucun fichier", "Aucun fichier sélectionné. Veuillez d'abord sélectionner un fichier.")
            return
        
        file_path = self.selected_files[0]
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Assurez-vous que le fichier est un fichier de résultats (Output)
            if data.get('__class__') != 'Output':
                messagebox.showwarning("Attention", "Ce fichier n'est pas un fichier de résultats (Output).")
                return
            
            # Utiliser le simulateur pour extraire A_z
            result = self.simulation_analyzer.analyze_output_file(file_path)
            
            if result.has_results and result.simulation_results:
                # Afficher les résultats de simulation
                self.display_simulation_results()
                
                # Afficher l'analyse des défauts
                self.display_defect_analysis(result)
                
                # Afficher les paramètres critiques
                self.display_critical_parameters(result)
                
                # Afficher la structure JSON
                self.display_json_structure(file_path)
                
                messagebox.showinfo("Test A_z", "Extraction de A_z terminée avec succès!")
            else:
                messagebox.showwarning("Attention", "Aucun résultat de simulation trouvé ou l'analyse a échoué.")
                
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'extraction de A_z: {str(e)}")

    def export_real_data(self):
        """Exporte les données temporelles réelles sans répétition cyclique"""
        if not self.simulation_results:
            messagebox.showwarning("Aucun résultat", "Aucun fichier analysé. Veuillez d'abord analyser des fichiers.")
            return
        
        if not self.check_export_prerequisites():
            return
        
        # Demander le type d'export
        export_types = [
            "Analyse complète (tous les paramètres)",
            "Séries temporelles uniquement", 
            "Résumé de validation"
        ]
        
        export_type = tk.StringVar(value=export_types[0])
        
        # Créer une fenêtre de dialogue
        dialog = tk.Toplevel(self.root)
        dialog.title("Exporter Données Réelles")
        dialog.geometry("500x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Centrer la fenêtre
        dialog.geometry("+%d+%d" % (self.root.winfo_rootx() + 100, self.root.winfo_rooty() + 100))
        
        # Widgets
        ttk.Label(dialog, text="Choisissez le type d'export:", font=('Arial', 10, 'bold')).pack(pady=10)
        
        for export_type_option in export_types:
            ttk.Radiobutton(dialog, text=export_type_option, variable=export_type, value=export_type_option).pack(anchor=tk.W, padx=20)
        
        ttk.Label(dialog, text="\nFichier de sortie:").pack(pady=(20, 5))
        
        file_frame = ttk.Frame(dialog)
        file_frame.pack(fill=tk.X, padx=20)
        
        file_var = tk.StringVar(value="export_real_data.csv")
        file_entry = ttk.Entry(file_frame, textvariable=file_var, width=40)
        file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        def browse_file():
            filename = filedialog.asksaveasfilename(
                title="Sauvegarder le fichier CSV",
                defaultextension=".csv",
                filetypes=[("Fichiers CSV", "*.csv"), ("Tous les fichiers", "*.*")]
            )
            if filename:
                file_var.set(filename)
        
        ttk.Button(file_frame, text="Parcourir", command=browse_file).pack(side=tk.RIGHT, padx=(10, 0))
        
        # Boutons
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=20)
        
        def do_export():
            try:
                output_path = file_var.get()
                if not output_path:
                    messagebox.showerror("Erreur", "Veuillez spécifier un fichier de sortie.")
                    return
                
                success_count = 0
                total_count = len(self.simulation_results) # Utiliser self.simulation_results
                
                for result in self.simulation_results: # Parcourir les résultats d'analyse
                    try:
                        if export_type.get() == export_types[0]:  # Analyse complète
                            success = self._export_simulation_analysis_robust(output_path) # Utiliser la méthode robuste
                        elif export_type.get() == export_types[1]:  # Séries temporelles
                            success = self._export_time_series_robust(output_path) # Utiliser la méthode robuste
                        else:  # Résumé de validation
                            success = self._export_validation_summary_robust(output_path) # Utiliser la méthode robuste
                        
                        if success:
                            success_count += 1
                    
                    except Exception as e:
                        print(f"Erreur lors de l'export de {result.file_path}: {e}")
                
                dialog.destroy()
                
                if success_count > 0:
                    messagebox.showinfo("Export réussi", 
                                      f"Export terminé avec succès pour {success_count}/{total_count} fichier(s).\n"
                                      f"Fichier sauvegardé: {output_path}")
                else:
                    messagebox.showerror("Erreur d'export", 
                                       "Aucun fichier n'a pu être exporté. Vérifiez les logs pour plus de détails.")
            
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
        
        ttk.Button(button_frame, text="Exporter", command=do_export).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, padx=5)

def main():
    """Fonction principale"""
    root = tk.Tk()
    app = PyleecanJsonViewer(root)
    root.mainloop()

if __name__ == "__main__":
    main() 