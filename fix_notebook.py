import json

with open("Trader_Sentiment_Analysis.ipynb", "r") as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if "df_clean" in line and "sentiment_order" in line:
                cell['source'][i] = line.replace("df_clean", "df_filtered").replace("sentiment_order", "['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']")
            # Fix another place where 'df_clean' might be used
            # Wait, no, just 'df_clean' and 'sentiment_order' are what we saw.
            # But let's verify if there are any other 'df_clean' mentions since they renamed it to df_filtered
            if "df_clean" in line:
                cell['source'][i] = line.replace("df_clean", "df_filtered")

with open("Trader_Sentiment_Analysis.ipynb", "w") as f:
    json.dump(nb, f, indent=1)
