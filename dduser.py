import requests
import random
import string
import tkinter as tk

proxies = [
    'http://103.152.213.58:8080',
    'http://103.152.213.59:8080',
    'http://103.152.213.60:8080',
    'http://103.152.213.61:8080',
    'http://103.152.213.62:8080',
    'http://103.152.213.63:8080',
    'http://103.152.213.64:8080',
    'http://103.152.213.65:8080',
    'http://103.152.213.66:8080',
    'http://103.152.213.67:8080',
    'http://103.152.213.68:8080',
    'http://103.152.213.69:8080',
    'http://103.152.213.70:8080',
    'http://103.152.213.71:8080',
    'http://103.152.213.72:8080',
    'http://103.152.213.73:8080',
    'http://103.152.213.74:8080',
    'http://103.152.213.75:8080',
    'http://103.152.213.76:8080',
    'http://103.152.213.77:8080',
    'http://103.152.213.78:8080',
    'http://103.152.213.79:8080',
    'http://103.152.213.80:8080',
    'http://103.152.213.81:8080',
    'http://103.152.213.82:8080',
    'http://103.152.213.83:8080',
    'http://103.152.213.84:8080',
    'http://103.152.213.85:8080',
    'http://103.152.213.86:8080',
    'http://103.152.213.87:8080',
]

def generate_username():
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for _ in range(4))

def check_username(platform, username, proxy):
    if platform == 'تيك توك':
        url = f'https://www.tiktok.com/@{username}'
    elif platform == 'يوتيوب':
        url = f'https://www.youtube.com/@{username}'
    elif platform == 'سناب شات':
        url = f'https://www.snapchat.com/add/{username}'
    elif platform == 'تويتر':
        url = f'https://twitter.com/{username}'
    elif platform == 'انستا':
        url = f'https://www.instagram.com/{username}/'
    else:
        return False
    
    proxy_rd = {
        'http': proxy,
        'https': proxy,
    }
    
    try:
        response = requests.get(url, proxies=proxy_rd, timeout=5)
        return response.status_code == 404
    except:
        return False

def start_search():
    platform = platform_var.get()
    num_usernames = int(num_usernames_entry.get())

    result_text.delete(1.0, tk.END)
    for _ in range(num_usernames):
        username = generate_username()
        proxy = random.choice(proxies)
        if check_username(platform, username, proxy):
            result_text.insert(tk.END, f'{platform}: @{username}\n')

root = tk.Tk()
root.title('صيد يوزرات')

tk.Label(root, text='اختر المنصة:').pack()
platform_var = tk.StringVar(root)
platform_var.set('تيك توك')
platform_option = tk.OptionMenu(root, platform_var, 'تيك توك', 'يوتيوب', 'سناب شات', 'تويتر', 'انستا')
platform_option.pack()

tk.Label(root, text='أدخل عدد اليوزرات:').pack()
num_usernames_entry = tk.Entry(root)
num_usernames_entry.pack()

tk.Button(root, text='ابدأ البحث', command=start_search).pack()

result_text = tk.Text(root, height=10, width=40)
result_text.pack()

root.mainloop()
