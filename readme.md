# Market Basket Analysis using Apriori Algorithm

This project implements **Market Basket Analysis** using the **Apriori algorithm** to discover frequent itemsets and association rules from transactional retail data.

The objective is to identify relationships between products commonly purchased together.

---

## Objective

To extract association rules that help understand customer purchasing behavior using support, confidence, and lift metrics.

---

## Dataset

- **File:** `Market_Basket_Optimisation.csv`
- **Description:** Each row represents a transaction, and each column represents an item purchased.
- Empty values are represented as `0`.

---

## Methodology

### Association Rule Mining
The Apriori algorithm is used to:
- Identify frequent itemsets
- Generate association rules
- Filter rules based on support, confidence, and lift thresholds

---

## Algorithm Details

- **Algorithm:** Apriori
- **Minimum Support:** 0.003
- **Minimum Confidence:** 0.2
- **Minimum Lift:** 3
- **Rule Length:** 2 items

---

## Workflow

1. Load transaction dataset
2. Convert rows into a list of transactions
3. Apply Apriori algorithm
4. Extract association rules
5. Display rules with support, confidence, and lift

---

## Output

A DataFrame containing:
- **Items:** Product combinations
- **Support:** Frequency of itemset
- **Confidence:** Rule reliability
- **Lift:** Strength of association

---

## How to Run

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
