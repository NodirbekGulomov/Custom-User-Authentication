**Vazifa: Foydalanuvchilarni boshqarish tizimi (Custom User Authentication)**

Siz Django loyihasida standart `User` modelidan foydalanmasdan, `AbstractUser` dan meros oluvchi **Custom User** modelini yaratasiz. Loyihada foydalanuvchilar ro'yxatdan o'tishi, tizimga kirishi, chiqishi hamda o'z profilini boshqarishi kerak.

Custom User modelida quyidagi maydonlar bo'lishi shart.

| Maydon | Turi | Talab |
| ----- | ----- | ----- |
| username | CharField | Unikal |
| email | EmailField | Unikal |
| first\_name | CharField | Majburiy |
| last\_name | CharField | Majburiy |
| phone\_number | CharField | Majburiy |
| birth\_date | DateField | Majburiy |
| profile\_image | ImageField | Ixtiyoriy |
| bio | TextField | Ixtiyoriy |

**1\. Bosh sahifa**

* Oddiy bosh sahifa yarating.  
* Agar foydalanuvchi tizimga kirmagan bo'lsa, "Ro'yxatdan o'tish" va "Kirish" havolalari ko'rinsin.  
* Agar foydalanuvchi tizimga kirgan bo'lsa, "Profil" va "Chiqish" havolalari ko'rinsin.

---

**2\. Ro'yxatdan o'tish**

Foydalanuvchi quyidagi ma'lumotlarni kiritishi kerak:

* Username  
* Email  
* Ism  
* Familiya  
* Telefon raqami  
* Tug'ilgan sana  
* Profil rasmi (ixtiyoriy)  
* Bio (ixtiyoriy)  
* Parol  
* Parolni tasdiqlash

Quyidagi validatsiyalarni bajaring:

* Barcha majburiy maydonlar to'ldirilgan bo'lishi kerak.  
* Username unikal bo'lishi kerak.  
* Email unikal bo'lishi kerak.  
* Parol kamida 8 ta belgidan iborat bo'lishi kerak.  
* Parol va tasdiqlash paroli bir xil bo'lishi kerak.

Ro'yxatdan o'tish muvaffaqiyatli tugasa foydalanuvchini Login sahifasiga yo'naltiring.

---

**3\. Tizimga kirish**

Foydalanuvchi quyidagi ma'lumotlarni kiritadi:

* Username  
* Parol

Quyidagi holatlar tekshirilsin:

* Username mavjud bo'lmasa xatolik chiqsin.  
* Parol noto'g'ri bo'lsa xatolik chiqsin.  
* Login muvaffaqiyatli bo'lsa Bosh sahifaga yo'naltirilsin.

---

**4\. Profil sahifasi**

Profil sahifasida quyidagi ma'lumotlar ko'rsatilsin:

* Profil rasmi  
* Username  
* Email  
* Ism  
* Familiya  
* Telefon raqami  
* Tug'ilgan sana  
* Bio

Qo'shimcha talablar:

* Ushbu sahifaga faqat login qilgan foydalanuvchi kira oladi.  
* Har bir foydalanuvchi faqat o'z profilini ko'radi.

---

**5\. Profilni tahrirlash**

Foydalanuvchi quyidagi maydonlarni o'zgartira olishi kerak:

* Email  
* Ism  
* Familiya  
* Telefon raqami  
* Tug'ilgan sana  
* Profil rasmi  
* Bio

Username o'zgartirilmasin.

Validatsiyalar:

* Email boshqa foydalanuvchi tomonidan ishlatilmagan bo'lishi kerak.  
* Barcha majburiy maydonlar bo'sh qoldirilmasligi kerak.

Saqlash muvaffaqiyatli tugasa foydalanuvchi Profil sahifasiga qaytarilsin.

---

**6\. Tizimdan chiqish**

* "Chiqish" tugmasi bosilganda foydalanuvchi tizimdan chiqsin.  
* Chiqgandan so'ng Bosh sahifaga yo'naltirilsin.  
* Chiqgandan keyin Profil sahifasiga kirishga urinsa Login sahifasiga yo'naltirilsin.

---

**7\. Umumiy talablar**

* `AbstractUser` dan foydalanib Custom User model yarating.  
* `AUTH_USER_MODEL` sozlamasini to'g'ri o'rnating.

