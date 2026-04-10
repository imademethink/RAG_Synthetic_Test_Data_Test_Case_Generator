import wikipediaapi

# Biographical_Data_list=["Albert Einstein", "Marie Curie", "Nelson Mandela", "Ada Lovelace", "Leonardo da Vinci"]
# Scientific_Technical_Concepts=["Quantum Entanglement", "Photosynthesis", "Blockchain Technology", "CRISPR Gene Editing"]
Historical_Events = ["Industrial Revolution", "French Revolution", "Fall of the Berlin Wall", "Renaissance"]

# 1. Define a proper User-Agent (Required by Wikipedia Policy)
# Format: 'ProjectName/Version (Contact Info)'
user_agent = 'RAG_Test_Collector/1.0 (contact@example.com)'

# 2. Initialize the Wiki object
wiki = wikipediaapi.Wikipedia(user_agent=user_agent, language='en', extract_format=wikipediaapi.ExtractFormat.WIKI)

for each_item in Historical_Events:

    # 3. Fetch the page
    wiki_page = wiki.page(each_item)

    # # 4. Extract Data
    # wiki_data = {
    #     "Title": wiki_page.title,
    #     "URL": wiki_page.fullurl,
    #     "Summary": wiki_page.summary,  # The Lead Section
    #     "Full_Text": wiki_page.text  # The Article Body
    # }

    # 5. Print summary
    print(wiki_page.summary)

    # 6. Dump to a file
    with open(each_item.replace(" ", "_") + ".txt", "w", encoding="utf-8") as f:
        print(f.write(wiki_page.summary))
