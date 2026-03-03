import feedparser
import os

#nama file memori
HISTORY_FILE = "news_history.txt"

#Fungsi untuk membaca ingatan bot
def load_history():
    if not os.path.exists(HISTORY_FILE):
        return set()

    with open(HISTORY_FILE, "r") as file:
        return set(file.read().splitlines())
    
#Fungsi untuk menambah ingatan baru
def save_to_history(url):
    with open(HISTORY_FILE, "a") as f:
        f.write(url + "\n")

def get_market_news():
    print("🔄️ Mengambil berita dari jalur resmi (RSS)... ")

    #Sumber berita 
    rss_feeds = {

        #Saham / ekonomi (Lokal)
        'CNBC Indonesia': 'https://www.cnbcindonesia.com/market/rss',
        'CNN Indonesia': 'https://www.cnnindonesia.com/ekonomi/rss',
        'Sindonews Ekbis': 'https://ekbis.sindonews.com/rss',

        #Crypto (global)
        'CoinTelegraph': 'https://cointelegraph.com/rss',
        'CryptoPotato': 'https://cryptopotato.com/feed/',
        'CoinDesk': 'https://www.coindesk.com/arc/outboundfeeds/rss/',
    }

    news_list = []

    #panggil ingatan lama
    seen_urls = load_history()

    #Menyamar sebagai browser agar tidak diblokir
    feedparser.USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

    for source_name, url in rss_feeds.items():
        try:
            feed = feedparser.parse(url)

            if feed.entries:
                #ambil maksimal 7 berita terbaru saja
                entries = feed.entries[:7]
                news_articles_count = 0
                
                for entry in entries:
                    #cek apakah berita baru?
                    if entry.link not in seen_urls:
                        news_list.append({
                            'source': source_name,
                            'title': entry.title,
                            'summary': entry.description if hasattr(entry, 'description') else entry.title
                        })
                    #catat ke ingatan agar tidak dibaca lagi
                    save_to_history(entry.link)
                    seen_urls.add(entry.link)
                    news_articles_count += 1    

                print(f"✅ Berhasil: {source_name} (Ditemukan {news_articles_count} berita baru)")
            else:
                print(f" ⚠️Gagal/Kosong: {source_name}")

        except Exception as e:
            print(f" ⚠️Gagal: {source_name} : ({e})")

    return news_list
