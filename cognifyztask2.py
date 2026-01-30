import pandas as pd

# 1. Load Dataset
df = pd.read_csv("/Users/ramdenivasavi/Desktop/cognifyz/zomato.csv")
print("Dataset Loaded Successfully")

# 2. Select Required Columns
df = df[['Restaurant Name', 'Cuisines', 'Price range', 'Aggregate rating', 'Votes']]

# 3. Handle Missing Values
df['Cuisines'].fillna("Not Available", inplace=True)

# 4. Extract Primary Cuisine
df['Primary Cuisine'] = df['Cuisines'].apply(lambda x: x.split(',')[0])

# 5. Sample User Preferences
preferred_cuisine = "Italian"
preferred_price_range = 3
minimum_rating = 4.0

print("\nUser Preferences:")
print("Cuisine:", preferred_cuisine)
print("Price Range:", preferred_price_range)
print("Minimum Rating:", minimum_rating)

# 6. Recommendation Logic
recommended = df[
    (df['Primary Cuisine'] == preferred_cuisine) &
    (df['Price range'] == preferred_price_range) &
    (df['Aggregate rating'] >= minimum_rating)
]

recommended = recommended.sort_values(
    by=['Aggregate rating', 'Votes'],
    ascending=False
)

# 7. Output
if recommended.empty:
    print("\nNo restaurants found for given preferences.")
else:
    print("\nRecommended Restaurants:")
    print(recommended.head(5))
