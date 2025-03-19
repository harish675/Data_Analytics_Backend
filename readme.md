# Project Overview

This project is a data analysis and visualization application built using FastAPI, MongoDB, and PostgreSQL. It focuses on generating insights from datasets, creating visualizations, and providing recommendations based on the analysis.

## Table of Contents

- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Key Features](#key-features)
- [Setup Instructions](#setup-instructions)
- [Usage](#usage)
- [Error Handling](#error-handling)
- [Contributing](#contributing)

## Technologies Used

- **FastAPI**: A modern web framework for building APIs with Python 3.6+ based on standard Python type hints.
- **MongoDB**: A NoSQL database for storing generated data history.
- **PostgreSQL**: A relational database for structured data storage.
- **Pandas**: For data manipulation and analysis.
- **Pydantic**: For data validation and settings management using Python type annotations.
- **OpenAI API**: For generating insights and recommendations using AI.

## Project Structure

- **`app.py`** - Main application entry point.
- **`config/`** - Configuration settings.
  - `config.py` - Stores configuration variables.
- **`lib/`** - Core library and helper functions.
  - `db/` - Database connections.
    - `mongodb.py` - Handles MongoDB interactions.
    - `postgresdb.py` - Handles PostgreSQL interactions.
  - `llm.py` - Large Language Model-related utilities.
  - `prompts.py` - Stores prompt templates.
  - `response_handler.py` - Handles API responses.
- **`modules/`** - Application modules.
  - `gennerated_data/` - Handles generated data history.
    - `gennerated_data_history_repository.py` - Data access layer.
    - `gennerated_data_history_router.py` - API router.
  - `insert_table_data/` - Handles inserting table data.
    - `insert_table_data_repository.py` - Repository logic.
  - `retrieval/` - Handles data retrieval.
    - `retrieve_router.py` - API router for retrieval.
- **`router.py`** - Main router handling API routes.
- **`utility/`** - Utility functions.
  - `db_utils.py` - Database helper functions.
  - `file_utils.py` - File handling utilities.
  - `logger.py` - Logging setup and utilities.

This structure provides a modular approach to organizing the codebase, ensuring clarity and maintainability. 🚀  



## Key Features

- **Data Ingestion**: Ability to read and validate data from various file formats (CSV, Excel).
- **Data Analysis**: Generate insights and recommendations based on the provided datasets.
- **Visualization**: Create plots and charts to visualize data trends and patterns.
- **Error Handling**: Comprehensive error handling for database operations and data processing.
- **API Endpoints**: Expose functionality through RESTful API endpoints for easy integration.

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables in a `.env` file based on the provided `.env.example`.

5. Run the application:
   ```bash
   uvicorn src.app:app --reload
   ```

## Usage

- Access the API documentation at `http://localhost:8000/docs` after running the application.
- Use the endpoints to upload data, retrieve analysis results, and get visualizations.

## Error Handling

The application includes error handling for database operations and unexpected exceptions. Errors are logged, and appropriate responses are returned to the client.

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request for any enhancements or bug fixes.