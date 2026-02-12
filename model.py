import mysql.connector

class Model:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",  
            password="mayas",  
            port=3307,
            database="restaurant"
        )
        self.cursor = self.conn.cursor()

    def ajouter_commande(self, data):
        query = "INSERT INTO commandes (nom_client, plat, quantite, date_commande, statut) VALUES (%s, %s, %s, %s, %s)"
        self.cursor.execute(query, data)
        self.conn.commit()

    def rechercher_commande(self, nom_client):
        query = "SELECT * FROM commandes WHERE LOWER(nom_client) LIKE LOWER(%s)"
        self.cursor.execute(query, ('%' + nom_client + '%',))
        return self.cursor.fetchall()

    def lire_commandes(self):
        query = "SELECT * FROM commandes"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def modifier_commande(self, data):
        query = "UPDATE commandes SET nom_client = %s, plat = %s, quantite = %s, date_commande = %s, statut = %s WHERE id = %s"
        self.cursor.execute(query, data)
        self.conn.commit()

    def supprimer_commande(self, commande_id):
        query = "DELETE FROM commandes WHERE id = %s"

        self.cursor.execute(query, (commande_id,))
        self.conn.commit()
