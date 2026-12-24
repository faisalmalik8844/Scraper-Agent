# Scraper Agent (Gemini free tier)

1. Install Python 3.10+.
2. In this folder: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and paste your key from aistudio.google.com.
4. Run:

       python agent.py https://quotes.toscrape.com --fields quote,author --pages 500

Results are added to `results.csv` after every page. Run the same command again to resume.
Use `--follow /product/` to also visit matching links. The AI is called only to learn a layout,
so large jobs use few requests. It does not run JavaScript. Follow the site's terms.
