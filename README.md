# Database Normalisation Project

## Overview

This project demonstrates the process of database normalisation from Unnormalised Form (UNF) through to Third Normal Form (3NF) across multiple real-world scenarios.

The project uses Python to:

* Generate raw datasets (UNF)
* Apply normalisation logic (1NF → 3NF)
* Create Entity Relationship Diagrams (ERDs) using Mermaid
* Export both Markdown and rendered image diagrams

The aim is to provide a reproducible and visual approach to understanding database design principles.

---

## Project Structure

```
project/
├── data/
│   ├── raw/                # Generated UNF datasets
│   └── normalised/         # Normalised outputs
├── docs/
│   ├── erd/                # Mermaid ERD markdown files
│   └── rendered_erd/       # Rendered ERD images (PNG)
├── notebooks/
│   ├── normalisation_visualisation.ipynb
│   └── week4_lab.ipynb
├── src/
│   ├── main.py             # Main pipeline entry point
│   ├── config.py           # Project configuration
│   ├── create_raw_datasets.py
│   ├── generate_erd_docs.py
│   ├── normalise_ex01.py
│   ├── normalise_ex02.py
│   ├── normalise_ex03.py
│   └── upload_data_to_sql_server.py
├── requirements.txt
```

---

## Features

* End-to-end normalisation workflow (UNF → 3NF)
* Multiple domains:

  * Customer orders (books)
  * University module registrations
  * Hospital appointments
* Automated ERD generation using Mermaid
* SQL Server integration for data storage
* Reproducible data pipeline

---

## Setup

### 1. Clone the repository

```
git clone <your-repo-url>
cd week4
```

---

### 2. Create and activate a virtual environment

```
python -m venv .venv
.venv\Scripts\activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

## Configuration

Database connection settings are defined in:

```
src/config.py
```

By default:

* Server: `localhost\SQLEXPRESS`
* Database: `Week4Normalisation`

These can be overridden using environment variables:

```
set SQL_SERVER=your_server
set SQL_DATABASE=your_database
```

---

## Usage

Run the full pipeline:

```
python project/src/main.py
```

This will:

1. Generate raw datasets (UNF)
2. Upload data to SQL Server
3. Apply normalisation transformations
4. Generate ERD documentation
5. Export rendered diagrams

---

## Outputs

* Raw datasets: `project/data/raw/`
* Normalised data: `project/data/normalised/`
* ER diagrams (Markdown): `project/docs/erd/`
* ER diagrams (Images): `project/docs/rendered_erd/`

---

## Technologies Used

* Python
* Pandas
* SQLAlchemy
* PyODBC
* Mermaid (for ER diagrams)
* SQL Server Express

---

## Learning Objectives

This project demonstrates:

* Database normalisation principles (1NF, 2NF, 3NF)
* Functional dependency decomposition
* Data modelling using ER diagrams
* Reproducible data pipelines
* Integration between Python and relational databases

---

## Future Improvements

* Automated detection of functional dependencies
* Dynamic schema generation
* CLI interface for selecting exercises
* Support for additional database systems (e.g. PostgreSQL)

---

## Author

Gavin M
