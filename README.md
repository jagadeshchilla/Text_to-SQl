# Gemini SQL Query Generator

A Streamlit application that converts natural language questions into SQL queries using Google's Gemini AI model.

## Overview

This application allows users to input questions in plain English and receive SQL query results from a student database. The application uses Google's Gemini AI model to generate SQL queries based on natural language input.

## Features

- Natural language to SQL conversion
- Interactive Streamlit web interface
- SQLite database integration
- Student records management

## Database Schema

The `STUDENT` table contains the following columns:
- `NAME` (VARCHAR): Student name
- `CLASS` (VARCHAR): Course or class name
- `SECTION` (VARCHAR): Section identifier
- `MARKS` (INT): Student marks/score

## Prerequisites

- Python 3.7+
- Google API key for Gemini AI

## Installation

1. Clone the repository or download the project files
2. Navigate to the project directory
3. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up your Google API key:
   - Create a `.env` file in the project root
   - Add your API key: `GOOGLE_API_KEY=your_api_key_here`

## Setup Database

Run the SQL setup script to create and populate the student database:
```bash
python sql.py
```

## Usage

1. Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. Open your browser and navigate to the provided local URL
3. Enter your question in natural language (e.g., "How many students are in Data Science class?")
4. Click Submit to generate and execute the SQL query
5. View the results displayed on the screen

## Example Questions

- "How many students are there in the Data Science class?"
- "Show me all students with marks above 90"
- "What are the names of students in section A?"
- "How many entries of records are present?"

## Project Structure

```
project2/
├── app.py              # Main Streamlit application
├── sql.py              # Database setup and initialization
├── requirements.txt    # Python dependencies
├── students.db         # SQLite database file
├── .env               # Environment variables (API key)
└── README.md          # This file
```

## Technologies Used

- **Streamlit**: Web application framework
- **Google Gemini AI**: Natural language processing
- **SQLite**: Database management
- **Python**: Programming language
- **python-dotenv**: Environment variable management

## Configuration

The application uses the Gemini model `models/gemma-3-27b-it` for generating SQL queries. The prompt is configured to understand the student database schema and generate appropriate SQL queries.
