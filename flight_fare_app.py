import streamlit as st
import pickle
import pandas as pd
from datetime import datetime

# Load the trained model
model = pickle.load(open('flight_fare_model.pkl', 'rb'))

# Title
st.title('✈️ Flight Fare Prediction App')

# Input fields
st.header('Enter Flight Details:')

airline = st.selectbox('Airline', ['IndiGo', 'Air India', 'Jet Airways', 'SpiceJet', 'Vistara',
                                   'GoAir', 'Multiple carriers', 'Air Asia', 'Trujet',
                                   'Vistara Premium economy', 'Jet Airways Business',
                                   'Multiple carriers Premium economy'])

date = st.date_input('Journey Date')

source = st.selectbox('Source City', ['Delhi', 'Kolkata', 'Mumbai', 'Chennai', 'Bangalore'])

destination = st.selectbox('Destination City', ['Cochin', 'Delhi', 'New Delhi', 'Hyderabad', 'Kolkata', 'Bangalore'])

dep_time = st.time_input('Departure Time')

arr_time = st.time_input('Arrival Time')

total_stops = st.selectbox('Total Stops', ['non-stop', '1 stop', '2 stops', '3 stops', '4 stops'])

# Mapping dictionaries
airline_map = {
    'IndiGo': 0,
    'Air India': 1,
    'Jet Airways': 2,
    'SpiceJet': 3,
    'Vistara': 4,
    'GoAir': 5,
    'Multiple carriers': 6,
    'Air Asia': 7,
    'Trujet': 8,
    'Vistara Premium economy': 9,
    'Jet Airways Business': 10,
    'Multiple carriers Premium economy': 11
}

source_map = {
    'Delhi': 0,
    'Kolkata': 1,
    'Mumbai': 2,
    'Chennai': 3,
    'Bangalore': 4
}

destination_map = {
    'Cochin': 0,
    'Delhi': 1,
    'New Delhi': 2,
    'Hyderabad': 3,
    'Kolkata': 4,
    'Bangalore': 5
}

stops_map = {
    'non-stop': 0,
    '1 stop': 1,
    '2 stops': 2,
    '3 stops': 3,
    '4 stops': 4
}

# When 'Predict' button is clicked
if st.button('Predict Fare'):
    # Extract features
    journey_day = date.day
    journey_month = date.month
    journey_dow = date.weekday()  # ⬅️ Day of week as integer (0=Monday, 6=Sunday)

    dep_hour = dep_time.hour
    dep_minute = dep_time.minute

    arrival_hour = arr_time.hour
    arrival_minute = arr_time.minute

    # Estimate duration in minutes
    dep_datetime = datetime.combine(date, dep_time)
    arr_datetime = datetime.combine(date, arr_time)
    if arr_datetime < dep_datetime:
        arr_datetime = arr_datetime.replace(day=arr_datetime.day + 1)
    duration = (arr_datetime - dep_datetime).seconds // 60

    # Apply mapping (encoding)
    airline_encoded = airline_map.get(airline)
    source_encoded = source_map.get(source)
    destination_encoded = destination_map.get(destination)
    stops_encoded = stops_map.get(total_stops)

    # Create input DataFrame
    input_data = pd.DataFrame({
        'Airline': [airline_encoded],
        'Source': [source_encoded],
        'Destination': [destination_encoded],
        'Duration': [duration],
        'Total_Stops': [stops_encoded],
        'Additional_Info': [0],  # Assuming 'No info' is encoded as 0
        'Journey_Day': [journey_day],
        'Journey_Month': [journey_month],
        'Journey_DOW': [journey_dow],
        'Dep_Hour': [dep_hour],
        'Dep_Minute': [dep_minute],
        'Arrival_Hour': [arrival_hour],
        'Arrival_Minute': [arrival_minute]
    })

    # Predict
    prediction = model.predict(input_data)
    
    # Show result
    st.success(f'Predicted Flight Fare: ₹ {prediction[0]:,.2f}')
