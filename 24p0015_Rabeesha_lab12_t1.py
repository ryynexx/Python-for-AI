import pandas as pd

transactions = pd.read_csv('transactions.csv')
print("\nTransactions Data:\n:",transactions)

transactions['CustomerName'] = transactions['CustomerName'].fillna("Unknown")
print("\nModified NaN Customer Names:\n",transactions)

transactions = transactions[transactions['Amount'] >= 0]
print("\nDropped Negative Amount Rows:\n",transactions)

transactions.drop_duplicates(inplace=True)
print("\nDuplicates Dropped:\n",transactions)

transactions['City'] = transactions['City'].str.capitalize()
print("\nstrings corrected:\n",transactions)

transactions['PurchaseDate'] = pd.to_datetime(transactions['PurchaseDate'],format='mixed')
amount_city = transactions.groupby('City')['Amount'].sum()
print("\nTotal Amounts per City:\n",amount_city)

amount_customer = transactions.groupby(['CustomerID','CustomerName'])['Amount'].sum()
print("\nTotal amount per customer:\n",amount_customer)
highest_customer = amount_customer.idxmax()
highest_amount = amount_customer.max()

print("\nHighest Spending customer:\n",highest_customer)
print("\nHighest Spending Amount:\n",highest_amount)

transactions.to_csv('cleaned_transactions.csv', index=False)

