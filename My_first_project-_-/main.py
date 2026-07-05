import math
import time
import random
import os
import datetime
import pygame
import threading
import requests
import sys
#import PyQt5
#from PyQt5.QtWidgets import QApplication

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QLineEdit
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt
from time import sleep

base_url = "https://www.gismeteo.by/"

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AWether")
        self.setGeometry(300, 300, 700, 700)
        self.setWindowIcon(QIcon("Без имени.png"))
        self.label = QLabel(f"{(res - 273):.0f}°C {icon1}", self)
        self.label.setFont(QFont("Arial", 20))
        self.label.setGeometry(0, 100, 700, 100)
        self.label.setStyleSheet(
            "font-weight: bold;"
        )
        self.label.setAlignment(Qt.AlignHCenter)

        self.button = QPushButton("Search", self)
        self.lineEdit = QLineEdit(self)
        self.initUI()

    def initUI(self):
        self.lineEdit.setGeometry(200, 0, 300, 50)
        self.button.setGeometry(300, 50, 100, 50)
        self.button.setStyleSheet("font-size: 25px;")
        self.lineEdit.setStyleSheet("font-size: 25px;")
        self.lineEdit.setPlaceholderText("Enter the name of city: ")
        self.button.clicked.connect(self.on_click)

    def on_click(self):
        city = self.lineEdit.text()
        res = get_wether_info(api_key, city)
        icon = get_wether_icon(api_key, city)
        self.label.setText(f"{(res - 273):.0f}°C {icon}")

def get_wether_info(api_key, city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(url)
    if (response.status_code == 200):
        weather_data = response.json()
        return weather_data["main"]["temp"]
    else:
        print("Error")

def get_wether_icon(api_key, city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(url)
    if (response.status_code == 200):
        weather_data = response.json()
        icon = weather_data["weather"][0]["icon"]
        if(icon == "01d"):
            return "\U0001F31E"
        if (icon == "02d"):
            return "⛅️"
        if (icon == "03d"):
            return "☁️"
        if (icon == "04d"):
            return "☁️"
        if (icon == "09d"):
            return "🌧"
        if (icon == "11d"):
            return "🌩"
        if (icon == "10d"):
            return "🌦"
        if (icon == "13d"):
            return "🌨"
        if (icon == "50d"):
            return "\U0001F32B"
    else:
        print("Error")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


api_key = "1a40d878cb22dbe5315c680550ee9ad7"
city = "Mazyr"
res = get_wether_info(api_key, city)
icon1 = get_wether_icon(api_key, city)
if __name__ == '__main__':
    main()

