import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

# Graphique 1 : ventes par produit
fig1 = px.bar(données, x='produit', y='qte', title='Ventes par produit')
fig1.write_html('ventes-par-produit.html')

# Graphique 2 : chiffre d'affaires par produit
données['ca'] = données['prix'] * données['qte']
fig2 = px.bar(données, x='produit', y='ca', title="Chiffre d'affaires par produit")
fig2.write_html('ca-par-produit.html')

print('Graphiques générés avec succès !')