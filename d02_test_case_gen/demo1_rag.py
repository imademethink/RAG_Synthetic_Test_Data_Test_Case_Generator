import os
from langchain_community.document_loaders import DirectoryLoader
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.llms import LangchainLLMWrapper
from langchain_ollama import OllamaLLM
from ragas.testset import TestsetGenerator
from langchain_ollama import OllamaEmbeddings
from ragas.testset.synthesizers import AbstractQuerySynthesizer, ComparativeAbstractQuerySynthesizer, SpecificQuerySynthesizer






"""

Evolutionary Query Generation (Ragas): Use the Ragas Framework to transform simple seed questions into 
complex ones using "evolutions" like Reasoning (requiring logic), Multi-context (merging info from different chunks), 
and Conditioning (adding constraints).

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
# GENERAL_MODEL = "mistral-large-3:675b-cloud"
os.environ["OLLAMA_HOST"] = BASE_URL_LOCAL_MODEL
os.environ["OLLAMA_API_KEY"] = API_KEY
os.environ["OPENAI_API_KEY"] = "not-used"

# Note down the versions
# ragas version 0.2.2
# langchain_community version 0.2.10
# langchain_ollama version 0.1.3


# init required ai models (from ollama)
embeddings = LangchainEmbeddingsWrapper(OllamaEmbeddings(model=EMBEDDING_MODEL, base_url=BASE_URL_LOCAL_MODEL))
ollama_model = OllamaLLM(model=GENERAL_MODEL, base_url=BASE_URL_REMOTE_MODEL)
generator_llm = LangchainLLMWrapper(langchain_llm=ollama_model)
ts_generator = TestsetGenerator(llm=generator_llm)

# test cases distribution in percentage
qry_distributions = [
        (AbstractQuerySynthesizer(llm=generator_llm), 0.8),
        (ComparativeAbstractQuerySynthesizer(llm=generator_llm), 0.1),
        (SpecificQuerySynthesizer(llm=generator_llm), 0.1)]

# generate TC dataset
dataset = ts_generator.generate_with_langchain_docs(
    documents=all_docs, transforms_embedding_model=embeddings,
    testset_size=10,
    query_distribution=qry_distributions
)

dataset.to_pandas().to_csv(csv_name)

# print data
print("====" * 15)
print(len(dataset))
print("====" * 15)

for n in range(len(dataset)):
    print(dataset.samples[n].eval_sample.user_input)
    print(dataset.samples[n].eval_sample.reference_contexts[0])
    print(dataset.samples[n].eval_sample.reference)
    print(dataset.samples[2].synthesizer_name)
    print("%%%%%%%%" * 5)
