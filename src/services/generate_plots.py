import pandas as pd
import matplotlib.pyplot as plt
import os
from src.utility.logger import logger

class PredictiveDescriptiveDataPlotter:
    def __init__(self): 
        self.logger = logger

    def plot_data(self, output_dir, x_column, y_column=None):
        try:
            # Ensure the output directory exists
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
                self.logger.info(f"[PredictiveDescriptiveDataPlotter] [plot_data] Created output directory: {output_dir}")

            # Validate data types of the columns
            x_type = str(self.df[x_column].apply(type).unique()[0].__name__)
            y_type = str(self.df[y_column].apply(type).unique()[0].__name__)
            print(f"x_type: {x_type}, y_type: {y_type}")
            
            # Plot scatter plot for numeric x and y columns
            if x_type == "int" and y_type == "int":
                plt.figure(figsize=(6, 4))
                plt.scatter(self.df[x_column], self.df[y_column], color='blue', alpha=0.6)
                plt.title(f'{x_column} vs {y_column}', fontsize=12)
                plt.xlabel(x_column, fontsize=10)
                plt.ylabel(y_column, fontsize=10)
                plt.grid(True)
                filename = os.path.join(output_dir, f'{x_column}_vs_{y_column}_scatter.png')
                plt.savefig(filename, dpi=100, bbox_inches='tight')
                plt.close()
                self.logger.info(f"[PredictiveDescriptiveDataPlotter] [plot_data] Scatter plot saved: {filename}")

            # Plot bar chart for categorical x and numeric y columns
            elif y_type == "int" and (x_type == "str" or x_type == "object"):
                grouped_data = self.df.groupby(x_column)[y_column].sum().nlargest(5)
                plt.figure(figsize=(6, 4))
                plt.bar(grouped_data.index, grouped_data.values, color='skyblue')
                plt.title(f'Top 5 {x_column} by {y_column}', fontsize=12)
                plt.xlabel(x_column, fontsize=10)
                plt.ylabel(y_column, fontsize=10)
                plt.xticks(rotation=90, ha='center')  # Rotate labels vertically
                plt.grid(False)
                filename = os.path.join(output_dir, f'{x_column}_vs_{y_column}_bar.png')
                plt.savefig(filename, dpi=100, bbox_inches='tight')
                plt.close()
                self.logger.info(f"[PredictiveDescriptiveDataPlotter] [plot_data] Bar chart saved: {filename}")

            # Plot pie chart for categorical x and numeric y columns
            elif y_type == "int" and (x_type == "str" or x_type == "object"):
                grouped_data = self.df.groupby(x_column)[y_column].sum().nlargest(5)
                plt.figure(figsize=(6, 6))
                plt.pie(grouped_data.values, labels=grouped_data.index, autopct='%1.1f%%', startangle=90, colors=plt.cm.Paired.colors)
                plt.title(f'Top 5 {x_column} by {y_column}', fontsize=12)
                plt.axis('equal')  # Equal aspect ratio ensures the pie chart is circular
                filename = os.path.join(output_dir, f'{x_column}_vs_{y_column}_pie.png')
                plt.savefig(filename, dpi=100, bbox_inches='tight')
                plt.close()
                self.logger.info(f"[PredictiveDescriptiveDataPlotter] [plot_data] Pie chart saved: {filename}")

            elif x_type == "int" and (y_type == "str" or y_type == "object"):
                tmp=y_column
                y_column=x_column
                x_column=tmp
                grouped_data = self.df.groupby(x_column)[y_column].sum().nlargest(5)
                plt.figure(figsize=(6, 4))
                plt.bar(grouped_data.index, grouped_data.values, color='skyblue')
                plt.title(f'Top 5 {x_column} by {y_column}', fontsize=12)
                plt.xlabel(x_column, fontsize=10)
                plt.ylabel(y_column, fontsize=10)
                plt.xticks(rotation=90, ha='center')  # Rotate labels vertically
                plt.grid(False)
                filename = os.path.join(output_dir, f'{x_column}_vs_{y_column}_bar.png')
                plt.savefig(filename, dpi=100, bbox_inches='tight')
                plt.close()
                self.logger.info(f"[PredictiveDescriptiveDataPlotter] [plot_data] Bar chart saved: {filename}")

            # Handle unsupported data types (this case should now be less frequent)
            else:
                self.logger.warning(f"[PredictiveDescriptiveDataPlotter] [plot_data] Unsupported data types for columns: {x_column} ({x_type}), {y_column} ({y_type})")

        except KeyError as key_err:
            self.logger.error(f"[PredictiveDescriptiveDataPlotter] [plot_data] KeyError: {key_err}")
        except TypeError as type_err:
            self.logger.error(f"[PredictiveDescriptiveDataPlotter] [plot_data] TypeError: {type_err}")
        except Exception as ex:
            self.logger.error(f"[PredictiveDescriptiveDataPlotter] [plot_data] Exception: {ex}")

    def generate_plots(self, dataframe, meaning_insights, output_dir):
        try:
            self.df = dataframe
            for insight in meaning_insights:
                columns = insight.split(' vs ')
                if len(columns) == 2:
                    x_column, y_column = [col.replace('[Trend data]', '').strip() for col in columns]
                    if x_column in self.df.columns and y_column in self.df.columns:
                        self.plot_data(output_dir, x_column, y_column)
                    else:
                        self.logger.warning(f"[PredictiveDescriptiveDataPlotter] [generate_plots] Columns not found in DataFrame: {x_column}, {y_column}")
                else:
                    self.logger.warning(f"[PredictiveDescriptiveDataPlotter] [generate_plots] Invalid insight format: {insight}")
        except AttributeError as attr_err:
            self.logger.error(f"[PredictiveDescriptiveDataPlotter] [generate_plots] AttributeError: {attr_err}")
        except ValueError as value_err:
            self.logger.error(f"[PredictiveDescriptiveDataPlotter] [generate_plots] ValueError: {value_err}")
        except Exception as ex:
            self.logger.error(f"[PredictiveDescriptiveDataPlotter] [generate_plots] Exception: {ex}")

# Instantiate the class
predictive_descriptive_data_plotter = PredictiveDescriptiveDataPlotter()