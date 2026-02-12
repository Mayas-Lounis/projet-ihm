import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry

class View:
    def __init__(self, root):
        self.root = root
        self.root.title("Suivi des commandes")
        self.root.configure(bg="#F3F4F6")
        self.root.geometry("1000x1000")

        # Configurer la grille principale pour centrer le contenu dynamiquement
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Cadre principal centré
        self.main_frame = tk.Frame(root, bg="#FFFFFF", bd=5, relief="solid", padx=20, pady=20)
        self.main_frame.grid(row=0, column=0)

        # Barre de statut
        self.barre_statut = tk.Label(root, text="Prêt", bg="#F3F4F6", font=("Arial", 10), anchor="w")
        self.barre_statut.grid(row=1, column=0, sticky="ew")

        # Menu principal
        barre_menu = tk.Menu(root)

        # Menu Thème
        theme_menu = tk.Menu(barre_menu, tearoff=0)
        theme_menu.add_command(label="Basculer Thème", command=self.theme_sombre)
        barre_menu.add_cascade(label="Thème", menu=theme_menu)
        
        # Menu Aide
        aide_menu = tk.Menu(barre_menu, tearoff=0)
        aide_menu.add_command(label="Aide", command=self.afficher_aide)
        barre_menu.add_cascade(label="Aide", menu=aide_menu)

        root.config(menu=barre_menu)

        # Section 1 : Ajouter une commande
        section1 = tk.Frame(self.main_frame, bg="#F9FAFB", bd=2, relief="groove", padx=15, pady=15)
        section1.grid(row=0, column=0, sticky="ew", pady=10)

        tk.Label(section1, text="Nom client:", bg="#F9FAFB", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5, padx=5, sticky="w")
        self.nom_client_entry = tk.Entry(section1, bg="#F3F4F6", font=("Arial", 12))
        self.nom_client_entry.grid(row=0, column=1, pady=5, padx=5, sticky="ew")

        tk.Label(section1, text="Plat:", bg="#F9FAFB", font=("Arial", 12, "bold")).grid(row=1, column=0, pady=5, padx=5, sticky="w")
        self.plat_entry = tk.Entry(section1, bg="#F3F4F6", font=("Arial", 12))
        self.plat_entry.grid(row=1, column=1, pady=5, padx=5, sticky="ew")

        tk.Label(section1, text="Quantité:", bg="#F9FAFB", font=("Arial", 12, "bold")).grid(row=2, column=0, pady=5, padx=5, sticky="w")
        self.quantite_entry = tk.Entry(section1, bg="#F3F4F6", font=("Arial", 12))
        self.quantite_entry.grid(row=2, column=1, pady=5, padx=5, sticky="ew")

        tk.Label(section1, text="Date commande (YYYY-MM-DD):", bg="#F9FAFB", font=("Arial", 12, "bold")).grid(row=3, column=0, pady=5, padx=5, sticky="w")
        self.date_commande_entry = DateEntry(section1, background="#3498DB", foreground="white", font=("Arial", 12), date_pattern="yyyy-mm-dd")
        self.date_commande_entry.grid(row=3, column=1, pady=5, padx=5, sticky="ew")

        tk.Label(section1, text="Statut:", bg="#F9FAFB", font=("Arial", 12, "bold")).grid(row=4, column=0, pady=5, padx=5, sticky="w")
        self.statut_combobox = ttk.Combobox(section1, values=["En cours", "Livré", "Annulé"], font=("Arial", 12))
        self.statut_combobox.grid(row=4, column=1, pady=5, padx=5, sticky="ew")

        # Boutons pour ajouter et afficher les commandes
        self.ajouter_button = tk.Button(section1, text="Ajouter Commande", bg="#007BFF", fg="white", font=("Arial", 12, "bold"))
        self.ajouter_button.grid(row=5, column=0, pady=10, sticky="ew")

        self.afficher_button = tk.Button(section1, text="Afficher Commandes", bg="#4CAF50", fg="white", font=("Arial", 12))
        self.afficher_button.grid(row=5, column=1, pady=10, padx=10, sticky="ew")

        section1.grid_columnconfigure(1, weight=1)

        # Section 2 : Rechercher une commande
        section2 = tk.Frame(self.main_frame, bg="#F9FAFB", bd=2, relief="groove", padx=15, pady=15)
        section2.grid(row=1, column=0, sticky="ew", pady=10)

        tk.Label(section2, text="Rechercher par nom de client:", bg="#F9FAFB", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5, padx=5, sticky="w")
        self.recherche_entrer = tk.Entry(section2, bg="#F3F4F6", font=("Arial", 12))
        self.recherche_entrer.grid(row=0, column=1, pady=10, padx=5, sticky="ew")

        self.recherche_button = tk.Button(section2, text="Rechercher", bg="#E74C3C", fg="white", font=("Arial", 12))
        self.recherche_button.grid(row=0, column=2, pady=10, padx=5, sticky="ew")

        section2.grid_columnconfigure(1, weight=1)

        # Section 3 : Tableau des commandes
        section3 = tk.Frame(self.main_frame, bg="#F9FAFB", bd=2, relief="groove", padx=15, pady=15)
        section3.grid(row=2, column=0, sticky="nsew", pady=0, padx=0)

        # Tableau des résultats
        self.resultat_table = ttk.Treeview(section3, columns=("Id", "Nom_client", "Plat", "Quantité", "Date_commande", "Statut"), show="headings", height=5, selectmode="extended")

        style = ttk.Style()
        style.configure("Treeview.Heading", background="#007BFF", foreground="#000", font=("Arial", 12, "bold"), anchor="center")
        style.configure("Treeview", background="#FFFFFF", foreground="#333333", rowheight=30, font=("Arial", 12))
        style.map("Treeview", background=[("alternate", "#F8F9FA")])

        self.resultat_table.heading("Id", text="ID")
        self.resultat_table.heading("Nom_client", text="Nom Client")
        self.resultat_table.heading("Plat", text="Plat")
        self.resultat_table.heading("Quantité", text="Quantité")
        self.resultat_table.heading("Date_commande", text="Date Commande")
        self.resultat_table.heading("Statut", text="Statut")

        self.resultat_table.column("Id", width=50, anchor="center")
        self.resultat_table.column("Nom_client", width=200, anchor="center")
        self.resultat_table.column("Plat", width=200, anchor="center")
        self.resultat_table.column("Quantité", width=100, anchor="center")
        self.resultat_table.column("Date_commande", width=150, anchor="center")
        self.resultat_table.column("Statut", width=120, anchor="center")

        self.resultat_table.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        self.resultat_table.tag_configure("En cours", background="#FFA500")  # Orange
        self.resultat_table.tag_configure("Livré", background="#28A745")  # Vert
        self.resultat_table.tag_configure("Annulé", background="#DC3545")  # Rouge
        self.resultat_table.tag_configure("selected", background="#3498DB")  # Bleu sélectionné

        # Boutons pour modification et suppression
        self.modifier_button = tk.Button(section3, text="Modifier", bg="#FFC107", fg="black", font=("Arial", 12, "bold"))
        self.modifier_button.grid(row=1, column=0, pady=10, sticky="ew")

        self.supprimer_button = tk.Button(section3, text="Supprimer sélection", bg="#DC3545", fg="white", font=("Arial", 12, "bold"))
        self.supprimer_button.grid(row=2, column=0, pady=10, sticky="ew")

        section3.grid_rowconfigure(0, weight=1)
        section3.grid_columnconfigure(0, weight=1)

        self.ajouter_button.bind("<Enter>", lambda e: self.afficher_tooltip(e, "Ajoute une nouvelle commande."))
        self.ajouter_button.bind("<Leave>", self.supprimer_tooltip)
        self.recherche_button.bind("<Enter>", lambda e: self.afficher_tooltip(e, "Recherche les commandes par nom."))
        self.recherche_button.bind("<Leave>", self.supprimer_tooltip)

        self.resultat_table.bind("<ButtonRelease-1>", self.ligne_selectionner)

    def appliquer_couleur(self):
        for item in self.resultat_table.get_children():
            statut = self.resultat_table.item(item, "values")[5]
            self.resultat_table.item(item, tags=(statut,))

    def afficher_commandes(self, commandes):
        for item in self.resultat_table.get_children():
            self.resultat_table.delete(item)

        for commande in commandes:
            self.resultat_table.insert("", "end", values=commande)

        self.appliquer_couleur()

    def ligne_selectionner(self, event):
        self.appliquer_couleur()
        selected_item = self.resultat_table.selection()
        if selected_item:
            self.resultat_table.item(selected_item, tags=("selected",))

    def theme_sombre(self):
        if self.root.cget("bg") == "#F3F4F6":
            self.root.configure(bg="#333333")
            self.main_frame.configure(bg="#444444")
            self.barre_statut.configure(bg="#444444", fg="#FFFFFF")
        else:
            self.root.configure(bg="#F3F4F6")
            self.main_frame.configure(bg="#FFFFFF")
            self.barre_statut.configure(bg="#F3F4F6", fg="#000000")

    def modifier_statut(self, message):
        self.barre_statut.config(text=message)
        self.root.update_idletasks()

    def afficher_aide(self):
        help_window = tk.Toplevel(self.root)
        help_window.title("Aide")
        help_window.geometry("400x300")
        tk.Label(help_window, text="Guide d'utilisation", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(help_window, text="1. Ajouter une commande : Remplir les champs et cliquer sur 'Ajouter Commande'.(Ctrl+a)\n"
                                       "2. Rechercher : Entrer le nom du client et cliquer sur 'Rechercher'.(Ctrl+r)\n"
                                       "3. Supprimer : Sélectionner une commande et cliquer sur 'Supprimer'.(Supp)",
                 font=("Arial", 12), wraplength=350, justify="left").pack(pady=10)

    def afficher_tooltip(self, event, text):
        if hasattr(self, "tooltip"):
            return

        self.tooltip = tk.Toplevel(self.root)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.geometry(f"+{event.x_root + 10}+{event.y_root + 10}")
        tk.Label(self.tooltip, text=text, bg="yellow", font=("Arial", 10)).pack()

    def supprimer_tooltip(self, event):
        if hasattr(self, "tooltip"):
            self.tooltip.destroy()
            del self.tooltip
