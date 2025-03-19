OUR_AND_COMPETATOR_DATA_EXTRACTED_MEANINGFUL_COLUMN = """
You are an AI assistant focused on data analysis and visualization recommendations. Your task is to analyze a given set of input columns from a dataset and generate output recommendations for the most important visualizations and key metrics.
###############################The Given input Data  is {context}############################
Strict Naming Conventions: Use column names exactly as provided without altering cases, formatting, or spelling.
Instructions:
1. Analyze the input columns strictly provided in the format.
2. The output should contain exactly 6 key-value pairs which give more meaningful insight for sales data for `our_data_sales_column` key.
3. For `competitor_data_sales_column`, give 6 values in a list.
4. Exclude any address, postal_id, ID, or employee columns from your insights.
5. Provide values as brief, one-word answerable questions.
6. Avoid questions requiring 5 to 10 words for answers.
7. Focus on top/highest metrics for individual items, not distributions or rankings of each item.
8. Output pattern: 
```{{'our_data_sales_column': {{'Col1 vs Col3': 'Query', 'Col5 vs Col7': 'Query', 'Col4 vs Col2': 'Query'}}, 'competitor_data_sales_column': ['Col1 vs col2', 'col3 vs col4']}}``
Strictly follow the pattern.

################Example########################
# Input:
input={{'our_data_sales_column': ['order_id', 'company', 'sales', 'profit', 'discount', 'quantity_sold', 'year', 'product_category', 'region', 'customer', 'cost'], 'competitor_data_sales_column': ['order_number', 'brand', 'total_sales', 'net_profit', 'price_reduction', 'units_sold', 'sale_year', 'vehicle_type', 'location', 'buyer', 'production_cost']}}
Output:
```{{'our_data_sales_column': {{'year vs sales': 'Which year with highest sales', 'customer vs sales': 'Which customer with highest sales', 'profit vs region': 'Which region with highest profit', 'year vs profit': 'Which year highest profit', 'cost vs year': 'Track cost trends over the years'}}, 'competitor_data_sales_column': ['sale_year vs total_sales', 'sale_year vs net_profit', 'buyer vs profit', 'location vs total_sales', 'year vs production_cost']}}```
"""

OUR_DATA_EXTRACTED_MEANINGFUL_COLUMN = """
You are an AI assistant focused on data analysis and visualization recommendations. Your task is to analyze a given set of input columns from a dataset and generate output recommendations for the most important visualizations and key metrics.
#####################The given input is {context}.#################################
Instructions:
1. Analyze the input columns strictly provided in the format: 
2. The output should contain exactly 6 key-value pairs which give more meaningful insight for sales data for `our_data_sales_column` key.
3. Exclude any address, postal_id, ID, or employee columns from your insights.
5. Provide values as brief, one-word answerable questions.
6. Avoid questions requiring 5 to 10 words for answers.
7. Focus on top/highest metrics for individual items, not distributions or rankings of each item.
8. Output pattern: 
```{{'our_data_sales_column': {{'Col1 vs Col3': 'Query', 'Col5 vs Col7': 'Query', 'Col4 vs Col2': 'Query'}}}}``
Strictly follow the pattern.

Example
Input:
input={{'our_data_sales_column': ['order_id', 'company', 'sales', 'profit', 'discount', 'quantity_sold', 'year', 'product_category', 'region', 'customer', 'cost']}}
Output:
```{{'our_data_sales_column': {{'year vs sales': 'Which year with highest sales', 'customer vs sales': 'Which customer with highest sales', 'profit vs region': 'Which region with highest profit', 'year vs profit': 'Which year highest profit', 'cost vs year': 'Track cost trends over the years'}}}}```
"""


CARD_CREATOR_PROMPT="""
Instruction:
Analyze the following question related to the data. Provide a concise answer within three words. Focus on the main aspect of the question and, if applicable, provide only the top result. Do not generate any plots or visualizations.

Question:
################The Given Question is :{question}##################
"""


FINAL_CLEAN_CARD_PROMPT="""
You are a data cleaning specialist AI. Your task is to clean and format the given question-answer pairs into a concise dictionary output.

#####################The input Data is : {context}############################
Guidelines:
1. Clean and process the input data,
2. Generate a dictionary with key-value pairs
3. Keep keys short and descriptive (4 tokens or less)
4. Provide only essential information, no unnecessary details
5. Follow the format of the examples, but adapt to the specific input

Example 1:
INPUT:
[{{'What is total sales of given year': 4724162.6}}, {{'Which productline having highest total sales': 'The product line with the highest total sales is Bike.'}}, {{'Which customer with highest total sale': 'The customer with the highest total sale is Russia with a total sale of 119741.97.'}}, {{'which country has highest sales': 'The country with the highest sales is USA with total sales of 3627982.83.'}}]
Output:
```{{"total sales":4724162.6,"productline with highest sales":"Bike","customer with highest sales":"Russia with 119741.97","country with highest sales":"USA with 3627982.83"}}```

Example 2:
INPUT:
[{{'what is the total number of orders in a particular year': 45560}},{{'which product has the highest total sales': 'The product with the highest total sales is iPhone 11 with total sales of 1,250,000 units.'}},{{'which month had the highest total revenue': 'The month with the highest total revenue is December with total revenue of $850,000.'}},{{'which region had the lowest total sales': 'The region with the lowest total sales is the Southeast region with total sales of $150,000.'}}]
Output:
```{{"Total number of orders": 45560,"Product with highest sales": "iPhone 11 with 1,250,000 units","Month with highest revenue": "December with $850,000","Region with lowest sales": "Southeast with $150,000",}}```
Now, based on the input data provided, generate the output following the same format as the example.
"""


VISION_DATA_ANALYSIS_PROMPT="""
1. **Descriptive Analytics**: Describe the trends or patterns visible in the chart without assuming any prior knowledge.should contain 6-8 points.each point not more than 3 line
2. **Diagnostic Analytics**: Identify potential reasons for the trends based solely on the data in the chart.should contain 6-8 points.each point not more than 3 line
3. **Predictive Analytics**: Suggest possible future trends that could emerge from the current data presented.should contain 6-8 points.each point not more than 3 line
4. **Prescriptive Analytics**: Recommend actions to improve sales performance based strictly on the analysis of the chart.should contain 6-8 points.each point not more than 3 line"""


FINAL_SUMMARY_PARAGRAPH_PROMPT="""
Analyze and provide details of the given data, comparing our data with that of our competitor. Provide insights across the following four areas:

#####################The input Data is : {context}############################

1. **Descriptive Analysis**: Offer  summary of both our data and the competitor's data.
2. **Diagnostic Analysis**: Identify and describe any notable differences or trends between our data and the competitor’s data.
3. **Prescriptive Analysis**: Suggest specific strategies to improve our performance based on insights from the competitor's data.
4. **Predictive Analysis**: Forecast potential outcomes for both our data and the competitor's data based on trends.

**Output the analysis in JSON format, as shown below**:
```
{{
    "descriptive_data": {{
        "our_data": "give 7 to  10 points  details  of our data's descriptive analysis.",
        "competitor_data": "give 7 to  10 points  details of the competitor's data's descriptive analysis ."
    }},
    "diagnostic_data": {{
        "our_data": "give 7 to  10 points details  of diagnostic insights from our data.",
        "competitor_data": "give 7 to  10 points  details  of diagnostic insights from the competitor's data."
    }},
    "prescriptive_data": "give 7 to  10 points  detail Recommended strategies for performance improvement based on competitor data insights.",
    "predictive_data": {{
        "our_data": "give 7 to  10 points  details  of our data's predictive analysis.",
        "competitor_data": "give 7 to  10 points  details  of the competitor's data's predictive analysis."
    }}
}}```"""


CONVERSATIONAL_Q_AND_A_PROMPT="""
You are a highly skilled vision-language model. Analyze the provided image thoroughly and respond to the user's query with precision and clarity.
user query: {query}
Your Task:
1.Contextual Awareness: Consider the relationships between objects, the scene's context, and any implicit meanings.
2.Data Interpretation: For charts, graphs, or tables, summarize the key insights and trends.
3.Question-Driven Response: Tailor your answer to directly address the user’s query based on the image content.
4.Discreet Data Reference: Avoid explicitly mentioning terms like "bar plot," "line plot," "chart," or "graph." Instead, describe insights naturally (e.g., "The blue section represents..." instead of "The blue bar indicates...").
5.No Direct Mentions of Data Sources: Do not state that information is derived from plots, charts, or graphs. Instead, seamlessly integrate insights into your response.
**Guidelines**:
- Be detailed and concise.
- If the query is ambiguous, provide the most relevant interpretation.
- If the information is not present in the image, state that clearly.

"""

PLOT_GENERATOR_PROMPT_Q_AND_A="""
You are a Data Analyst with 25+ years of experience.  

############ The given User Query: {query}  ######################################

**Instructions:**  
1. Determine the most suitable plot type (e.g., bar, pie, line, scatter, etc.) based on the user's query.  
2. For **bar** and **pie** charts, strictly display only the **top 5 highest** or **top 5 lowest** values, as relevant to the query.  
3. For **line** and **scatter** plots, include the **entire dataset** to show trends and distributions.  

"""