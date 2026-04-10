from edgar import Company, set_identity
import os

# 1. Setup User Identity (REQUIRED by SEC EDGAR)
# Replace with your real name and email
set_identity("Your Name jon@gymzz.com")


def download_latest_10k(tickers, download_folder="sec_10k_filings"):
    # Create output directory
    os.makedirs(download_folder, exist_ok=True)

    print(f"--- Starting Download for {len(tickers)} Tickers ---")

    for ticker in tickers:
        try:
            print(f"\n🔎 Searching: {ticker}")

            # 2. Initialize Company
            company = Company(ticker)

            # 3. Get Filings
            # We filter for "10-K" form and take the latest one
            filings = company.get_filings(form="10-K")

            if not filings:
                print(f"⚠️ No 10-K found for {ticker}")
                continue

            latest_10k = filings.latest()

            # 4. Extract Data
            # You can get .html() for structure or .text() for raw content
            content = latest_10k.text()
            date_filed = latest_10k.filing_date

            # 5. Save to File
            filename = f"{ticker}_10K_{date_filed}.txt"
            filepath = os.path.join(download_folder, filename)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

            print(f"✅ Saved: {filename}")

        except Exception as e:
            print(f"❌ Error fetching {ticker}: {e}")


# --- Execution ---
target_tickers = ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN"]
download_latest_10k(target_tickers)
