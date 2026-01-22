import pandas as pd
from apyori import apriori

# Load dataset
df = pd.read_csv("Market_Basket_Optimisation.csv")

# Convert dataset into list of transactions
transactions = []
for i in range(len(df)):
    transactions.append(
        [str(df.values[i, j]) for j in range(df.shape[1]) if str(df.values[i, j]) != '0']
    )

# Apply Apriori algorithm
rules = apriori(
    transactions=transactions,
    min_support=0.003,
    min_confidence=0.2,
    min_lift=3,
    min_length=2,
    max_length=2
)

results = list(rules)

# Extract rules into structured format
output = []
for rule in results:
    for ordered_stat in rule.ordered_statistics:
        items = ', '.join(rule.items)
        output.append([
            items,
            rule.support,
            ordered_stat.confidence,
            ordered_stat.lift
        ])

rules_df = pd.DataFrame(
    output,
    columns=['Items', 'Support', 'Confidence', 'Lift']
)

print(rules_df)
