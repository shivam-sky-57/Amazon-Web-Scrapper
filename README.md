# Amazon Price & Competitor Analysis LLM

A powerful, production-grade e-commerce intelligence dashboard that scrapes Amazon product data, dynamically discovers local/global competitors, and uses Large Language Models (LLM) to perform deep market positioning analysis. 

Built with **Streamlit**, **Oxylabs Real-Time Amazon API**, **TinyDB**, and **Google Gemini 3.5 Flash** (via LangChain).

---

## 🌟 Features

- **Direct ASIN & URL Parsing**: Input either a 10-character Amazon Standard Identification Number (ASIN) or paste a full Amazon product URL. The application automatically extracts the ASIN.
- **Multi-Region Support**: Select domains (e.g., `com`, `in`, `ca`, `co.uk`, `de`, `fr`, `it`, `ae`) and provide localized postal codes to scrape regional pricing and inventory.
- **Dynamic Competitor Discovery**: Queries Amazon Category paths using multiple listing/sorting strategies (Featured, Price Ascending/Descending, Rating) to find relevant competitor products.
- **Local Persistence**: Stores scraped products, competitor details, and metadata locally in a lightweight JSON database (`data.json`) using TinyDB.
- **LLM Market Analysis**: Connects with Google's `gemini-3.5-flash` model via LangChain to generate market positioning summaries, highlight price/rating discrepancies, and provide actionable strategy recommendations.

---

## 🛠️ Tech Stack & Dependencies

- **Frontend/Dashboard**: [Streamlit](https://streamlit.io/)
- **Data Collection**: [Oxylabs Real-Time Product & Search API](https://oxylabs.io/)
- **Database**: [TinyDB](https://github.com/msiemens/tinydb)
- **AI/LLM Framework**: [LangChain](https://www.langchain.com/) & [LangChain Google GenAI](https://github.com/langchain-ai/langchain-google)
- **Environment Management**: [python-dotenv](https://github.com/theofidry/django-dotenv)
- **Package Manager**: [uv](https://github.com/astral-sh/uv) (recommended)

---

## 🚀 Setup & Installation

### Prerequisites

Ensure you have Python 3.13 or newer installed. We recommend using **`uv`** for fast and reproducible package management.

### 1. Clone & Navigate
```bash
git clone <repository-url>
cd AmazonPriceCompetitorAnalysisLLM
```

### 2. Configure Environment Variables
Create a `.env` file in the root directory:
```bash
cp .env.example .env  # Or create it manually
```

Populate the `.env` file with your credentials:
```env
OXYLABS_USERNAME="your_oxylabs_username"
OXYLABS_PASSWORD="your_oxylabs_password"
GEMINI_API_KEY="your_google_gemini_api_key"
```
> **Note**: This application uses Google's latest `gemini-3.5-flash` model which supports new Gemini API keys.

### 3. Install Dependencies
Using `uv`:
```bash
uv sync
```
Using standard `pip` (alternative):
```bash
pip install -r pyproject.toml
```

---

## 💻 Running the Application

Start the Streamlit dashboard locally:

```bash
uv run streamlit run main.py
```

Open `http://localhost:8501` in your browser.

---

## 📈 How It Works

```mermaid
graph TD
    A[User inputs ASIN/URL & Geo Location] --> B[Oxylabs Amazon Product API]
    B --> C[(TinyDB Local Cache)]
    C --> D[Discover Competitors via Categories]
    D --> E[Oxylabs Amazon Search API]
    E --> F[Scrape Details of Competitors]
    F --> C
    C --> G[Pydantic Structured Template]
    G --> H[LangChain + Gemini 3.5 Flash]
    H --> I[Market Positioning & Recommendations UI]
```

1. **Scrape Product**: Enter an ASIN/URL, select the corresponding domain, and provide an optional Zip Code. The app queries Oxylabs and displays the product card.
2. **Competitor Discovery**: When you trigger competitor search, the application fetches the product's Amazon category taxonomy and performs multiple search queries to isolate the top ~20 competing listings.
3. **LLM Insights**: The product details and scraped competitor prices are normalized. A structured `Pydantic` schema parses the output from `gemini-3.5-flash` to render:
   - A descriptive executive summary.
   - Price/value positioning statements.
   - Side-by-side competitor comparison table.
   - Strategic retail recommendations.

---

## ⚠️ Important Usage Notes

- **Postal Codes vs Domains**: Ensure the Zip/Postal code matches the selected Amazon domain. Specifying an Indian Postal Code (e.g., `400001`) with the `com` domain instead of `in` will cause Oxylabs API to return a `400 Bad Request`.
- **Environment Reloading**: The application forces an environment override (`load_dotenv(override=True)`) to ensure newly saved credentials in `.env` are picked up without requiring a Streamlit server restart.
