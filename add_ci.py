import json

with open('Trader_Sentiment_Analysis.ipynb', 'r') as f:
    nb = json.load(f)

md_cell = {
   'cell_type': 'markdown',
   'metadata': {},
   'source': [
    '### Confidence Intervals for PnL\n',
    'Adding to our T-test, we calculate the 95% Confidence Interval (CI) for the expected PnL during Extreme Fear and Extreme Greed conditions.'
   ]
}

code_cell = {
   'cell_type': 'code',
   'execution_count': None,
   'metadata': {},
   'outputs': [],
   'source': [
    'import scipy.stats as stats\n',
    '\n',
    'fear = extreme_fear_pnl.dropna()\n',
    'mean = fear.mean()\n',
    'sem = stats.sem(fear)\n',
    'ci = stats.t.interval(0.95, len(fear)-1, loc=mean, scale=sem)\n',
    'print("95% CI for Extreme Fear PnL:", ci)\n',
    '\n',
    'greed = extreme_greed_pnl.dropna()\n',
    'mean_greed = greed.mean()\n',
    'sem_greed = stats.sem(greed)\n',
    'ci_greed = stats.t.interval(0.95, len(greed)-1, loc=mean_greed, scale=sem_greed)\n',
    'print("95% CI for Extreme Greed PnL:", ci_greed)\n'
   ]
}

nb['cells'].insert(-1, md_cell)
nb['cells'].insert(-1, code_cell)

with open('Trader_Sentiment_Analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)
