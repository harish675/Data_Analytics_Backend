from src.lib.prompts import CONVERSATIONAL_Q_AND_A_PROMPT, PLOT_GENERATOR_PROMPT_Q_AND_A
from src.config.config import Settings
from src.lib.db.postgresdb import postgres_connection
import pandas as pd
import os
from pandasai import SmartDataframe
from pandasai.llm.openai import OpenAI
from src.lib.llm import llm
import matplotlib.pyplot as plt




class ConversationQandA:
    def __init__(self):
        self.__initialize_config_variable()
        self.__initialize_llm()
        self.__configure_plotting()

    def __initialize_config_variable(self):
        self.openai_key=Settings.OPENAI_KEY
        self.model_name=Settings.AZURE_OPENAI_DEPLOYMENT_NAME

    def __initialize_llm(self):
        self.llm_config = OpenAI(self.openai_key,model=self.model_name, temperature=0.2)
        self.llm=llm


    def __configure_plotting(self):
        # Configure matplotlib to not display plots
        plt.ioff()  # Turn off interactive mode
    def create_smart_df(self):
        self.smart_df = SmartDataframe(self.df, config={"llm": self.llm_config,"open_charts": False})
        return self.smart_df

    def fetch_table_data(self,table_name):
        fetch_data = f"SELECT * FROM {table_name}"
        print("fetch data :::",fetch_data)
        print("postrgral ::::",postgres_connection.engine)
        self.df = pd.read_sql(fetch_data, postgres_connection.engine)
        print(self.df)
    
    def db_qa(self,query):
        print("query :::::::->>>>>>>>>>>>", query)
        chat_response = self.smart_df.chat(PLOT_GENERATOR_PROMPT_Q_AND_A.format(query=query))
        print("query :::::::->>>>>>>>>>>>",query)
        if os.path.exists(chat_response):
            base64_image=self.llm.encode_image(chat_response)
            response=self.llm.image_to_text(base64_image,CONVERSATIONAL_Q_AND_A_PROMPT.format(query=query))

            os.remove(chat_response)
            return response
        else:
            return chat_response
    
    def smart_df_pipeline(self,table_name):
        print("---------------------------------------------------_>",table_name)
        self.fetch_table_data(table_name)
        self.smart_df=self.create_smart_df()
        print(self.smart_df,"PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP")
        return self.smart_df
        