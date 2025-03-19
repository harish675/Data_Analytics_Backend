import os
from dotenv import load_dotenv, find_dotenv
import logging

logger = logging.getLogger(__name__)

# Load environment variables from the .env file

if os.getenv("TEST_MODE") == "True":
    load_dotenv(find_dotenv(".env.test"))
    logger.info("Loaded Env from .env.test detected TEST_MODE True")
else:
    load_dotenv(find_dotenv(".env"))
    logger.info("Loaded Env from .env detected TEST_MODE False")

JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')
JWT_REFRESH_SECRET_KEY = os.getenv('JWT_REFRESH_SECRET_KEY')
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "").split(",")
CURRENT_ENV = os.getenv("ENV", "DEV")
LOGGER_PATH=os.getenv("LOGGER_PATH","logs/analysis.logs")
OUR_DATA_PATH=os.getenv("OUR_DATA_PATH","our_data_plots")
COMPETITOR_DATA_PATH=os.getenv("COMPETATOR_DATA_PATH","competator_data_plots")
PLOT_RECOMMENDATIONS = {
    ('numeric', 'numeric'): [
        "line", "scatter", "bar", "area", "bubble", 
        "heatmap", "density", "violin", "hexbin"
    ],
    ('numeric', 'categorical'): [
        "bar", "pie", "boxplot", "violin", 
        "strip", "swarm", "treemap"
    ],
    ('categorical', 'numeric'): [
        "bar", "pie","treemap", "funnel", 
        "donut", "mosaic"
    ],
    ('categorical', 'categorical'): [
        "pie", "bar","heatmap", "stacked_bar", 
        "mosaic", "sunburst", "treemap"
    ]
}




class Settings:
    CURRENT_ENV = os.getenv("ENV", "DEV")
    AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o")
    OPENAI_KEY=os.getenv("OPENAI_API_KEY")


settings = Settings()

