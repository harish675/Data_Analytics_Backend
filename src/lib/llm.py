import os
from dotenv import load_dotenv
from openai import OpenAI
from src.lib.prompts import VISION_DATA_ANALYSIS_PROMPT
from src.utility.logger import logger
import base64

load_dotenv()

class LLM:
    def __init__(self):
        self.logger = logger
        try:
            self.sdf = None
            self.api_key = os.getenv("OPENAI_API_KEY")
            self.client=OpenAI(api_key=self.api_key)
            self.model_name=os.getenv("MODEL_NAME")
        except Exception as ex:
            self.logger.error(f"[LLM] [__init__] Exception during OpenAI client initialization: {ex}")


    def create_prompt(self,prompt,context):
        try:
            prompt_template = prompt.format(context=context)
            return prompt_template
        except Exception as ex:
            self.logger.error(f"[LLM] [create_prompt] Exception: {ex}")
            return None

    def chat_with_openai(self,prompt):
        try:
            response =self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that cleans and organizes data."},
                    {"role": "user", "content": prompt}
                ],
                n=1,
                stop=None,
                temperature=0.7
            )
            self.answer=response.choices[0].message.content.strip()
            
        except Exception as ex:
            self.logger.error(f"[LLM] [chat_with_openai] Exception: {ex}")
            return None
        
    def encode_image(self, image_path):
        """Encode the image as a base64 string."""
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
        
    def image_to_text(self, base64_image,prompt):
        """Analyze the sales data chart and return the response."""        
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",  # Using GPT-4 Vision model
            messages=[
                {"role": "system", "content": """
                    I am sharing an image of a chart that illustrates  Data. 
                    Please analyze the chart based exclusively on the information it contains. 
                    For each of the following categories, limit your response to seven lines:
                    """},
                {"role": "user", "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {
                        "url": f"data:image/png;base64,{base64_image}"
                    }}
                ]}
            ],
            temperature=0.9,
        )

        return response.choices[0].message.content
    
    def paragraph_pipeline(self, image_path,prompt):
        base64_image = self.encode_image(image_path)
        answer = self.image_to_text(base64_image,prompt)
        return answer

llm=LLM()