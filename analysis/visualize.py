import os
import matplotlib.pyplot as plt

os.makedirs('visualizations', exist_ok=True)

return_rate = (
    merged_data.groupby('payment_method')['returned'].mean() * 100
)

plt.figure(figsize=(8, 5))
return_rate.plot(kind='bar')

plt.title('Return Rate by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Return Rate (%)')
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig('visualizations/return_rate_by_payment.png')
plt.show()

print("Chart saved successfully.")
print(os.path.exists('visualizations/return_rate_by_payment.png'))

import matplotlib.pyplot as plt

return_rate = (
    merged_data.groupby('payment_method')['returned'].mean() * 100
).sort_values(ascending=False)

plt.figure(figsize=(8, 5))

bars = plt.bar(return_rate.index, return_rate.values)

plt.bar_label(
    bars,
    labels=[f'{value:.1f}%' for value in return_rate.values],
    padding=3
)

plt.title('COD Returns at 44.4% — 3x Card')
plt.xlabel('Payment Method')
plt.ylabel('Return Rate (%)')

plt.tight_layout()
plt.savefig('visualizations/return_rate_by_payment.png')
plt.show()

import matplotlib.pyplot as plt

monthly_revenue_corrected = (
    merged_data[merged_data['is_outlier'] == False]
    .groupby('year_month')['order_value']
    .sum()
)

plt.figure(figsize=(9, 5))

plt.plot(
    monthly_revenue_corrected.index.astype(str),
    monthly_revenue_corrected.values,
    marker='o'
)

plt.title('Monthly Revenue Trend — March 2026 Peak')
plt.xlabel('Month')
plt.ylabel('Revenue (INR)')

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('visualizations/monthly_revenue_trend.png')
plt.show()

print("Monthly revenue chart saved successfully.")
