# DuckDB AWS Lambda Function

This project provides an AWS Lambda function powered by [DuckDB](https://duckdb.org/) for serverless analytics, packaged and deployed using AWS SAM (Serverless Application Model).

# DuckDB AWS Lambda Project

This project provides an AWS Lambda function that utilizes DuckDB for serverless analytics and data processing.

## Project Structure

```
.gitignore                # Git ignore rules
lambda_function.py        # Main Lambda function source code
LICENSE                   # License file
README.md                 # Project documentation
samconfig.toml            # AWS SAM CLI configuration
template.yml              # AWS SAM template for deployment
.aws-sam/                 # AWS SAM build artifacts
duckdb/                   # Python virtual environment for DuckDB
DuckDBLayerSource/        # Lambda Layer source for DuckDB dependencies
```

## Getting Started

### Prerequisites

- Python 3.11
- AWS CLI
- AWS SAM CLI

### Setup

1. **Create and activate the virtual environment:**
   ```sh
   python3.11 -m venv duckdb
   source duckdb/bin/activate
   ```

2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Build the SAM application:**
   ```sh
   sam build
   ```

4. **Deploy the SAM application:**
   ```sh
   sam deploy --guided
   ```

## Lambda Function

The main Lambda function is implemented in [`lambda_function.py`](lambda_function.py).

## DuckDB Layer

The DuckDB Python package and related dependencies are included as a Lambda Layer in [`DuckDBLayerSource/python/`](DuckDBLayerSource/python/).

## License

See [`LICENSE`](LICENSE) for details.