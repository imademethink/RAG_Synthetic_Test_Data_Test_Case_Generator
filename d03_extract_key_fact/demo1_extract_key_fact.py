import os
import ollama
import json
from langchain_community.document_loaders import DirectoryLoader

"""

Backwards Context-to-Question Extraction: Instead of asking a question first, 
extract key facts from your existing knowledge base and prompt an LLM to "act as a user" 
to generate questions that only those facts can answer.

"""


eBook_Doc_PATH = "../source_data/eBook/"
Historical_Events_Doc_PATH = "../source_data/Historical_Events/"
Scientific_Doc_PATH = "../source_data/Scientific_Technical_Concepts/"
StockMarket_data_Doc_PATH = "../source_data/StockMarket_data_sec_10k_filings/"

# all_doc_path = eBook_Doc_PATH
all_doc_path = Historical_Events_Doc_PATH
# all_doc_path = Scientific_Doc_PATH
# all_doc_path = StockMarket_data_Doc_PATH

loader = DirectoryLoader(path=all_doc_path, glob="*.txt")
all_docs = loader.load()
csv_name = all_docs[0].metadata["source"].split("\\")[-1].replace(".txt",".csv")

file_ollama_key = "../data/ollama_api_key_file.txt"
API_KEY = open(file_ollama_key).read()
headers = {"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"} # only needed for remote model
BASE_URL_REMOTE_MODEL = "https://ollama.com"
BASE_URL_LOCAL_MODEL = "http://localhost:11434" # make sure to run locally installed ollama and required model is pulled
EMBEDDING_MODEL = "nomic-embed-text"
GENERAL_MODEL = "gpt-oss:120b-cloud"
os.environ["OLLAMA_HOST"] = BASE_URL_LOCAL_MODEL
os.environ["OLLAMA_API_KEY"] = API_KEY
os.environ["OPENAI_API_KEY"] = "not-used"

# Note down the versions
# ragas version 0.2.2
# langchain_community version 0.2.10
# langchain_ollama version 0.1.3


tc_count = 10
given_chunk = all_docs[0].page_content

prompt = f"""You are an expert at creating diverse and challenging Question-Answer pairs from text that will be used to evaluate a Retrieval Augmented Generation system. 
 Given the following document chunk, generate {tc_count} question-answer pairs that mimic realistic questions that a user might ask about this documentation and: 
 I. Include different question types (factual, inferential, analytical)
 2. Vary in difficulty (basic recall, complex reasoning)
 3. Test understanding of key concepts, relationships, and implications 
 The questions should be directly answerable from the documentation and should not require any external knowledge.
 Make sure to respond in json format with following keys : user_input, reference_contexts, reference, question_type (factual, inferential or analytical), difficulty_level (basic recall or complex reasoning).
"""

internal_prompt = f"Prompt: {prompt}\n\nContext:\n{given_chunk}\n\n"
ollama_res = ollama.generate(model=GENERAL_MODEL, prompt=internal_prompt, stream=False, format='json')
ollama_res_list = json.loads(ollama_res.response.replace("```json","").replace("```",""))

for each_question_type in ollama_res_list:
    print("user_input        :" + each_question_type["user_input"])
    print("reference_contexts:" + each_question_type["reference_contexts"])
    print("reference         :" + each_question_type["reference"])
    print("question_type     :" + each_question_type["question_type"])
    print("difficulty_level  :" + each_question_type["difficulty_level"])
    print("%%%%%%%%" * 5)

