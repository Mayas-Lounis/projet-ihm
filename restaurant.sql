CREATE DATABASE restaurant;

USE restaurant;

CREATE TABLE commandes (
    Id INT AUTO_INCREMENT PRIMARY KEY,
    Nom_client VARCHAR(50),
    Plat VARCHAR(50),
    Quantité INT,
    Date_commande DATE,
    Statut VARCHAR(20)
);
