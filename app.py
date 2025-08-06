import streamlit as st
import pandas as pd

# Sample rental data
data = {
    'zip': ['33101', '33139', '33301', '33401', '33020'],
    'bedrooms': [1, 2, 3, 2, 1],
    'base_rent': [1800, 2400, 2900, 2200, 1700],
    'pool_adj': [100, 150, 200, 120, 80],
    'parking_adj': [75, 100, 100, 90, 70],
    'washer_dryer_adj': [50, 100, 100, 80, 60],
    'pet_friendly_adj': [50, 75, 100, 70, 50],
    'occupancy_rate': [0.82, 0.88, 0.75, 0.78, 0.80]
}
df = pd.DataFrame(data)

st.set_page_config(page_title="Rental Income Predictor", layout="centered")
st.title("🏠 Rental Income Prediction Dashboard")

st.markdown("Predict rental income based on location and property features.")

# User Inputs
zip_code = st.selectbox("Select ZIP Code", df['zip'].unique())
bedrooms = st.selectbox("Number of Bedrooms", sorted(df['bedrooms'].unique()))
pool = st.checkbox("Pool")
parking = st.checkbox("Parking")
washer_dryer = st.checkbox("Washer/Dryer")
pet_friendly = st.checkbox("Pet-Friendly")

# Filter data
row = df[(df['zip'] == zip_code) & (df['bedrooms'] == bedrooms)]
if row.empty:
    st.error("No data found for this combination.")
else:
    row = row.iloc[0]
    rent = row['base_rent']
    if pool: rent += row['pool_adj']
    if parking: rent += row['parking_adj']
    if washer_dryer: rent += row['washer_dryer_adj']
    if pet_friendly: rent += row['pet_friendly_adj']
    
    seasonal_adjusted = round(rent * 0.9, 2)
    occupancy = int(row['occupancy_rate'] * 100)

    # Output
    st.subheader("📊 Predicted Results:")
    st.write(f"**Estimated Monthly Rent:** ${rent}")
    st.write(f"**Seasonal Adjustment:** ${seasonal_adjusted}")
    st.write(f"**Estimated Occupancy Rate:** {occupancy}%")
    
    # Investment Grade
    if rent > 2500:
        grade = "A"
    elif rent > 2000:
        grade = "B"
    else:
        grade = "C"
    st.write(f"**Investment Grade:** {grade}")
