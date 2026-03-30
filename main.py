import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('data of gurugram real Estate.csv')
print(df.info())
#Data Cleaning 
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.info())
df = df.drop_duplicates()

#Numeric Columns Cleaning
df['price'] = df['price'].str.replace('₹', '').str.replace(',', '').astype(float)
df['area'] = df['area'].astype(str).str.replace('sqft', '').str.replace(',', '').astype(float)
df['rate_per_sqft'] = df['rate_per_sqft'].str.replace('₹', '').str.replace(',', '').astype(float)


#Categorical Columns Cleaning
df['status']= df['status'].str.strip().str.lower()
df['rera_approval'] = df['rera_approval'].str.strip().str.lower().map({'approved by rera': True, 'not approved by rera': False })
df['flat_type'] = df['flat_type'].str.strip().str.lower()

df = df.drop_duplicates()
# print(df.info()) 

#Question 1 :Which is the costliest flat in the dataset
costliest_flat = df.loc[df['price'].idxmax()]
print(costliest_flat)
'''
Lets write this output as a sentence:
price                                1226300000.0
status                              ready to move
area                                      16500.0
rate_per_sqft                             74323.0
property_type    6 BHK Apartment in DLF Camellias
locality                                Sector 42
builder_name                    Provident Capital
rera_approval                               False
bhk_count
6.0
socity                              DLF Camellias
company_name                                  DLF
flat_type                               apartment
'''
print(f"The costliest flat in the dataset is a {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of ₹{costliest_flat['price']:.2f}. It has an area of {costliest_flat['area']} sqft and a rate per sqft of ₹{costliest_flat['rate_per_sqft']:.2f}. The flat is currently {costliest_flat['status']} and is built by {costliest_flat['builder_name']}. RERA approval status: {'Approved' if costliest_flat['rera_approval'] else 'Not Approved'}.")

#Question 2: Which locality has the highest average price?
highest_avg_price_locality = df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {highest_avg_price_locality}.")

print(df.groupby('locality')['price'].mean().sort_values(ascending=False).head(10))

#Question 3: Which locality had the highest rate per square foot?
highest_rate_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest average rate per square foot is {highest_rate_locality}.")

# Question 4: Do ready to move flats have a higher average price than under construction flats?
avg_price_ready_to_move = df[df['status'] == 'ready to move']['price'].mean()
avg_price_under_construction = df[df['status'] == 'under construction']['price'].mean()
print(f"Average price of ready to move flats: ₹{avg_price_ready_to_move:.2f}")
print(f"Average price of under construction flats: ₹{avg_price_under_construction:.2f}")
if avg_price_ready_to_move > avg_price_under_construction:
    print("Ready to move flats have a higher average price than under construction flats.")
elif avg_price_ready_to_move < avg_price_under_construction:    
    print("Under construction flats have a higher average price than ready to move flats.")
else:   
    print("Ready to move flats and under construction flats have the same average price.")

#Question 5: Do RERA Approved properties command a price premium?
avg_price_rera_approved = df[df['rera_approval'] == True]['price'].mean()
avg_price_not_rera_approved = df[df['rera_approval'] == False]['price'].mean()
print(f"Average price of RERA approved properties: ₹{avg_price_rera_approved:.2f}")
print(f"Average price of non-RERA approved properties: ₹{avg_price_not_rera_approved:.2f}")
if avg_price_rera_approved > avg_price_not_rera_approved:
    print("RERA approved properties command a price premium.")
elif avg_price_rera_approved < avg_price_not_rera_approved:
    print("Non-RERA approved properties command a price premium.")  
else:
    print("RERA approved properties and non-RERA approved properties have the same average price.")

#Question 6: how does area impact price?
sns.scatterplot(data=df, x='area', y='price')
plt.title('Area vs Price')
plt.xlabel('Area (sqft)')
plt.ylabel('Price (₹)')
plt.show()

#Question 7: which bhk configuration is most expensive?
most_expensive_bhk = df.groupby('bhk_count')['price'].mean().idxmax()
print(f"The most expensive BHK configuration is {most_expensive_bhk} BHK.")

#Question 8: do certain builders price higher?
avg_price_by_builder = df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(10)
print("Top 10 builders by average price:")
print(avg_price_by_builder)

#Question 9: do certain builders price higher?
avg_price_by_company = df.groupby('company_name')['price'].mean().sort_values(ascending=False).head(10)
print("Top 10 companies by average price:")
print(avg_price_by_company)

#Question 10: are larger homes more expensive per square foot?
sns.scatterplot(data=df, x='area', y='rate_per_sqft')
plt.title('Area vs Rate per Square Foot')
plt.xlabel('Area (sqft)')
plt.ylabel('Rate per Square Foot (₹)')
plt.show()

# print(df.groupby('bhk_count')['rate_per_sqft'].mean().sort_values(ascending=False) )

#Question 11: which property type is most expensive?
most_expensive_property_type = df.groupby('property_type')['price'].mean().idxmax()
print(f"The most expensive property type is {most_expensive_property_type}.")

#Question 12: which locality has the most expensive flats?
most_expensive_locality = df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the most expensive flats is {most_expensive_locality}.")

#Question 13: which locality has the most expensive flats per square foot?
most_expensive_locality_per_sqft = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the most expensive flats per square foot is {most_expensive_locality_per_sqft}.")
