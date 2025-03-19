import pandas as pd
from src.config.config import PLOT_RECOMMENDATIONS
from src.utility.logger import logger


class PlotRecommender:
    def __init__(self):
        self.logger = logger
        self.plot_recommendations = PLOT_RECOMMENDATIONS
        self.__check_plot_recommendation_format()

    def __check_plot_recommendation_format(self):
        try:
            if isinstance(self.plot_recommendations, dict):
                self.plot_recommendations = self.plot_recommendations
            else:
                self.plot_recommendations = eval(self.plot_recommendations)
        except SyntaxError as syn_ex:
            self.logger.error(f"[PlotRecommender] [__check_plot_recommendation_format] SyntaxError: {syn_ex}")
            self.plot_recommendations = {}
        except (TypeError, ValueError) as ex:
            self.logger.error(f"[PlotRecommender] [__check_plot_recommendation_format] Type/Value Error: {ex}")
            self.plot_recommendations = {}
        except Exception as ex:
            self.logger.error(f"[PlotRecommender] [__check_plot_recommendation_format] Unexpected Exception: {ex}")
            self.plot_recommendations = {}

    def get_column_type(self, dataframe, column_name):
        try:
            if column_name not in dataframe.columns:
                raise KeyError(f"Column '{column_name}' not found in dataframe.")
            if pd.api.types.is_numeric_dtype(dataframe[column_name]):
                return 'numeric'
            else:
                return 'categorical'
        except KeyError as key_ex:
            self.logger.error(f"[PlotRecommender] [get_column_type] KeyError: {key_ex}")
            return None
        except Exception as ex:
            self.logger.error(f"[PlotRecommender] [get_column_type] Unexpected Exception: {ex}")
            return None

    def recommend_plots(self, dataframe, column_pair):
        try:
            if " vs " not in column_pair:
                raise ValueError("Column pair must be in the format 'col1 vs col2'.")

            col1, col2 = column_pair.split(" vs ", 1)
            col1_type = self.get_column_type(dataframe, col1)
            col2_type = self.get_column_type(dataframe, col2)

            if col1_type is None or col2_type is None:
                self.logger.warning(f"[PlotRecommender] [recommend_plots] Invalid column types for {column_pair}.")
                return []

            recommended_plots = self.plot_recommendations.get((col1_type, col2_type), [])
            return recommended_plots
        except ValueError as val_ex:
            self.logger.error(f"[PlotRecommender] [recommend_plots] ValueError: {val_ex}")
            return []
        except Exception as ex:
            self.logger.error(f"[PlotRecommender] [recommend_plots] Unexpected Exception: {ex}")
            return []
        
plot_recommender=PlotRecommender()
