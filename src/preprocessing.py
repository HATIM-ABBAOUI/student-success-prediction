import pandas as pd 
  
  
def load_data(path): 
    """Charger les donnees depuis un fichier CSV.""" 
    return pd.read_csv(path) 
  
  
def explore_data(data): 
    """Afficher un apercu et des statistiques descriptives.""" 
    print(data.head()) 
    print(data.info()) 
    print(data.describe()) 
def check_missing_values(data): 
    """Compter les valeurs manquantes par colonne.""" 
    return data.isnull().sum() 
  
  
def clean_data(data): 
    """Supprimer les lignes contenant des valeurs manquantes.""" 
    return data.dropna() 
def remove_duplicates(data):
    """Supprimer les lignes en double."""
    return data.drop_duplicates()
