import requests
import re


def download_clean_gutenberg(book_id, filename):
    # 1. URL for the plain text version
    url = f"https://www.gutenberg.org/files/{book_id}/{book_id}-readme.txt"
    print(url)

    try:
        response = requests.get(url)
        response.raise_for_status()
        text = response.text

        # 2. Clean the text (Remove Gutenberg metadata headers/footers)
        # These markers are standard across most Gutenberg files
        start_marker = r"\*\*\* START OF (THE|THIS) PROJECT GUTENBERG EBOOK .* \*\*\*"
        end_marker = r"\*\*\* END OF (THE|THIS) PROJECT GUTENBERG EBOOK .* \*\*\*"

        clean_text = re.split(start_marker, text, flags=re.IGNORECASE)[-1]
        clean_text = re.split(end_marker, clean_text, flags=re.IGNORECASE)[0]

        # 3. Save to file
        with open(filename, "w", encoding="utf-8") as f:
            f.write(clean_text.strip())

        print(f"✅ Successfully saved: {filename}")

    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")


# --- Target Books ---
books = {
    "26301": "Pride_and_Prejudice.txt",
    # "64317": "Frankenstein.txt",
    "64317": "The_Great_Gatsby.txt"
}

for book_id, name in books.items():
    download_clean_gutenberg(book_id, name)
