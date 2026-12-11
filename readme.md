# Market Basket Analysis using the Apriori Algorithm

This project applies the Apriori frequent-itemset algorithm to a retail transaction dataset and extracts association rules. The aim is to identify products that appear together in customer baskets.

## Dataset

`Market_Basket_Optimisation.csv` contains transactions in a row-oriented format. Each row contains item names; the script treats the string `"0"` as an empty slot and removes it when building transaction lists.

## Workflow

1. Read the CSV with pandas.
2. Convert each row into a list of non-empty item names.
3. Run `apyori.apriori` with:
   - Minimum support: `0.003`
   - Minimum confidence: `0.2`
   - Minimum lift: `3`
   - Minimum and maximum itemset length: `2`
4. Convert the generated ordered statistics into a pandas DataFrame.
5. Print item combinations with support, confidence, and lift.

## Metrics

- **Support** measures how often an itemset appears in all transactions.
- **Confidence** measures how often the consequent appears when the antecedent appears.
- **Lift** compares the observed co-occurrence to the co-occurrence expected if the items were independent.

## Technology

- Python
- pandas
- apyori

## Run locally

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/Market_Basket_Analysis_using_Apriori_Association_Rule_Based_Algorithm.git
cd Market_Basket_Analysis_using_Apriori_Association_Rule_Based_Algorithm

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas apyori
python association_rule_mining_apriori.py
```

## Output

The script prints a DataFrame with `Items`, `Support`, `Confidence`, and `Lift` columns. The current extraction joins the items in each frequent itemset; it does not explicitly format each rule as a directional antecedent-to-consequent pair.

## Notes

The support threshold is a fraction of the number of transactions. Adjust thresholds based on dataset size and the number of useful rules returned. Association rules describe co-occurrence, not causation.
