from model import Model
from new_view import View
from tkinter import Tk, messagebox

class Controller:
    def __init__(self, root):
        self.model = Model()
        self.view = View(root)

        # Connecter les boutons aux méthodes
        self.view.ajouter_button.config(command=self.ajouter_commande)
        self.view.recherche_button.config(command=self.rechercher_client)
        self.view.afficher_button.config(command=self.afficher_commandes)
        self.view.modifier_button.config(command=self.modifier_commande)
        self.view.supprimer_button.config(command=self.supprimer_commande)

        # Raccourcis clavier
        root.bind("<Control-a>", lambda e: self.ajouter_commande())  # Ctrl+A pour ajouter
        root.bind("<Control-r>", lambda e: self.rechercher_client())  # Ctrl+R pour rechercher
        root.bind("<Delete>", lambda e: self.supprimer_commande())  # Suppr pour supprimer

    def ajouter_commande(self):
        self.view.modifier_statut("Ajout de la commande en cours...")
        try:
            data = (
                self.view.nom_client_entry.get().strip(),
                self.view.plat_entry.get().strip(),
                self.view.quantite_entry.get().strip(),
                self.view.date_commande_entry.get().strip(),
                self.view.statut_combobox.get().strip()
            )

            if not all(data):
                messagebox.showwarning("Attention", "Tous les champs doivent être remplis.")
                self.view.modifier_statut("Prêt")
                return

            quantite = int(data[2])  # Vérification de la validité de la quantité

            self.model.ajouter_commande((data[0], data[1], quantite, data[3], data[4]))
            messagebox.showinfo("Succès", "Commande ajoutée avec succès !")
            self.afficher_commandes()
        except ValueError:
            messagebox.showerror("Erreur", "La quantité doit être un entier valide.")
        self.view.modifier_statut("Prêt")

    def rechercher_client(self):
        self.view.modifier_statut("Recherche en cours...")
        nom_client = self.view.recherche_entrer.get().strip()
        if not nom_client:
            messagebox.showwarning("Attention", "Veuillez entrer un nom de client.")
            self.view.modifier_statut("Prêt")
            return

        commandes = self.model.rechercher_commande(nom_client)
        if commandes:
            self.view.afficher_commandes(commandes)
        else:
            messagebox.showinfo("Résultat", f"Aucune commande trouvée pour le client '{nom_client}'.")
        self.view.modifier_statut("Prêt")

    def afficher_commandes(self):
        self.view.modifier_statut("Chargement des commandes...")
        commandes = self.model.lire_commandes()
        self.view.afficher_commandes(commandes)
        self.view.modifier_statut("Prêt")

    def modifier_commande(self):
        selected_item = self.view.resultat_table.selection()
        if not selected_item:
            messagebox.showwarning("Attention", "Veuillez sélectionner une commande à modifier.")
            return

        try:
            commande_id = self.view.resultat_table.item(selected_item)['values'][0]
            new_data = (
                self.view.nom_client_entry.get().strip(),
                self.view.plat_entry.get().strip(),
                self.view.quantite_entry.get().strip(),
                self.view.date_commande_entry.get().strip(),
                self.view.statut_combobox.get().strip(),
                commande_id
            )

            if not all(new_data[:-1]):
                messagebox.showwarning("Attention", "Tous les champs doivent être remplis.")
                return

            quantite = int(new_data[2])  # Vérification de la validité de la quantité

            self.model.modifier_commande((new_data[0], new_data[1], quantite, new_data[3], new_data[4], new_data[5]))
            messagebox.showinfo("Succès", "Commande modifiée avec succès !")
            self.afficher_commandes()
        except ValueError:
            messagebox.showerror("Erreur", "La quantité doit être un entier valide.")

    def supprimer_commande(self):
        selected_items = self.view.resultat_table.selection()
        if not selected_items:
            messagebox.showwarning("Attention", "Veuillez sélectionner des commandes à supprimer.")
            return

        confirm = messagebox.askyesno("Confirmation", f"Êtes-vous sûr de vouloir supprimer {len(selected_items)} commande(s) ?")
        if not confirm:
            return

        for item in selected_items:
            commande_id = self.view.resultat_table.item(item)['values'][0]
            self.model.supprimer_commande(commande_id)
        messagebox.showinfo("Succès", "Commandes supprimées avec succès !")
        self.afficher_commandes()
