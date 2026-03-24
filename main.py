import requests
import random
import telebot
from bs4 import BeautifulSoup as b

URL = "https://www.anekdot.ru/last/good/"
API_KEY = "8659949915:AAFz1Kwkc-CZiJdwOYY0OaN7SBRRInxTCc4"
def parser(url):
    r = requests.get(url)
    soup = b(r.text, "html.parser")
    jokes = soup.find_all("div", class_= "text")
    return [c.text for c in jokes]

lists_of_jokes = parser(URL)
random.shuffle(lists_of_jokes)

bot = telebot.TeleBot(API_KEY)
@bot.message_handler(commands=["Go"])

def hello(message):
    bot.send_message(message.chat.id, "Hello! If you want to read a new joke, press any number: ")
@bot.message_handler(content_types=["text"])
def jokes(message):
    if message.text.lower() in "123456789":
        bot.send_message(message.chat.id, lists_of_jokes[0])
        del lists_of_jokes[0]
    else:
        bot.send_message(message.chat.id, "Press any number: ")

bot.polling()