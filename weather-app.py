import streamlit as st
import requests

st.set_page_config(page_title="Weather App", page_icon="🌤️")

with open("assets/style.html", "r") as f:
    css = f.read()
    st.markdown(css, unsafe_allow_html=True)

st.title("🌤️ Real-Time Weather App")
st.markdown("Get the latest weather information for any city.")


API_key = '526749befc5d4a486c943959b178af9c'

city_name = st.text_input("Enter city name")

if city_name:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather = data['weather'][0]['description'].title()
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            country = data['sys']['country']

            st.subheader(f"Weather in {city_name}")
            st.write(f"**Weather**: {weather}")
            st.write(f"**Temperature**: {temp}")
            st.write(f"**Feels like**: {feels_like}")
            st.write(f"**Humidity**: {humidity}")
            st.write(f"**Country**: {country}")
            st.write(f"**Wind Speed**: {wind_speed} m/s")

        else:
            st.error(f"City not found or API error. Code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        st.error(f"Request failed: {e}")



