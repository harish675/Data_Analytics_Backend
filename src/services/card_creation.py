import pandas as pd
import os
from pandasai import SmartDataframe
from openai import OpenAI
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

from src.lib.prompts import CARD_CREATOR_PROMPT
from src.utility.logger import logger

load_dotenv()

class CardDataCreate:
    def __init__(self):
        try:
            self.logger=logger
            self.api_key = os.getenv("OPENAI_API_KEY")
            self.model_name = "gpt-4o-mini"  # Using GPT-4 model
            self.llm = None
            self.sdf = None
            self.final_list_response = []
            self.initialize_llm()
        except Exception as ex:
            self.logger.error(f"[CardDataAnalyzer] [__init__] Exception: {ex}")

    def initialize_llm(self):
        try:
            self.llm = ChatOpenAI(
                model_name=self.model_name,
                api_key=self.api_key,
                temperature=0.4
            )
        except Exception as ex:
            self.logger.error(f"[CardDataAnalyzer] [initialize_llm] Exception: {ex}")

    def prompt_template(self, question):
        template = CARD_CREATOR_PROMPT.format(question=question)
        return template

    def load_data(self, df):
        try:
            self.data = df
            self.sdf = SmartDataframe(
                self.data, 
                config={
                    "llm": self.llm,
                    "temperature": 0.4
                }
            )
        except Exception as ex:
            self.logger.error(f"[CardDataAnalyzer] [load_data] Exception: {ex}")

    def ask_question(self, question):
        try:
            response = self.sdf.chat(question)
            return response
        except Exception as ex:
            self.logger.error(f"[CardDataAnalyzer] [ask_question] Exception: {ex}")
            return None
    
    def card_pipeline(self, df, question):
        try:
            self.load_data(df)
            prompt = self.prompt_template(question)
            answer = self.ask_question(prompt)
            return answer
        except Exception as ex:
            self.logger.error(f"[CardDataAnalyzer] [card_pipeline] Exception: {ex}")
            return None
        
card_data_analyzer=CardDataCreate()