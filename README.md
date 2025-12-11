# Apache Spark Movie Rating Analysis Project

This project analyzes movie ratings from the MovieLens 100K dataset using Apache Spark and provides a web interface to explore the data.

## Features

- View top-rated movies using Spark DataFrames
- Search for movies by title
- Browse all movies with their ratings
- Web dashboard for data visualization
- Demonstrates key Apache Spark features

## Prerequisites

- Java 8 or Java 11 (Required for Apache Spark)
- Python 3.6 or higher
- pip (Python package installer)

## Apache Spark Setup

**Important**: This project requires Apache Spark with a compatible Java version. Please follow the detailed setup instructions in [SPARK_SETUP.md](SPARK_SETUP.md).

Due to Java compatibility issues with newer Java versions, you'll need to:
1. Install Java 8 or Java 11
2. Install Apache Spark 3.5.2
3. Set appropriate environment variables

## Installation

1. Install the required Python packages:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

### Apache Spark Version (Primary)

The main application uses Apache Spark for data processing:

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

**Note**: This requires a proper Spark installation with compatible Java version.

### Fallback Version

If you cannot set up Spark, you can use the simplified version:
```bash
python app_simple.py
```

## Accessing the Web Interface

1. Start the backend server (`python app.py` or `python app_simple.py`)
2. Start the frontend server:
   ```bash
   cd frontend
   python -m http.server 8080
   ```
3. Open your browser to `http://localhost:8080`
4. The dashboard will automatically connect to the backend API

## API Endpoints

- `GET /` - API information
- `GET /ratings` - Top 10 highest rated movies (minimum 10 ratings)
- `GET /movies` - All movies sorted by rating
- `GET /search/<keyword>` - Search movies by title

## Dataset

The project uses the MovieLens 100K dataset which includes:
- 100,000 ratings from 1000 users on 1700 movies
- Demographic information about users
- Genre information about movies

## Project Structure

```
├── app.py              # Main Spark application
├── app_simple.py       # Simplified version without Spark
├── requirements.txt    # Python dependencies
├── SPARK_SETUP.md      # Spark setup guide
├── README.md           # This file
├── frontend/
│   ├── index.html      # Web dashboard
│   ├── styles.css      # Styling
│   └── script.js       # Client-side logic
└── ml-100k/            # MovieLens dataset
    ├── u.data          # User ratings
    ├── u.item          # Movie information
    └── ...             # Other dataset files
```

## Apache Spark Features Demonstrated

This project showcases several key Apache Spark capabilities:

1. **DataFrames API**: Structured data processing with Spark DataFrames
2. **SQL Functions**: Using built-in aggregation functions like `avg()` and `count()`
3. **Joins**: Combining multiple datasets (ratings and movie information)
4. **Aggregations**: Computing statistics across large datasets
5. **Filtering**: Applying conditions to filter data
6. **Sorting**: Ordering results for meaningful presentation

## Troubleshooting

See [SPARK_SETUP.md](SPARK_SETUP.md) for detailed troubleshooting instructions for common Spark-related issues.