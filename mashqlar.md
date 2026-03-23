# 📝 AMALIY MASHQLAR
## Telegram Bot - Ob-havo Boti
### Muallif: Rasul Israilov 
#### obu-havo telgram botini yasash 

---

## BOSHLANG'ICH DARAJA

### Mashq 1: Echo Bot ✅
**Maqsad:** Foydalanuvchi yozgan xabarni qaytarish

**Topshiriq:**
Bot foydalanuvchi yozgan har qanday xabarni "Siz yozdingiz: ..." formatida qaytarsin.

**Kod namunasi:**
```python
@dp.message()
async def echo_handler(message):
    await message.answer(f"Siz yozdingiz: {message.text}")
```

**Test:**
- Har xil xabarlar yuboring
- Emoji yuborish
- Uzun matn yuborish

---

### Mashq 2: Salomlashish ⭐
**Maqsad:** Vaqtga qarab salomlashish

**Topshiriq:**
Bot kunning vaqtiga qarab turli xil salom bersin:
- 05:00-12:00: "Xayrli tong! ☀️"
- 12:00-18:00: "Xayrli kun! 🌤"
- 18:00-22:00: "Xayrli kech! 🌙"
- 22:00-05:00: "Xayrli tun! 🌃"

**Ko'rsatma:**
```python
from datetime import datetime

soat = datetime.now().hour
if soat < 12:
    salom = "Xayrli tong!"
# davom ettiring...
```

---

### Mashq 3: Kalkulyator 🧮
**Maqsad:** Oddiy hisoblash

**Topshiriq:**
`/calc 5 + 3` formatida hisoblashlar bajaring

**Qo'llab-quvvatlanadigan amallar:**
- Qo'shish: `/calc 5 + 3`
- Ayirish: `/calc 10 - 4`
- Ko'paytirish: `/calc 6 * 7`
- Bo'lish: `/calc 20 / 4`

**Diqqat:** `eval()` xavfli bo'lishi mumkin, faqat raqamlarni tekshiring!

---

## O'RTA DARAJA

### Mashq 4: Inline Klaviatura 🎛
**Maqsad:** Tugmalar yaratish

**Topshiriq:**
`/cities` buyrug'i O'zbekiston shaharlarini tugmalar ko'rinishida ko'rsatsin.

**Kod namunasi:**
```python
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Toshkent", callback_data="city_tashkent")],
    [InlineKeyboardButton(text="Samarqand", callback_data="city_samarqand")],
    [InlineKeyboardButton(text="Buxoro", callback_data="city_bukhara")],
])

await message.answer("Shaharni tanlang:", reply_markup=keyboard)
```

**Qo'shimcha:**
Tugma bosilganda shu shahar ob-havosini ko'rsating.

---

### Mashq 5: Reply Klaviatura 🎹
**Maqsad:** Doimiy tugmalar yaratish

**Topshiriq:**
Bot ishga tushganda quyidagi tugmalar paydo bo'lsin:
- "🌤 Ob-havo"
- "📍 Joylashuv yuborish"
- "ℹ️ Yordam"

**Kod namunasi:**
```python
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🌤 Ob-havo")],
        [KeyboardButton(text="📍 Joylashuv yuborish", request_location=True)],
        [KeyboardButton(text="ℹ️ Yordam")],
    ],
    resize_keyboard=True
)

await message.answer("Tugmani tanlang:", reply_markup=keyboard)
```

---

### Mashq 6: Joylashuv Bo'yicha Ob-havo 📍
**Maqsad:** GPS koordinatalar orqali ob-havo

**Topshiriq:**
Foydalanuvchi joylashuvini yuborganda, shu nuqtadagi ob-havoni ko'rsating.

**Maslahat:**
OpenWeatherMap API `lat` va `lon` parametrlarini qabul qiladi:
```python
params = {
    'lat': message.location.latitude,
    'lon': message.location.longitude,
    'appid': API_KEY,
    'units': 'metric',
    'lang': 'uz'
}
```

---

## YUQORI DARAJA

### Mashq 7: Haftalik Prognoz 📅
**Maqsad:** Bir necha kunlik prognoz

**Topshiriq:**
`/forecast shahar` buyrug'i 5 kunlik ob-havo prognozini ko'rsatsin.

**API:**
OpenWeatherMap'ning forecast endpoint'ini ishlating:
```
https://api.openweathermap.org/data/2.5/forecast
```

**Format:**
```
📅 Haftalik prognoz: Toshkent

17-fevral: ☀️ 15°C
18-fevral: 🌤 12°C
19-fevral: ☁️ 10°C
20-fevral: 🌧 8°C
21-fevral: ⛅ 11°C
```

---

### Mashq 8: Ma'lumotlar Bazasi 💾
**Maqsad:** Foydalanuvchilarni eslab qolish

**Topshiriq:**
SQLite yoki JSON faylda saqlang:
- Foydalanuvchi ID
- Sevimli shahri
- So'rovlar soni
- Oxirgi so'rov vaqti

**Kod namunasi (JSON):**
```python
import json

def save_user(user_id, city):
    with open('users.json', 'r+') as f:
        data = json.load(f)
        data[str(user_id)] = {
            'city': city,
            'count': data.get(str(user_id), {}).get('count', 0) + 1
        }
        f.seek(0)
        json.dump(data, f, indent=2)
```

---

### Mashq 9: Admin Panel 👨‍💼
**Maqsad:** Botni boshqarish

**Topshiriq:**
Admin uchun maxsus buyruqlar:
- `/stats` - Foydalanuvchilar statistikasi
- `/broadcast xabar` - Barcha foydalanuvchilarga xabar yuborish
- `/users` - Foydalanuvchilar ro'yxati

**Xavfsizlik:**
Faqat admin ID'ga ruxsat bering:
```python
ADMIN_ID = 123456789  # Sizning Telegram ID'ingiz

@dp.message(Command("stats"))
async def cmd_stats(message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Bu buyruq faqat admin uchun!")
        return
    
    # Statistika ko'rsatish
    ...
```

---

### Mashq 10: Ko'p Tilni Qo'llab-quvvatlash 🌐
**Maqsad:** Tilni tanlash imkoniyati

**Topshiriq:**
Bot o'zbek, rus va ingliz tillarida ishlashi kerak.

**Til tanlash:**
```python
languages = {
    'uz': {
        'start': 'Assalomu alaykum!',
        'weather': 'Ob-havo',
        'choose_lang': 'Tilni tanlang'
    },
    'ru': {
        'start': 'Здравствуйте!',
        'weather': 'Погода',
        'choose_lang': 'Выберите язык'
    },
    'en': {
        'start': 'Hello!',
        'weather': 'Weather',
        'choose_lang': 'Choose language'
    }
}
```

**Inline tugmalar:**
```python
keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🇺🇿 O'zbek", callback_data="lang_uz")],
    [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")],
    [InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")],
])
```

---

## BONUS MASHQLAR 🎁

### Bonus 1: Valyuta Kursi 💰
**API:** https://api.exchangerate-api.com/v4/latest/USD

```python
async def get_currency_rate(from_currency, to_currency):
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
    response = requests.get(url)
    data = response.json()
    rate = data['rates'][to_currency]
    return rate
```

---

### Bonus 2: Tasodifiy Hazil 😂
**API:** https://official-joke-api.appspot.com/random_joke

```python
@dp.message(Command("joke"))
async def cmd_joke(message):
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    joke = response.json()
    
    await message.answer(
        f"😂 {joke['setup']}\n\n"
        f"💡 {joke['punchline']}"
    )
```

---

### Bonus 3: Qr Code Generator 📱
**Kutubxona:** qrcode

```python
import qrcode
from io import BytesIO

@dp.message(Command("qr"))
async def generate_qr(message):
    text = message.text.split(maxsplit=1)[1]
    
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(text)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    bio = BytesIO()
    img.save(bio, 'PNG')
    bio.seek(0)
    
    await message.answer_photo(bio)
```

---

## 📊 BAHOLASH JADVALI

| Mashq | Ball | Qiyinlik |
|-------|------|----------|
| 1-3 | 10 ball | Boshlang'ich |
| 4-6 | 20 ball | O'rta |
| 7-10 | 30 ball | Yuqori |
| Bonus | 10 ball | Qo'shimcha |

**Jami:** 100 ball

---

## 💡 MASLAHATLAR

1. **Xatolarni boshqaring:** Har doim try-except ishlating
2. **Kodingizni izohlab yozing:** Boshqalar tushunishi uchun
3. **Test qiling:** Turli holatlarni sinab ko'ring
4. **Hujjatlarni o'qing:** Aiogram va API dokumentatsiyalari
5. **Yordam so'rang:** Tushunmagan joylaringizni so'rang

---

## 🎯 MUVAFFAQIYAT MEZONLARI

**✅ Bajarilgan deb hisoblanadi agar:**
- Kod ishlaydi (xatosiz)
- Talablar bajarilgan
- Kod tozaligi va o'qilishi yaxshi
- Xatolar boshqariladi
- Foydalanuvchi uchun qulay

---


