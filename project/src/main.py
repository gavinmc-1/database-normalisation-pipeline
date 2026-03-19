from create_raw_datasets import create_raw_datasets
from upload_data_to_sql_server import upload_all_raw_data
from normalise_ex01 import normalise_ex01
from normalise_ex02 import normalise_ex02
from normalise_ex03 import normalise_ex03
from generate_erd_docs import generate_erd_docs


def main() -> None:
    print("Step 1: Creating raw CSV datasets...")
    create_raw_datasets()

    print("\nStep 2: Uploading raw data to SQL Server...")
    upload_all_raw_data()

    print("\nStep 3: Normalising Exercise 1...")
    normalise_ex01()

    print("\nStep 4: Normalising Exercise 2...")
    normalise_ex02()

    print("\nStep 5: Normalising Exercise 3...")
    normalise_ex03()

    print("\nStep 6: Generating ERD documentation...")
    generate_erd_docs()

    print("\nAll processes completed successfully.")


if __name__ == "__main__":
    main()