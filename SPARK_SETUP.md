# Apache Spark Setup Guide

This project is designed to work with Apache Spark. Due to Java compatibility issues with newer Java versions, you'll need to set up a proper Spark environment.

## Prerequisites

1. **Java 8 or Java 11** (Required for Apache Spark 3.5.2)
2. **Python 3.6+**
3. **Apache Spark 3.5.2**

## Option 1: Using Pre-built Spark Distribution

1. Download Apache Spark 3.5.2 from the official website:
   https://spark.apache.org/downloads.html
   - Choose version: 3.5.2
   - Package type: Pre-built for Apache Hadoop 3.3 and later

2. Extract the archive to a folder (e.g., `C:\spark`)

3. Set environment variables:
   ```bash
   set SPARK_HOME=C:\spark
   set PATH=%PATH%;%SPARK_HOME%\bin
   ```

4. Install Java 8 or Java 11 if not already installed

## Option 2: Using Docker (Recommended)

If you have Docker installed, you can use a pre-configured Spark environment:

1. Pull a Spark Docker image:
   ```bash
   docker pull bitnami/spark:3.5.2
   ```

2. Run the container:
   ```bash
   docker run -d --name spark-master -p 8080:8080 -p 7077:7077 bitnami/spark:3.5.2
   ```

## Option 3: Using Conda

If you have Anaconda or Miniconda:

1. Create a new environment:
   ```bash
   conda create -n spark-env python=3.8 openjdk=11
   conda activate spark-env
   ```

2. Install PySpark:
   ```bash
   pip install pyspark==3.5.2
   ```

## Running the Application

Once you have Spark properly configured:

1. Start the backend:
   ```bash
   python app.py
   ```

2. Start the frontend:
   ```bash
   cd frontend
   python -m http.server 8080
   ```

3. Open your browser to http://localhost:8080

## Troubleshooting

### Java Version Issues

If you encounter Java compatibility issues:
1. Check your Java version: `java -version`
2. Apache Spark 3.5.2 requires Java 8 or 11
3. Newer Java versions (17, 21, 25) may cause compatibility issues

### Memory Issues

If Spark jobs fail due to memory constraints:
```python
spark = SparkSession.builder \
    .appName("Movie Rating Analysis") \
    .master("local[*]") \
    .config("spark.executor.memory", "2g") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()
```

### Network Issues

If you encounter connection issues:
```python
spark = SparkSession.builder \
    .appName("Movie Rating Analysis") \
    .master("local[*]") \
    .config("spark.driver.host", "localhost") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .getOrCreate()
```

## Project Structure

```
├── app.py              # Main Spark application
├── requirements.txt    # Python dependencies
├── SPARK_SETUP.md      # This file
├── frontend/
│   ├── index.html      # Web dashboard
│   ├── styles.css      # Styling
│   └── script.js       # Client-side logic
└── ml-100k/            # MovieLens dataset
    ├── u.data          # User ratings
    ├── u.item          # Movie information
    └── ...             # Other dataset files
```

## Apache Spark Features Used

This project demonstrates several key Apache Spark features:

1. **DataFrames API**: For structured data processing
2. **SQL Functions**: Using built-in functions like `avg()` and `count()`
3. **Joins**: Combining ratings and movie data
4. **Aggregations**: Calculating average ratings and count of ratings
5. **Filtering**: Filtering movies with minimum number of ratings
6. **Sorting**: Ordering results by rating

The application processes the MovieLens 100K dataset to provide:
- Top rated movies (with at least 10 ratings)
- Complete movie list with ratings
- Search functionality by movie title