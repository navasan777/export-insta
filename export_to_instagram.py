import instaloader
import pandas as pd

# ساخت شیء instaloader
L = instaloader.Instaloader()

def get_instagram_info(username):
    try:
        profile = instaloader.Profile.from_username(L.context, username)
        
        data = {
            "یوزر": profile.username,
            "آیدی عددی": profile.userid,
            "نام کامل": profile.full_name,
            "بیو": profile.biography,
            "وبسایت": profile.external_url,
            "تعداد فالوور": profile.followers,
            "تعداد فالوینگ": profile.followees,
            "ملاحظات": ""  # خالی میذاریم برای دستی نوشتن
        }
        return data
    except Exception as e:
        print(f"⚠️ خطا برای {username}: {e}")
        return None

# 📌 اینجا هر چند تا یوزرنیم که خواستی بذار (۱۰ تا یا بیشتر)
usernames = [
    "cristiano",
    "instagram",
    "leomessi",
    "nasa",
    "natgeo",
    "nike",
    "fcbarcelona",
    "realmadrid",
    "google",
    "billieeilish"
]

# گرفتن اطلاعات
all_data = []
for user in usernames:
    info = get_instagram_info(user)
    if info:
        all_data.append(info)

# ذخیره در اکسل
df = pd.DataFrame(all_data)
df.index += 1  # ردیف‌ها از 1 شروع بشن
df.to_excel("instagram_data.xlsx", index_label="ردیف", engine="openpyxl")

print("✅ فایل instagram_data.xlsx ساخته شد (۱۰ یوزرنیم ذخیره شد)")
