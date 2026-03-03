# 🤖 Paberma - AI Financial News Bot (SaaS)

**Paberma** is an intelligent Telegram bot designed to aggregate, analyze, and visualize financial market news (Stocks & Crypto) in real-time. It leverages Generative AI to provide sentiment analysis and integrates with dynamic image APIs for a rich user experience.

![Paberma Demo](https://images.pexels.com/photos/159888/pexels-photo-159888.jpeg?auto=compress&cs=tinysrgb&w=800)
*(Feel free to replace this link with your own bot screenshot)*

## 🚀 Key Features

* **🧠 AI-Powered Analysis:** Uses **Google Gemini AI** to summarize news articles and determine market sentiment (PANIC / GREED / NEUTRAL).
* **🎨 Dynamic Visualization:** Integrated with **Pexels API** to fetch high-quality, relevant images based on the specific market context (e.g., "Bitcoin Crash", "Stock Bull Run").
* **🛡️ Smart Memory System:** Implements an intelligent filtering system to prevent duplicate news and spam (`history.txt` log).
* **⏰ Auto-Scheduler:** Runs automatically every 15 minutes to fetch the latest updates from RSS feeds.
* **🧹 Auto-Maintenance:** Automatically clears memory cache at midnight to ensure optimal performance.

## 🛠️ Tech Stack

* **Core:** Python 3.10+
* **AI Engine:** Google Gemini API (GenAI)
* **Visuals:** Pexels API
* **Messaging:** Python Telegram Bot API
* **Data Parsing:** Feedparser (RSS), Requests
* **Scheduling:** Schedule Library

## ⚙️ Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/yourusername/bot-telegram-berita-market.git](https://github.com/yourusername/bot-telegram-berita-market.git)
    cd bot-telegram-berita-market
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Environment Configuration**
    Create a `.env` file in the root directory and add your API keys:
    ```env
    GEMINI_API_KEY="your_gemini_key"
    TELEGRAM_BOT_TOKEN="your_telegram_bot_token"
    TELEGRAM_CHAT_ID="your_chat_id"
    PEXELS_API_KEY="your_pexels_key"
    ```

4.  **Run the Bot**
    ```bash
    python main.py
    ```

## 📜 License
Distributed under the MIT License. See `LICENSE` for more information.

---
**Created by Kevin Aditya Thenadi**
*Full-stack Web Developer | Python Enthusiast*