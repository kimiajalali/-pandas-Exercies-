import pandas as pd
quantities = ['4 cup', '4 cup', '2 large', '1 can' ]
items = ['Flour', 'Milk', 'Eggs', 'Spam']
recipe = pd.Series(quantities, index=items, name='Dinner')
print(recipe)