import pandas as pd

def extraire_donnees_vin():
    """
    Télécharge les données de vin depuis l'URL UCI
    Retourne un DataFrame pandas
    """
    wine_url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data"
    
    try:
        # Télécharger les données
        wine_data = pd.read_csv(wine_url, header=None)
        print(f"Données extraites avec succès : {wine_data.shape[0]} lignes, {wine_data.shape[1]} colonnes")
        return wine_data
    
    except Exception as e:
        print(f"Erreur lors du téléchargement : {e}")
        return None



if __name__ == "__main__":
    data = extraire_donnees_vin()
    if data is not None:
        print("Premières lignes :")
        print(data.head())