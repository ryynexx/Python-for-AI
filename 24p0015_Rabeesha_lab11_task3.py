import numpy as np

sales_data = np.random.randint(200,1001,(3,12))
print("Sales Data:\n",sales_data)

total_sales = np.sum(sales_data,axis = 1)
print("Per-Product sales:\n",total_sales)

monthly_sales = np.sum(sales_data,axis = 1)
print("Per-month sales:\n",monthly_sales)

print("Highest month sales:\n",np.max(monthly_sales),"\nmonth :\n",np.argmax(monthly_sales)+1)

overall_sales = total_sales.sum()
percentage = (total_sales / overall_sales) * 100

print("\nPercentage Contribution of Each Product (%):\n", percentage)

sorted_indices = np.argsort(total_sales)[::-1]    # Descending order
sorted_sales = sales_data[sorted_indices]

print("\nProducts Sorted by Total Sales (Highest → Lowest):\n", sorted_sales)

np.save("sales.npy", sales_data)

loaded_sales = np.load("sales.npy")
print("\nLoaded Sales Data (from sales.npy):\n", loaded_sales)

