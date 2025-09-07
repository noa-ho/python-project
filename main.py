from itertools import count

import pandas as pd
import numpy as np

customers = [f'customer{i}' for i in range(1, 21)]
persons = np.random.randint(1, 5, size=20)
days = np.random.randint(2, 15, size=20)
extras = np.random.randint(400, 1701, size=20)

df = pd.DataFrame({
    'Customer': customers,
    'Persons': persons,
    'Days': days,
    'Extras': extras
})

df['paywvat'] = 300 * df['Persons'] + 400 * df['Days'] + df['Extras']
df['pay'] = df['paywvat'] * 1.17

new_customer = {
    'Customer': 'customer21',
    'Persons': 2,
    'Days': 7,
    'Extras': 567
}

new_customer['paywvat'] = 300 * new_customer['Persons'] + 400 * new_customer['Days'] + new_customer['Extras']
new_customer['pay'] = new_customer['paywvat'] * 1.17

df = pd.concat([df, pd.DataFrame([new_customer])], ignore_index=True)

print(df)
max1=df['Extras'].max()
print(max1)
min1=df['Days'].min()
print(min1)
count_2 = (df['Persons'] == 1).sum()
print(count_2)
filtered_df = df[df['pay'] > 5000][['Customer', 'Persons']]
print(filtered_df)
average=df['paywvat'].mean()
print(average)