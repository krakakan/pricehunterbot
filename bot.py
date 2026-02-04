import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import requests
from bs4 import BeautifulSoup

bot = telebot.TeleBot("8451655090:AAE4jFi9LoZieRjCGnfyUEBiq6yTXQwsME8")  # Получи у @BotFather

@bot.message_handler(commands=['start'])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton("💰 Проверить цены OLX")
    markup.add(btn1)
    bot.send_message(message.chat.id, "Привет! Выбери действие:", reply_markup=markup)

@bot.message_handler(text="💰 Проверить цены OLX")
def olx_prices(message):
    url = "https://www.olx.ua/uk/avtomobilia/legkovye/?search%5Bfilter_float_price%3Ato%5D=10000"
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, 'html.parser')
    prices = soup.find_all('span', {'data-aut-id': 'value_price'})[:5]
    result = "\n".join([p.text for p in prices])
    bot.send_message(message.chat.id, f"Топ-5 цен:\n{result}")

bot.polling()
