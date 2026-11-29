import pandas as pd 
  
  
def load_data(path): 
    """Charger les donnees depuis un fichier CSV.""" 
    return pd.read_csv(path) 
  
  
def explore_data(data): 
    """Afficher un apercu et des statistiques descriptives.""" 
    print(data.head()) 
    print(data.info()) 
    print(data.describe()) 
