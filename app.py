import telebot
import yt_dlp
import os

# BU YERGA TOKENINGIZNI YOZING
TOKEN = '8488044755:AAFs_YlxUWOr2ognWvhR4rB7J68MGUK4zr0'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! YouTube video linkini yuboring, men uni yuklab beraman. 🚀")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    if "youtube.com" in url or "youtu.be" in url:
        msg = bot.reply_to(message, "Video tayyorlanmoqda, kuting...")
        
        # Yuklash sozlamalari
        file_path = f"{message.chat.id}.mp4"
        ydl_opts = {
            'format': 'best[ext=mp4]/best',
            'outtmpl': file_path,
            'quiet': True
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            # Videoni yuborish
            with open(file_path, 'rb') as video:
                bot.send_video(message.chat.id, video, caption="Tayyor! ✅")
            
            # Faylni o'chirish (serverda joy band qilmaslik uchun)
            os.remove(file_path)
            bot.delete_message(message.chat.id, msg.message_id)

        except Exception as e:
            bot.edit_message_text(f"Xatolik yuz berdi: {str(e)}", message.chat.id, msg.message_id)
            if os.path.exists(file_path):
                os.remove(file_path)
    else:
        bot.reply_to(message, "Iltimos, faqat YouTube linkini yuboring!")

if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling()
