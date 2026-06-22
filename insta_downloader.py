import telebot
import yt_dlp
import os
import time
import threading

TOKEN = "8591696489:AAH0twpRMj7kS0lHVOafvlw9ou1rUB25m3I"
bot = telebot.TeleBot(TOKEN)

def download_and_send(message, url):
    try:
        bot.send_message(message.chat.id, "⏳ در حال دانلود...")

        filename = f"download_{message.chat.id}_{int(time.time())}.%(ext)s"

        ydl_opts = {
            'outtmpl': filename,
            'retries': 10,
            'fragment_retries': 10,
            'quiet': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)

        with open(file_path, 'rb') as file:
            # تشخیص نوع فایل
            if file_path.endswith(('.mp4', '.mkv', '.webm')):
                bot.send_video(message.chat.id, file)
            else:
                bot.send_document(message.chat.id, file)

        os.remove(file_path)

    except Exception as e:
        bot.send_message(message.chat.id, f"خطا:\n{e}")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام 😎 لینک اینستاگرام رو بفرست")

@bot.message_handler(func=lambda message: True)
def handle(message):
    url = message.text

    # اجرای دانلود در thread جدا تا ربات هنگ نکنه
    thread = threading.Thread(
        target=download_and_send,
        args=(message, url)
    )
    thread.start()

print("Bot Started...")
bot.infinity_polling()