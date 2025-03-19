import os 
from fastapi import HTTPException,status
from fastapi.responses import JSONResponse
from src.lib.constant import ALLOWED_EXTENSIONS, MAX_CONTENT_LENGTH, UPLOAD_FOLDER
from src.lib.response_handler import SuccessResponse
from src.modules.insert_table_data.insert_table_data_repository import insert_table_data_repository
from src.utility.logger import logger
from src.main import CoreAM


class InsertTableDataServices:
    def __init__(self):
        self.__intialize_modules()
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    def __intialize_modules(self):
        self.insert_table_data_repository=insert_table_data_repository
        self.core_am=CoreAM()

    
    def fetch_table_based_on_id(self,id):
        try:
            all_table_data=self.insert_table_data_repository.fetch_table_data(id)
            if all_table_data is None:
                raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="TABLE IS NOT FOUND")
            return SuccessResponse(
            message="TABLE RETRIEVED SUCCESSFULLY", status=200, data=all_table_data)
             
        except Exception as ex:
            logger.error(f"[InsertTableDataServices] [fetch_table_based_on_id_and_email] Error during {ex}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="INTERNAL SERVER ERROR")
        
    
    def fetch_all_table_by_mail(self,email):
        try:
            tables_list=self.insert_table_data_repository.fetch_all_table_by_mail(email)
            if tables_list is None:
                raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="TABLE ID NOT FOUND")
            return  SuccessResponse(
                status=200,
                message="all tables data fetched successfully.",
                data = tables_list
            )
        except Exception as ex:
            logger.error(f"] Error during {ex}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="INTERNAL SERVER ERROR")
        

    def allowed_file(self,filename: str) -> bool:
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

        
    async def upload_the_file(self,your_data,competitor_data,request):
        try:
            user_detail = request.state.user
            if not user_detail:
                raise HTTPException
            if not self.allowed_file(your_data.filename) or not self.allowed_file(competitor_data.filename):
                raise HTTPException(status_code=400, detail="Only Excel files are allowed")



            # Check file size
            your_data_contents =await your_data.read()
            competitor_data_contents =await competitor_data.read()
            
            if len(your_data_contents) > MAX_CONTENT_LENGTH or len(competitor_data_contents) > MAX_CONTENT_LENGTH:
                raise HTTPException(status_code=413, detail="File too large")
            

            self.your_data_path = os.path.join(UPLOAD_FOLDER, your_data.filename)
            self.competitor_data_path = os.path.join(UPLOAD_FOLDER, competitor_data.filename)

            with open(self.your_data_path, "wb") as f:
                f.write(your_data_contents)

            with open(self.competitor_data_path, "wb") as f:
                f.write(competitor_data_contents)

            if os.path.exists(self.your_data_path) and os.path.exists(self.competitor_data_path):
               self.core_am.pipeline(user_detail,self.your_data_path, self.competitor_data_path)


            return JSONResponse(content={
                "message": "Files uploaded and processed successfully!",
                "final_clean_card": self.core_am.post_process_card,
                "plot_recommendation": self.core_am.recommendation_plot_for_frontend,
                "summary": self.core_am.post_process_paragraph_generated_by_llm,
                "table_name":self.core_am.table_name
                })

        except Exception as ex:
            logger.error(f"] Error during {ex}")
            print("error inside the upload_file  ::::::",ex)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="INTERNAL SERVER ERROR")
    


