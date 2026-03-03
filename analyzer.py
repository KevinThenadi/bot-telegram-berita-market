import os
from google import genai
from dotenv import load_dotenv

# 1. Buka brankas .env dan ambil kuncinya
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ ERROR: API Key tidak ditemukan! Cek file .env kamu.")
    exit()

# 2. Hubungkan ke Google Gemini dengan Library Baru
client = genai.Client(api_key=API_KEY)

def analyze_and_summarize(news_list):
    print("🧠 Gemini sedang membaca dan merangkum berita...")
    
    # Gabungkan berita
    combined_news = ""
    for i, news in enumerate(news_list, 1):
        combined_news += f"{i}. Sumber: {news['source']} | Judul: {news['title']} | Teks: {news['summary']}\n"

    # Prompt Engineering
    prompt = f"""
    Kamu adalah seorang Jurnalis Finansial dan Analis Pasar profesional yang bekerja untuk bot PABERMA.
    Berikut adalah kumpulan berita pasar terbaru hari ini dari berbagai sumber:
    
    {combined_news}
    
    Tugasmu:
    1. Analisis sentimen KESELURUHAN dari pasar saat ini berdasarkan berita di atas. 
    2. Buatkan ringkasan komprehensif, padat, dan informatif.
    3. ATURAN MUTLAK: Gunakan kalimat efektif! Panjang teks ringkasan TIDAK BOLEH LEBIH dari 800 karakter agar muat di sistem.
    4. DILARANG KERAS membuat tulisan PROMPT_GAMBAR. Cukup tulis Sentimen dan Ringkasan saja!

    Format Balasan yang WAJIB kamu berikan persis seperti ini (gunakan huruf kapital untuk label sentimen):
    SENTIMEN: [Pilih salah satu: PANIC / GREED / NETRAL]
    RINGKASAN: [Isi dengan paragraf ringkasanmu]
    
    """

    try:
        # Syntax BARU untuk memanggil Gemini 2.5 Flash
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=prompt
        )
        result_text = response.text
        
        # Ekstrak hasil Sentimen dan Ringkasan
        sentimen = "NETRAL"
        ringkasan = result_text
        
        
        if "SENTIMEN:" in result_text and "RINGKASAN:" in result_text:
            parts = result_text.split("RINGKASAN:")
            sentimen_part = parts[0].replace("SENTIMEN:", "").strip()
            ringkasan = parts[1].strip()
            
            if "PROMPT_GAMBAR:" in ringkasan:
                ringkasan = ringkasan.split("PROMPT_GAMBAR:")[0].strip()
            if "PANIC" in sentimen_part.upper() or "NEGATIF" in sentimen_part.upper():
                sentimen = "PANIC"
            elif "GREED" in sentimen_part.upper() or "POSITIF" in sentimen_part.upper():
                sentimen = "GREED"

        return sentimen, ringkasan

    except Exception as e:
        print(f"❌ Gemini Error: {e}")
        return "NETRAL", "Gagal menghasilkan ringkasan karena gangguan koneksi AI."

# ================= TEST AREA =================
if __name__ == "__main__":
    dummy_news = [
        {'source': 'CoinDesk', 'title': 'Bitcoin Anjlok ke Bawah $40k', 'summary': 'Aksi jual besar-besaran terjadi hari ini.'},
        {'source': 'CNBC', 'title': 'IHSG Merah Merona', 'summary': 'Investor asing menarik dana dari pasar lokal.'},
        {'source': 'Liputan6', 'title': 'Krisis Ekonomi Global Mengintai', 'summary': 'Inflasi Amerika memaksa The Fed menahan suku bunga.'}
    ]
    
    label, hasil_ringkasan = analyze_and_summarize(dummy_news)
    print("\n--- HASIL JURNALIS AI ---")
    print(f"STATUS PASAR : {label}")
    print(f"BERITA       : {hasil_ringkasan}")