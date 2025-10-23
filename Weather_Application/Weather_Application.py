import sys
import requests
import datetime 
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()

        # get user input widgets:
        self.city_label = QLabel("Enter city name: ", self)
        self.city_text_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.clear_button = QPushButton("Clear", self)

        self.temperature_label = QLabel(self)
        self.feels_like_label = QLabel(self)
        self.humidity_label = QLabel(self)

        self.emoji_label = QLabel(self)
        self.blank_label1 = QLabel(self)
        self.description_label = QLabel(self)
        self.blank_label2 = QLabel(self)

        self.wind_speed_label = QLabel(self)
        self.wind_direction_label = QLabel(self)
        self.visibility_label = QLabel(self)

        self.sun_rise_time_label = QLabel(self)
        self.sun_set_time_label = QLabel(self)
        self.day_time_label = QLabel(self)

        self.initUI()

    def initUI(self):

        self.setGeometry(500, 100, 800, 700)
        self.setFixedSize(800, 700)
        self.setWindowIcon(QIcon("Weather_Application\weather_app_icon.jpg"))
        self.setStyleSheet("background-color: #ffffff;")
        self.setWindowTitle("Weather Application")
        self.city_label.setFixedSize(800,70)

        main_vertical_layout = QVBoxLayout()
        input_vertical_layout = QVBoxLayout()
        temperature_info_horizontal_layout = QHBoxLayout()
        description_horizontal_layout = QHBoxLayout()
        description_vertical_layout = QVBoxLayout()
        wind_info_horizontal_layout = QHBoxLayout()
        time_info_horizontal_layout = QHBoxLayout()


        #input layout style:
        input_vertical_layout.addWidget(self.city_label)
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_label.setStyleSheet("""font-size: 40px;
                                       font-style: italic;
                                       color: #303030;
                                       background-color: #1da2d0;""")

        input_vertical_layout.addWidget(self.city_text_input)
        self.city_text_input.setAlignment(Qt.AlignCenter)
        self.city_text_input.setStyleSheet("""font-size: 30px;
                                           color: #303030;
                                           background-color: #b3b3b3;""")

        input_vertical_layout.addWidget(self.get_weather_button)
        self.get_weather_button.setStyleSheet("""font-family: calibri; 
                                              font-size: 30px; 
                                              font-weight: bold;
                                              background-color: #1da2d0;
                                              color: #303030;
                                              """)
        
        input_vertical_layout.addWidget(self.clear_button)
        self.clear_button.setStyleSheet("""font-family: calibri; 
                                              font-size: 30px; 
                                              font-weight: bold;
                                              background-color: #9d9999;
                                              color: #303030 ;
                                              """)

        main_vertical_layout.addLayout(input_vertical_layout)
        

        temperature_info_horizontal_layout.addWidget(self.temperature_label)
        self.temperature_label.setAlignment(Qt.AlignCenter)

        temperature_info_horizontal_layout.addWidget(self.feels_like_label)
        self.feels_like_label.setAlignment(Qt.AlignCenter)

        temperature_info_horizontal_layout.addWidget(self.humidity_label)
        self.humidity_label.setAlignment(Qt.AlignCenter)

        main_vertical_layout.addLayout(temperature_info_horizontal_layout)


        #description layout style:

        description_vertical_layout.addWidget(self.emoji_label)
        self.emoji_label.setAlignment(Qt.AlignCenter)

        description_vertical_layout.addWidget(self.description_label)
        self.description_label.setAlignment(Qt.AlignCenter)

        description_horizontal_layout.addWidget(self.blank_label1)
        description_horizontal_layout.addLayout(description_vertical_layout)
        description_horizontal_layout.addWidget(self.blank_label2)        

        main_vertical_layout.addLayout(description_horizontal_layout)

        #wind layout style:
        wind_info_horizontal_layout.addWidget(self.wind_speed_label)
        self.wind_speed_label.setAlignment(Qt.AlignCenter)
        self.wind_speed_label.setStyleSheet("font-size: 40px;")

        wind_info_horizontal_layout.addWidget(self.wind_direction_label)
        self.wind_direction_label.setAlignment(Qt.AlignCenter)
        self.wind_direction_label.setStyleSheet("font-size: 40px;")

        wind_info_horizontal_layout.addWidget(self.visibility_label)
        self.visibility_label.setAlignment(Qt.AlignCenter)
        self.visibility_label.setStyleSheet("font-size: 40px;")

        main_vertical_layout.addLayout(wind_info_horizontal_layout)

        # time Info layout style:
        time_info_horizontal_layout.addWidget(self.sun_rise_time_label)
        self.sun_rise_time_label.setAlignment(Qt.AlignCenter)

        time_info_horizontal_layout.addWidget(self.sun_set_time_label)
        self.sun_set_time_label.setAlignment(Qt.AlignCenter)

        time_info_horizontal_layout.addWidget(self.day_time_label)
        self.day_time_label.setAlignment(Qt.AlignCenter)

        main_vertical_layout.addLayout(time_info_horizontal_layout)

        self.setLayout(main_vertical_layout)

        self.get_weather_button.clicked.connect(self.get_weather_interaction)
        self.clear_button.clicked.connect(self.clear_button_interaction)


    def get_weather_interaction(self):
        
        api_key = "4f4acebbd8a9c8143bb703a3eeb792f8"
        city = self.city_text_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units={"metric"}"

        try:

            response = requests.get(url)
            response.raise_for_status()
            weather_data = response.json()


            if weather_data["cod"] == 200:
                self.display_weather(weather_data)

        except requests.exceptions.HTTPError as http_error:

            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("Not found:\nCity not found")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")

        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")

        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many Redirects:\nCheck the URL")
            
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")

        self.clear_button.setStyleSheet("""font-family: calibri; 
                                              font-size: 30px; 
                                              font-weight: bold;
                                              background-color: #cd5353;
                                              color: #303030;
                                              """)
                    
    def display_error(self, message:str):

        self.temperature_label.hide()
        self.feels_like_label.hide()
        self.humidity_label.hide()

        self.blank_label1.hide()
        self.emoji_label.hide()
        self.blank_label2.hide()

        self.wind_speed_label.hide()
        self.wind_direction_label.hide()
        self.visibility_label.hide()

        self.sun_rise_time_label.hide()
        self.sun_set_time_label.hide()
        self.day_time_label.hide()

        self.description_label.setStyleSheet("font-size: 45px; color: #303030")
        self.description_label.setText(f"{message}")
    


    def display_weather(self, data):

        # temperature layout items:
        temperature = data["main"]["temp"]
        feels_like_temperature = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        # description layout items:
        current_time = data["dt"]
        sunset_time = data["sys"]["sunset"]
        sunrise_time = data["sys"]["sunrise"]
        weather_description = data["weather"][0]["description"]
        weather_id = data["weather"][0]["id"]
        # wind info layout items:
        wind_speed = data["wind"]["speed"] * 3.6
        wind_direction = data["wind"]["deg"]
        visibility = data["visibility"] / 1000
        # time info layout items:
        sun_rise_time = data["sys"]["sunrise"]
        sun_set_time = data["sys"]["sunset"]

        sun_rise_time = datetime.datetime.fromtimestamp(sun_rise_time)
        sun_set_time = datetime.datetime.fromtimestamp(sun_set_time)
        day_time = sun_set_time - sun_rise_time

        day_time = str(day_time)
        
      #  self.temperatureText.setText("Temperature:")
        self.temperature_label.setText(f"Temperature:\n{temperature:.1f}°C")
        self.temperature_label.show()
        self.feels_like_label.setText(f"Feels Like:\n {feels_like_temperature:.1f}°C")
        self.feels_like_label.show()
        self.humidity_label.setText(f"Humidity:\n {humidity}%")
        self.humidity_label.show()

        self.blank_label1.show()
        self.emoji_label.setText(self.get_weather_emoji(weather_id, current_time, sunset_time, sunrise_time))
        self.emoji_label.show()
        self.description_label.setText(weather_description)
        self.blank_label2.show()

        self.wind_speed_label.setText(f"Wind Speed:\n {wind_speed:.2f}Km/h")
        self.wind_speed_label.show()
        self.wind_direction_label.setText(f"Wind Direction:\n {self.get_wind_direction(wind_direction)}")
        self.wind_direction_label.show()
        self.visibility_label.setText(f"Visibility:\n {visibility:.2f}Km")
        self.visibility_label.show()
        self.sun_rise_time_label.setText(f"Sun Rise Time:\n {sun_rise_time.strftime("%I:%M:%S %p")}")
        self.sun_rise_time_label.show()
        self.sun_set_time_label.setText(f"Sun Set Time:\n {sun_set_time.strftime("%I:%M:%S %p")}")
        self.sun_set_time_label.show()
        self.day_time_label.setText(f"Day Length:\n {day_time}")
        self.day_time_label.show()

        self.temperature_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")
        
        self.feels_like_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")
        
        self.humidity_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")
        
        self.emoji_label.setStyleSheet("font-size: 80px; font-family: segoe UI emoji;")
        self.description_label.setStyleSheet("""
                                             font-size: 40px;
                                             border: 3px;
                                             border-radius: 15px;
                                             background-color: #b3b3b3;
                                             """)
        

        self.wind_speed_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")
        
        self.wind_direction_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")

        self.visibility_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")
        

        self.sun_rise_time_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")

        self.sun_set_time_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")

        self.day_time_label.setStyleSheet("""
                                             font-size: 30px;
                                             color: #303030;
                                             background-color: #f2590d;
                                             border: 4px;
                                             border-radius: 20px;""")


    def get_weather_emoji(self, id, currentTime, sunsetTime, sunriseTime):

        if 200 <= id <= 232:
            return "⛈"
        elif 300 <= id <= 321:
            return "🌦"
        elif 500 <= id <= 531:
            return "🌧"
        elif 600 <= id <= 622:
            return "❄"
        elif 701 <= id <= 741:
            return "🌫"
        elif id == 762:
            return "🏘"
        elif id == 771:
            return "🌬"
        elif id == 781:
            return "🌪"
        elif id == 800:
            if sunriseTime <= currentTime < sunsetTime:
                return "☀"
            elif sunriseTime < currentTime >= sunsetTime:
                return "🌕"
        elif 801 <= id <= 804:
            return "☁"
        else:
            return ""
        

    def get_wind_direction(self, WindDirection):

       if 0 <= WindDirection <= 10 or 350 <= WindDirection <= 360:
           return "North"
       elif 10 < WindDirection <= 30:
           return "North\n by Northeast"
       elif 30 < WindDirection <= 50:
           return "Northeast"
       elif 50 < WindDirection <= 70:
           return "East\n by Northeast"
       elif 70 < WindDirection <= 100:
           return "East"
       elif 100 < WindDirection <= 120:
           return "East\n by Southeast"
       elif 120 < WindDirection <= 140:
           return "Southeast"
       elif 140 < WindDirection <= 160:
           return "South\n by Southeast"
       elif 160 < WindDirection <= 190:
           return "South"
       elif 190 < WindDirection <= 210:
           return "South\n by Southwest"
       elif 210 < WindDirection <= 230:
           return "southwest"
       elif 230 < WindDirection <= 250:
           return "West\n by Southwest"
       elif 250 < WindDirection <= 280:
           return "West"
       elif 280 < WindDirection <= 300:
           return "West\n by Northwest"
       elif 300 < WindDirection <= 320:
           return "Northwest"
       elif 320 < WindDirection <= 340:
           return "North\n by Northwest"
       
    def clear_button_interaction(self):
        
        self.temperature_label.hide()
        self.feels_like_label.hide()
        self.humidity_label.hide()

        self.emoji_label.hide()
        self.description_label.clear()

        self.wind_speed_label.hide()
        self.wind_direction_label.hide()
        self.visibility_label.hide()

        self.sun_rise_time_label.hide()
        self.sun_set_time_label.hide()
        self.day_time_label.hide()
        
        self.description_label.setStyleSheet("background-color: #ffffff;")

        self.clear_button.setStyleSheet("""font-family: calibri; 
                                              font-size: 30px; 
                                              font-weight: bold;
                                              background-color: #9d9999;
                                              color: #303030;
                                              """)

def main():
    app = QApplication(sys.argv)
    weather_application = WeatherApp()
    weather_application.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()