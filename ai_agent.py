import os
import pandas as pd
from dotenv import load_dotenv
from llama_index.experimental.query_engine import PandasQueryEngine
from llama_index.readers.file import PDFReader
from llama_index.core.tools import QueryEngineTool, ToolMetadata
from llama_index.core.agent import ReActAgent
from llama_index.llms.ollama import Ollama

load_dotenv()

# --- Load CSV files ---
base_path = "data"
found_path = os.path.join(base_path, "foundational_dataset_v1.csv")
week_path = os.path.join(base_path, "no.27week_special.csv")

found_df = pd.read_csv(found_path)
week_df = pd.read_csv(week_path)

found_engine = PandasQueryEngine(df=found_df, verbose=True)
week_engine = PandasQueryEngine(df=week_df, verbose=True)

# --- Load PDF file ---
pdf_reader = PDFReader()
pdf_docs = pdf_reader.load_data(os.path.join(base_path, "no.27week_special.pdf"))
pdf_text = "\n".join([d.text for d in pdf_docs])

# --- Ollama Model ---
llm = Ollama(model="llama3", temperature=0.3)

# --- Agent Role ---
context = """
You are a price comparison AI agent.
Your job is to analyze the given datasets to find and compare product prices across different stores.
If users ask for product comparisons, use the datasets first.
If data is not available locally, politely mention you're using external knowledge or reasoning.
"""

# --- Tools (RAG-style) ---
tools = [
    QueryEngineTool(
        query_engine=found_engine,
        metadata=ToolMetadata(
            name="foundational_data",
            description="Contains foundational product and pricing data across stores."
        )
    ),
    QueryEngineTool(
        query_engine=week_engine,
        metadata=ToolMetadata(
            name="weekly_special_data",
            description="Contains special weekly discount and promotion information."
        )
    ),
]

# --- Initialize Agent ---
agent = ReActAgent.from_tools(tools, llm=llm, verbose=True, context=context)

# --- Query Function (used by API) ---
def query_agent(user_input: str):
    """Ask the agent a question and return its response"""
    try:
        result = agent.query(user_input)
        return result.response
    except Exception as e:
        return f"Error: {e}"
