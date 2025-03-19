from src.lib.db.mongodb import mongo_connection
from pymongo.errors import PyMongoError
from datetime import datetime
from bson import ObjectId


class GeneratedDataHistoryRespository:
    def __init__(self):
        self.generated_data_collection = mongo_connection.db["generated_data_history"]

    def insert_generated_data_history(self,table_id, plot_recommendation, cards, paragraph):
        try:
            data_to_insert = {
                "_id": table_id,
                "plot_recommendation": plot_recommendation,
                "cards": cards,
                "paragraph": paragraph,
                "createdAt": datetime.utcnow()
            }
            
            result = self.generated_data_collection.insert_one(data_to_insert)
            
            return {
                "status": "success",
                "inserted_id": str(result.inserted_id)
            }

        except PyMongoError as e:
            return {
                "status": "error",
                "message": f"Database error occurred: {str(e)}"
            }

        except Exception as e:
            return {
                "status": "error",
                "message": f"An unexpected error occurred: {str(e)}"
            }


    def fetch_generated_data_by_id(self, table_id):
        try:
            # Attempt to retrieve the document by its table_id
            document = self.generated_data_collection.find_one({"_id": table_id})
            print("===========================================================",document)
            if not document:
                return {
                    "status": "error",
                    "message": f"No data found for table_id: {table_id}"
                }

            # Return only the relevant fields
            return {
                "status": "success",
                "data": {
                    "plot_recommendation": document.get("plot_recommendation"),
                    "cards": document.get("cards"),
                    "paragraph": document.get("paragraph")
                }
            }

        except PyMongoError as e:
            return {
                "status": "error",
                "message": f"Database error occurred: {str(e)}"
            }

        except Exception as e:
            return {
                "status": "error",
                "message": f"An unexpected error occurred: {str(e)}"
            }



generated_data_history_repository=GeneratedDataHistoryRespository()