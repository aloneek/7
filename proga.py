import requests, holidayapi
import tkinter as tk
from PIL import Image, ImageTk
import io


key = 'a18fa2f9-78d5-4760-bb17-15210aeb32d0'
hapi = holidayapi.v1(key)

while True:
    try:
        day, month = map(int, input("Введите день и месяц, чтобы узнать, какие в нем праздники ").split())
        break
    except ValueError:
        print("Вы неправильно ввели дату, попробуйте еще!" \
        "")

holidays = hapi.holidays({
  'country': 'RU',
  'year': '2025',
  'language' : 'ru',
  'public' : '0',
  'month': f'{month}',
  'day': f'{day}'
  
})

if holidays['holidays']: 
    print(f'Праздник: {holidays['holidays'][0]['name']}')
    print(f'Дата: {holidays['holidays'][0]['date']}')
    print(f'День недели: {holidays['holidays'][0]['weekday']['date']['name']}')
else: 
    print('Не найдены праздники в этот день')


# for i in range(len(holidays['holidays'])):
#     print(holidays['holidays'][i]['name'])

state_code = ''
country_code = 'Russia'
limit = '1' 
API_key = '27905ddd05664fa624b92c5ce8664d7c'

def weather(city_name):
    response = requests.get(f"http://api.openweathermap.org/geo/1.0/direct?q={city_name},{state_code},{country_code}&limit={limit}&appid={API_key}")
    data = response.json()
    response2 = requests.get(f"https://api.openweathermap.org/data/2.5/weather?lat={data[0]['lat']}&lon={data[0]['lon']}&appid={API_key}&lang=ru&units=metric")
    data2 = response2.json()

    print(f'Город: {city_name}')
    print(f'Облачность: {data2['weather'][0]['description']}')
    print(f'Температура: {data2['main']['temp']} °C')
    print(f'Влажность: {data2['main']['humidity']} %')
    print(f'Давление: {data2['main']['pressure']} гПа')

weather('уфа')


# ========== ДОП. ЗАДАНИЕ: генератор картинок ==========
 
imgs = []
idx = [0]
 
def load():
    resp = requests.get('https://nekos.best/api/v2/neko?amount=10')
    data = resp.json()
    for item in data['results']:
        imgs.append(item['url'])
 
def next_img():
    url = imgs[idx[0]]
    resp = requests.get(url)
    img = Image.open(io.BytesIO(resp.content)).resize((400, 400))
    photo = ImageTk.PhotoImage(img)
    lbl.config(image=photo)
    lbl.image = photo
    idx[0] = (idx[0] + 1) % len(imgs)
 
load()
 
root = tk.Tk()
root.title('Картинки')
root.geometry('450x480')
 
lbl = tk.Label(root)
lbl.pack(pady=10)
 
tk.Button(root, text='Следующая', command=next_img, font='arial 14').pack()
 
next_img()
root.mainloop()