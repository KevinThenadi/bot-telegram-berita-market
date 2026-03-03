import os
import time
import schedule
import asyncio
import telegram
import requests
import random
from dotenv import load_dotenv
from scraper import get_market_news
from analyzer import analyze_and_summarize

# ================= KONFIGURASI =================
load_dotenv()
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
MY_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
PEXELS_API_KEY = os.getenv('PEXELS_API_KEY')

if not BOT_TOKEN or not MY_CHAT_ID:
    print("❌ ERROR: Token Telegram atau ID Chat tidak ditemukan! Cek file .env kamu.")
# ===============================================

# ================= KOLEKSI GAMBAR =================
def get_dynamic_image(query):
    try:
        headers = {
            "Authorization": PEXELS_API_KEY
        }
        #kita minta 15 gambar, lalu pilih 1 secara acak agar variatif
        params = {
            "query": query,
            "per_page": 15,
            "orientation": "landscape",
            "size":"medium"
        }

        response = requests.get("https://api.pexels.com/v1/search", headers=headers, params=params)

        if response.status_code == 200:
            data = response.json()
            if data['photos']:
                random_photo = random.choice(data['photos'])
                return random_photo['src']['large'] #ambil gambar HD
    except Exception as e:
        print(f"❌ ERROR: Gagal mendapatkan gambar: {e}")
    return "https://images.pexels.com/photos/730547/pexels-photo-730547.jpeg?auto=compress&cs=tinysrgb&w=800"


async def send_telegram_alert(sentiment, summary_text, market_type):
    bot = telegram.Bot(token=BOT_TOKEN)

    #kata kunci untuk mendapatkan gambar
    search_query = ""

    #cek market, lalu sentimen
    if market_type == "SAHAM":
        if sentiment == "PANIC":
            search_query = "stock market crash red crisis"
        elif sentiment == "GREED":
            search_query = "stock market bull run success money"
        else:
            search_query = "business meeting financial analysis"
            
    elif market_type == "CRYPTO":
        if sentiment == "PANIC":
            search_query = "bitcoin crash crypto red down"
        elif sentiment == "GREED":
            search_query = "bitcoin rocket crypto moon gold"
        else:
            search_query = "blockchain technology ethereum"

    # minta gambar dari pexel berdasarkan kata kunci
    image_url = get_dynamic_image(search_query)


    #ikon khusu untuk sentimen judul
    sentiment_icon = "🚨" if sentiment == "PANIC" else "🤑" if sentiment == "GREED" else "⚖️"
    icon = "📈" if market_type == "SAHAM" else "🪙"

    # 2. Auto-Cut Teks agar aman dari limit Telegram
    if len(summary_text) > 800:
        summary_text = summary_text[:800] + "... (baca selengkapnya di market)"

    # 3. Format Pesan
    message = f"{sentiment_icon} <b>{icon} UPDATE {market_type}: {sentiment}</b> {sentiment_icon}\n\n"
    message += f"📰 <b>Ringkasan Berita Terkini:</b>\n{summary_text}\n\n"
    message += f"🤖 <i>Dirangkum oleh AI Paberma</i>"


    try:
        # Kirim foto URL secara langsung (Telegram sangat menyukai ini)
        await bot.send_photo(
            chat_id=MY_CHAT_ID, 
            photo=image_url, 
            caption=message, 
            parse_mode="HTML"
        )
        print(f"   ✅ Pesan Bergambar {market_type} ({sentiment}) berhasil dikirim ke Telegram!")
    except Exception as e:
        print(f"   ❌ Gagal kirim gambar {market_type} ({e}). Mencoba kirim teks...")
        try:
            await bot.send_message(chat_id=MY_CHAT_ID, text=message, parse_mode="HTML")
            print(f"   ✅ Pesan Teks Cadangan ({sentiment}) berhasil dikirim!")
        except Exception as ex:
            print(f"   ❌ Gagal total mengirim pesan: {ex}")

#membersihkan memori
def clear_history():
    print(f"\n 🧹[{time.strftime('%H:%M:%S')}] Membersihkan memori berita untuk hari yang baru...")
    #membuka file dengan mode 'w' akan otomatis mengosongkan lalu menulis ulang isinya
    open("news_history.txt", "w").close()
    print("    ✅ Memori Berita berhasil dihapus!") 


def job():
    print(f"\n🔍 [{time.strftime('%H:%M:%S')}] Paberma mencari update berita...")
    
    news_list = get_market_news()
    
    if not news_list:
        print("    ⚠️ Belum ada berita baru yang bisa diambil.")
        return

    # filter berita
    saham_sources = ['CNBC Indonesia', 'CNN Indonesia', 'Sindonews Ekbis']
    crypto_sources = ['CoinTelegraph', 'CryptoPotato', 'CoinDesk']

    saham_news = [news for news in news_list if news['source'] in saham_sources]
    crypto_news = [news for news in news_list if news['source'] in crypto_sources]

    #proses mengirim berita saham
    if saham_news:
        print("\n    📰 Memproses rangkuman SAHAM...")
        sentiment_saham, summary_saham = analyze_and_summarize(saham_news)
        asyncio.run(send_telegram_alert(sentiment_saham, summary_saham, "SAHAM"))

    #proses mengirim berita crypto
    if crypto_news:
        print("\n 🪙 Memproses rangkuman CRYPTO...")
        sentiment_crypto, summary_crypto = analyze_and_summarize(crypto_news)
        asyncio.run(send_telegram_alert(sentiment_crypto, summary_crypto, "CRYPTO"))
    

# ================= MAIN PROGRAM =================
schedule.every(15).minutes.do(job)

print("🤖 PABERMA BOT (Mode Stabil) SIAP BERJALAN...")
print("Tekan Ctrl+C untuk berhenti.\n")

job()

while True:
    schedule.run_pending()
    time.sleep(1)