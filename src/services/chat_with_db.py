import pandas as pd
import os
from pandasai import SmartDataframe, SmartDatalake
from pandasai.llm import OpenAI
from dotenv import load_dotenv
load_dotenv()
class ChatBoatAnalyzer:
    def __init__(self, verbose: bool = False):
        self.api_key = None
        self.verbose = verbose
        self.llm = None
        self.sdf = None

    def set_api_key(self):
        """Set OpenAI API key after initialization"""
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.initialize_llm()

    def initialize_llm(self):
        """Initialize OpenAI LLM with the provided API key"""
        if not self.api_key:
            raise ValueError("API key not set. Please call set_api_key() first.")
        
        self.llm = OpenAI(
            api_token=self.api_key,
            temperature=0.1,
            model="gpt-4o-mini"  # Changed from gpt-4o-mini which isn't a valid model name
        )

    def load_data(self, df):
        """Load DataFrame and initialize SmartDataframe"""
        if not isinstance(df, pd.DataFrame):
            raise ValueError("Input must be a pandas DataFrame")
            
        if not self.llm:
            raise ValueError("LLM not initialized. Please set API key first.")
        
        # Create a SmartDatalake instance
        self.lake = SmartDatalake(
            [df],
            config={
                "llm": self.llm,
                "verbose": self.verbose,
                "temperature": 0.1
            }
        )

    def ask_questions(self, question: str) -> str:
        """
        Process a single question and return response
        
        Args:
            question (str): Question to ask about the data
        
        Returns:
            str: Response from the model
        """
        if not self.lake:
            raise ValueError("Data not loaded. Please call load_data() first.")

        try:
            print("&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&",question)
            response = self.lake.chat(f"{question}, Don't Generate plot")
            return response
        except Exception as e:
            print(f"Error processing question: {str(e)}")
            return f"Error: {str(e)}"