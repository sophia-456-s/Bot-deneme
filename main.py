from telethon import TelegramClient, events, Button

# --- BİLGİLERİN ---
api_id = 30242619
api_hash = '8Be951e01e9638cb9373e5a9072f322c'
bot_token = '8790782456:AAE42k1Ap3Y2q0ECo9cCNx7PeWbKvSYedAc'

client = TelegramClient('bot_oturumu', api_id, api_hash).start(bot_token=bot_token)

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    # Ana karşılama mesajı
    mesaj = (
        "🚀 **Sosyal medya hesabını büyütmek için şu adımları yap!**\n\n"
        "Aşağıdaki hesapları takip ederek bana destek olabilir ve "
        "ayrıcalıklara erişebilirsin. 👇"
    )
    
    # Butonlar
    butonlar = [
        [Button.url("📱 1. ADIM: TikTok Hesabım", "https://www.tiktok.com/@_sophia.hizmet")],
        [Button.url("📸 2. ADIM: Instagram Hesabım", "https://www.instagram.com/_sophia.hizmett")],
        [Button.inline("✅ TAKİP ETTİM", b"kontrol")]
    ]
    
    await event.respond(mesaj, buttons=butonlar)

@client.on(events.CallbackQuery(data=b"kontrol"))
async def callback(event):
    # Onay ve Kanala yönlendirme
    await event.edit(
        "✅ **Harika! Tüm adımları başarıyla tamamladın.**\n\n"
        "İşte senin için hazırladığımız kanalımız aşağıdadır:",
        buttons=[
            [Button.url("🚀 KANALA GİRİŞ YAP", "https://t.me/sophiayonlendirme")]
        ]
    )

print("Bot Koyeb üzerinde çalışmaya hazır...")
client.run_until_disconnected()
