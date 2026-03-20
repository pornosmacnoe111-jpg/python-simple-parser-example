import requests
from bs4 import BeautifulSoup
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
TOKEN = "Paste ur token here"
B = Bot(token=TOKEN)
D = Dispatcher(B)
def F():
    URL_b = "https://quotes.toscrape.com/"
    R = requests.get(URL_b)
    S = BeautifulSoup(R.text, "html.parser")
    Q = S.find_all("div", class_="quote")
    L = []
    for i in Q[:5]:
        T = i.find("span", class_="text").text
        A = i.find("small", class_="author").text
        L.append(f"{T}\n— {A}")
    return L
@D.message_handler(commands=["start"])
async def S1(m: types.Message):
    await m.answer("Commands:\n/parse")
@D.message_handler(commands=["parse"])
async def S2(m: types.Message):
    await m.answer("Collecting data...")
    L = F()
    for i in L:
        await m.answer(i)
if __name__ == "__main__":
    executor.start_polling(D)