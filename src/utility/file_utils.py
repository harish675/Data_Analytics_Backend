import pandas as pd
import re
import json
import ast
import shutil
import os
import uuid
from src.utility.logger import logger

def generate_table_name():
    try:
        return f"en_our_data_{uuid.uuid4().hex[:8]}"
    except Exception as ex:
        logger.error(f"[generate_table_name] Error generating context: {ex}")


def read_dataframe(file_path: str):
    """
    Reads a file into a Pandas DataFrame. Supports '.xlsx' and '.csv' files.
    """
    try:
        logger.info(f"Attempting to read the file: {file_path}")
        if not os.path.exists(file_path):
            logger.error(f"File not found: {file_path}")
            raise FileNotFoundError(f"File not found: {file_path}")

        file_extension = os.path.splitext(file_path)[1].lower()
        if file_extension == ".xlsx":
            data = pd.read_excel(file_path)
        elif file_extension == ".csv":
            data = pd.read_csv(file_path)
        else:
            logger.error(f"[read_dataframe] Unsupported file type: {file_extension}")
            raise ValueError(f"Unsupported file type: {file_extension}. "
                             "Only '.xlsx' and '.csv' files are supported.")
        logger.info(f"[read_dataframe] Successfully read the file: {file_path}")
        return data
    except FileNotFoundError as fnf_error:
        logger.error(f"[read_dataframe] File not found error: {fnf_error}")
        raise fnf_error
    except ValueError as val_error:
        logger.error(f"[read_dataframe] Value error: {val_error}")
        raise val_error
    except Exception as ex:
        logger.error(f"[read_dataframe] An error occurred while reading the file: {ex}")
        raise Exception(f"An error occurred while reading the file: {ex}")


def generate_context(our_file_path, competitor_file_path):
    """
    Generates context for data comparison between two files.
    """
    try:
        logger.info("Generating context for the provided file paths.")
        our_data = read_dataframe(our_file_path)
        competitor_data = read_dataframe(competitor_file_path)
        
        context = {
            "our_data_sales_columns": list(our_data.columns),
            "competitor_data_sales_columns": list(competitor_data.columns)
        }
        
        logger.info("Context generation successful.")
        return context, our_data, competitor_data
    except Exception as ex:
        logger.error(f"[generate_context] Error generating context: {ex}")
        raise Exception(f"[generate_context] Error generating context: {ex}")
    

def validate_data_format(data):
    """
    Validates the format of the provided data.
    """
    try:
        logger.info("Validating data format.")
        if isinstance(data, dict):
            data_json = data
        else:
            data_json = eval(data)
        logger.info("Data format validation successful.")
        return data_json
    except Exception as ex:
        logger.error(f"Invalid data format: {ex}")
        raise ValueError(f"Invalid data format: {ex}")
    


def extract_full_json(text):
    try:
        stack = []
        start_idx = None

        for i, char in enumerate(text):
            if char == '{':
                stack.append(char)
                if start_idx is None:
                    start_idx = i
            elif char == '}':
                if stack:
                    stack.pop()
                if not stack:
                    return text[start_idx:i+1]

        return None
    except Exception as ex:
        logger.error(f"[extract_full_json] Exception is {ex}")
        raise

def convert_extracted_json(json_file):
    try:
        json_str = extract_full_json(json_file)
        if json_str:
            try:
                json_obj = json.loads(json_str)
            except json.JSONDecodeError as e:
                logger.error(f"[convert_extracted_json] Error decoding JSON: {e}")
                raise
        else:
            print("No JSON structure found in the text.")
        return json_obj
    except Exception as ex:
        logger.error(f"[convert_extracted_json] Exception is {ex}")
        raise


def third_level_extract_json(input_text):
    try:
        match = re.search(r'\{.*\}', input_text, re.DOTALL)
        if match:
            json_content = match.group()
            print("Extracted Raw JSON String:", json_content)
            
            json_content = json_content.replace("None", "null")
            parsed_json = json.loads(json_content)
            return parsed_json
        else:
            raise ValueError("No JSON content found in the input text.")
    except Exception as ex:
        logger.error(f"[third_level_extract_json] Exception is {ex}")
        raise

def extract_dict(input_string):
    try:
        match = re.search(r"\{[\s\S]*\}", input_string)
        if match:
            try:
                extracted_dict = ast.literal_eval(match.group(0))
                if isinstance(extracted_dict, dict):
                    return extracted_dict
            except (SyntaxError, ValueError):
                try:
                    editing_json = convert_extracted_json(input_string)
                    return editing_json
                except:
                    editing_json = third_level_extract_json(input_string)
                    return editing_json
        return None
    except Exception as ex:
        logger.error(f"[extract_dict] Exception is {ex}")
        raise



def delete_folder(folder_path):
    if os.path.exists(folder_path):
        try:
            shutil.rmtree(folder_path)
            logger.error(f"Folder '{folder_path}' and its contents have been deleted.")
        except Exception as e:
            logger.error(f"[delete_folder] An error occurred while deleting the folder: {e}")
    else:
        logger.warning(f"[delete_folder] The folder '{folder_path}' does not exist.")


def files_path_list(image_path):
    try:
        image_path_list=list(map(lambda x:os.path.join(image_path,x),os.listdir(image_path)))
        return image_path_list
    except Exception as ex:
        logger.error(f"[files_path_list] Exception is {ex}")
