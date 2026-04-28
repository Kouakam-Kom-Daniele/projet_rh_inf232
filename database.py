import sqlite3
import pandas as pd

def init_db():
    conn = sqlite3.connect('rh_data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS employes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  nom TEXT, poste TEXT, departement TEXT,
                  salaire REAL, performance REAL, date_embauche DATE)''')
    conn.commit()
    conn.close()

def ajouter_employe(nom, poste, dep, salaire, perf, date):
    conn = sqlite3.connect('rh_data.db')
    c = conn.cursor()
    c.execute("INSERT INTO employes (nom, poste, departement, salaire, performance, date_embauche) VALUES (?,?,?,?,?,?)",
              (nom, poste, dep, salaire, perf, date))
    conn.commit()
    conn.close()

def extraire_donnees():
    conn = sqlite3.connect('rh_data.db')
    df = pd.read_sql_query("SELECT * FROM employes", conn)
    conn.close()
    return df
