import time
import threading
from src.services.card_creation import card_data_analyzer
from src.config.config import OUR_DATA_PATH, COMPETITOR_DATA_PATH
from src.lib.prompts import FINAL_CLEAN_CARD_PROMPT, FINAL_SUMMARY_PARAGRAPH_PROMPT, OUR_AND_COMPETATOR_DATA_EXTRACTED_MEANINGFUL_COLUMN, CARD_CREATOR_PROMPT ,VISION_DATA_ANALYSIS_PROMPT
from src.lib.llm import llm
from src.utility.logger import logger
from src.utility.file_utils import delete_folder, extract_dict, files_path_list, generate_context, generate_table_name, validate_data_format
from src.services.generate_plots import predictive_descriptive_data_plotter
from src.services.plots_recommendation import plot_recommender
from src.modules.insert_table_data.insert_table_data_repository import insert_table_data_repository
from src.modules.gennerated_data.gennerated_data_history_repository import generated_data_history_repository

class CoreAM:
    def __init__(self):
        try:
            self.__initialize_variables()
            self.__intialize_modules()
            self.__purge_stale_files()
            self.start_time = time.time()
            logger.info("Data Analysis Started")
        except Exception as ex:
            logger.error(f"[CoreAM] [__init__] Exception during CoreAM initialization: {ex}")

    def __initialize_variables(self):
        try:
            self.clean_context_json = None
            self.recommendation_plot_for_frontend = None
            self.our_data_file_path = None
            self.competator_data_file_path = None
            self.our_data = None
            self.competitor_data = None
            self.post_process_card_by_llm = None
            self.post_process_card = None
        except Exception as ex:
            logger.error(f"[CoreAM] [__initialize_variables] Exception during initialize variables: {ex}")

    def __intialize_modules(self):
        try:
            self.card_data_analyzer = card_data_analyzer
            self.insert_table_data_repository = insert_table_data_repository
            self.generated_data_history_repository=generated_data_history_repository
        except Exception as ex:
            logger.error(f"[CoreAM] [__intialize_modules] Exception during CoreAM Module initialization: {ex}")

    def __purge_stale_files(self):
        try:
            delete_folder(OUR_DATA_PATH)
            delete_folder(COMPETITOR_DATA_PATH)
        except Exception as ex:
            logger.error(f"[CoreAM] [__purge_stale_files] Exception during file purging: {ex}")

    def __generate_meaningful_column(self):
        try:
            context = validate_data_format(self.context)
            prompt = OUR_AND_COMPETATOR_DATA_EXTRACTED_MEANINGFUL_COLUMN.format(context=context)
            llm.chat_with_openai(prompt)
            self.clean_context_json = extract_dict(llm.answer)
        except Exception as ex:
            logger.error(f"[CoreAM] [__generate_meaningful_column] Exception during generating meaningful column: {ex}")

    def __generate_competitor_and_our_plot(self):
        try:
            predictive_descriptive_data_plotter.generate_plots(self.our_data, self.clean_context_json["our_data_sales_column"], OUR_DATA_PATH)
            predictive_descriptive_data_plotter.generate_plots(self.competitor_data, self.clean_context_json["competitor_data_sales_column"], COMPETITOR_DATA_PATH)
        except Exception as ex:
            logger.error(f"[CoreAM] [__generate_competitor_and_our_plot] Exception during generating plots: {ex}")

    def __recommendation_and_card_pipeline(self):
        try:
            self.recommendation_plot_for_frontend = {pair: plot_recommender.recommend_plots(self.our_data, pair) for pair in self.clean_context_json["our_data_sales_column"]}
            self.card_question_and_answer = {question: self.card_data_analyzer.card_pipeline(self.our_data, question) for _, question in self.clean_context_json["our_data_sales_column"].items()}
            if self.card_question_and_answer:
                prompt = FINAL_CLEAN_CARD_PROMPT.format(context=self.card_question_and_answer)
                llm.chat_with_openai(prompt)
                self.post_process_card_by_llm = llm.answer
                logger.info(f"[CoreAM] [__recommendation_and_card_pipeline] Post process card by llm {self.post_process_card_by_llm}")
                self.post_process_card = extract_dict(self.post_process_card_by_llm)
        except Exception as ex:
            logger.error(f"[CoreAM] [__recommendation_and_card_pipeline] Exception during recommendation and card pipeline: {ex}")

    def __run_parallel_generate_plot_and_card(self):
            try:
                self.thread_generate_competitor_and_our = threading.Thread(
                    target=self.__generate_competitor_and_our_plot
                )
                self.thread_recommendation_and_card_pipeline = threading.Thread(
                    target=self.__recommendation_and_card_pipeline
                )
                
                self.thread_generate_competitor_and_our.start()
                self.thread_recommendation_and_card_pipeline.start()
                
            except Exception as ex:
                logger.error(f"[CoreAM] [__run_parallel_generate_plot_and_card] Exception in thread creation: {ex}")
                raise


    def __generate_our_data_paragraphs(self):
        try:
            self.our_data_paragraph = [llm.paragraph_pipeline(image_file_path,VISION_DATA_ANALYSIS_PROMPT) for image_file_path in files_path_list(OUR_DATA_PATH)]
        except Exception as ex:
            logger.error(f"[CoreAM] [__generate_our_data_paragraphs] Exception during generating our data paragraphs: {ex}")


    def __generate_competitor_data_paragraphs(self):
        try:
            self.competator_data_paragraph = [llm.paragraph_pipeline(image_file_path,VISION_DATA_ANALYSIS_PROMPT) for image_file_path in files_path_list(COMPETITOR_DATA_PATH)]
        except Exception as ex:
            logger.error(f"[CoreAM] [__generate_competitor_data_paragraphs] Exception during generating competitor data paragraphs: {ex}")


    def __run_parallel_our_and_competitor_data_paragraphs(self):
        try:
            self.thread_generate_our_data_paragraphs = threading.Thread(
                target=self.__generate_our_data_paragraphs
            )
            self.thread_generate_competitor_data_paragraphs = threading.Thread(
                target=self.__generate_competitor_data_paragraphs
            )
            
            self.thread_generate_our_data_paragraphs.start()
            self.thread_generate_competitor_data_paragraphs.start()
            
        except Exception as ex:
            logger.error(f"[CoreAM] [__run_parallel_our_and_competitor_data_paragraphs] Exception in thread creation: {ex}")
            raise


    def competator_and_our_data_analysis(self):
        try:
            self.__generate_meaningful_column()
            if self.clean_context_json:
                logger.info(f"[CoreAM] [competator_and_our_data_analysis] extracted meaningful column : {self.clean_context_json}")
                
                self.__run_parallel_generate_plot_and_card()
                self.thread_generate_competitor_and_our.join()
                self.thread_recommendation_and_card_pipeline.join()
                
                self.__run_parallel_our_and_competitor_data_paragraphs()
                self.thread_generate_our_data_paragraphs.join()
                self.thread_generate_competitor_data_paragraphs.join()
                
                logger.info(f"[CoreAM] [competator_and_our_data_analysis] card creation:{self.card_question_and_answer}")
                
        except Exception as ex:
            logger.error(f"[CoreAM] [competator_and_our_data_analysis] Exception during analysis: {ex}")
            self.analysis_error = ex
            raise


    def analyze_data(self):
        try:
            logger.info("[CoreAM] [analyze_data] Analysis Started")
            if self.competator_data_file_path is not None:
                self.competator_and_our_data_analysis()
                self.end_time = time.time()
                
        except Exception as ex:
            logger.error(f"[CoreAM] [analyze_data] Exception during CoreAM Analyze data: {ex}")


    def __insert_data_to_db(self, email):
        try:
            logger.info("[CoreAM] [__insert_data_to_db] Data Insertion is Started")
            self.table_name = generate_table_name()
            self.insert_table_data_repository.data_insertion(self.table_name, self.our_data, email)
            self.table_id=self.insert_table_data_repository.tabel_id
        except Exception as ex:
            logger.error(f"[CoreAM] [__insert_data_to_db] Error during data insertion: {ex}")


    def __thread_create_insert_db_and_analyze_data(self,user_details):
        try:
            email = user_details.email
            self.thread_insert_db = threading.Thread(target=self.__insert_data_to_db(email=email))
            self.thread_analyze_data = threading.Thread(target=self.analyze_data)
            
            self.thread_insert_db.start()
            self.thread_analyze_data.start()
            
        except Exception as ex:
            logger.error(f"[CoreAM] [__thread_create_insert_db_and_analyze_data] Exception in thread creation: {ex}")
            raise


    def data_insertion_to_mongodb(self):
        try:
            self.data_insertion_status=self.generated_data_history_repository.insert_generated_data_history(self.table_id, self.recommendation_plot_for_frontend, self.post_process_card, self.post_process_paragraph_generated_by_llm)
            logger.info(f"[CoreAM] [data_insertion_to_mongodb] Data insertion status to Mongodb {self.data_insertion_status}")
        except Exception as ex:
            logger.error(f"[CoreAM] [data_insertion_to_mongodb] Exception in thread creation: {ex}")
            raise

    def preprocess_complete_paragraph(self):
        try:
            competator_data_parahraph="\n".join(self.competator_data_paragraph)
            our_data_paragraph="\n".join(self.our_data_paragraph)
            self.pre_process_paragraph=f"""************* Our Data Analyse Data is : {our_data_paragraph} ******************* \n
                                        -------------- Competator Analyse Data is :{competator_data_parahraph}--------------"""
            
        except Exception as ex:
            logger.error(f"[CoreAM] [preprocess_complete_paragraph] Exception in thread creation: {ex}")
            raise

    def generate_final_paragraphs(self):
        try:
            self.preprocess_complete_paragraph()
            prompt = FINAL_SUMMARY_PARAGRAPH_PROMPT.format(context=self.pre_process_paragraph)
            llm.chat_with_openai(prompt)
            self.final_paragraph_generated_by_llm = llm.answer
            self.post_process_paragraph_generated_by_llm=extract_dict(self.final_paragraph_generated_by_llm)
            logger.info(f"Final Generated Paragraph By LLM: {self.final_paragraph_generated_by_llm}")
        except Exception as ex:
            logger.error(f"[CoreAM] [generate_final_paragraphs] Exception is : {ex}")
            raise

    
    def run_thread_db_and_analysis(self,user_details):
        try:
            self.__thread_create_insert_db_and_analyze_data(user_details)
            self.thread_insert_db.join()
            self.thread_analyze_data.join()
        except Exception as ex:
            logger.error(f"[CoreAM] [run_thread_db_and_analysis] Exception is : {ex}")
            raise

    def pipeline(self,user_details,our_data_file_path, competator_data_file_path=None):
        self.our_data_file_path = our_data_file_path
        self.competator_data_file_path = competator_data_file_path
        self.context, self.our_data, self.competitor_data = generate_context(
            self.our_data_file_path, 
            self.competator_data_file_path
        )
        try:
            self.run_thread_db_and_analysis(user_details)
            self.generate_final_paragraphs()
            self.data_insertion_to_mongodb()
            self.end_time =time.time()
            self.total_time = (self.end_time - self.start_time)
            logger.info(f"Total Analysis time: {self.total_time}")
            if hasattr(self, 'analysis_error'):
                logger.error(f"Analysis failed with error: {self.analysis_error}")
                raise self.analysis_error

             
        except Exception as ex:
            logger.error(f"[CoreAM] [pipeline] Exception during pipeline execution: {ex}")
            raise
    
