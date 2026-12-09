# Importer pandas
import pandas as pd

# Créer les données
data = {'col1': [1, 2, 3], 'col2': ['a', 'b', 'c'], 'col3': ['f', 'y', 'o'],'col4': ['v', 'x', 'q']}

# Créer le DataFrame avec un index personnalisé
df = pd.DataFrame(data, index=['11', '12', '13'])

# Afficher le résultat
print(df)

#pour avoir que la colonne 1 et 4
print(df[['col1', 'col4']])

# Afficher uniquement la 2e ligne
print(df.loc['12'])

# Afficher les deux premières lignes
print(df.loc[['11', '12']])

# Afficher une seule case (ligne 2, colonne col1)
print(df.loc['12', 'col1'])

#avec indexation
# Afficher la 2e ligne (index 1)
print(df.iloc[1])

# Afficher les deux premières lignes (index 0 et 1)
print(df.iloc[0:2])

# Afficher une seule case : ligne 2, colonne 1
print(df.iloc[1, 0])

