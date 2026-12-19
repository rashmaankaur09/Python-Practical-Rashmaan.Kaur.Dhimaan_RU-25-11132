# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 5
# Question: 5.3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
folder = Path(__file__).resolve().parent
df = pd.DataFrame({'month': range(1,13), 'revenue': [100+i*12 for i in range(12)],
                   'expenses': [70+i*7 for i in range(12)], 'ad': [10+i*2 for i in range(12)],
                   'category': ['A','B','C']*4, 'order': [20+i*3 for i in range(12)]})
df['profit'] = df.revenue-df.expenses
df.to_csv(folder/'business.csv', index=False)
fig, axes = plt.subplots(2,2, figsize=(10,7))
axes[0,0].plot(df.month, df.revenue, label='Revenue')
axes[0,0].plot(df.month, df.expenses, label='Expenses')
axes[0,0].set_title('Monthly finances'); axes[0,0].legend()
axes[0,1].scatter(df.ad, df.profit); axes[0,1].set(xlabel='Ad spend', ylabel='Profit', title='Advertising')
axes[1,0].bar(df.groupby('category').order.sum().index, df.groupby('category').order.sum().values)
axes[1,0].set_title('Category sales')
axes[1,1].hist(df.order, bins=5); axes[1,1].set_title('Order values')
fig.suptitle('Business Dashboard')
fig.tight_layout()
fig.savefig(folder/'dashboard.png', dpi=200)
plt.close(fig)
