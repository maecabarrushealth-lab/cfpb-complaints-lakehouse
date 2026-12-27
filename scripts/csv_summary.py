from pathlib import Path
from csv import reader
import sys


def summarize_csv(file_path: str):
    """
    Summarizes the contents of a CSV file.
    1: list the csv file in the path
    2: read the csv file and count the number of rows when the csv file included header
    """
    with open(file_path,'r') as csv_path_read: 
        csv_content_iterator = reader(csv_path_read)
        next(csv_content_iterator)
        return sum(1 for _ in csv_content_iterator)


def __main__():
    # Example usage
    """
    1: get the argv from the script as the folder path
    2: list the csv file in the folder path
    3: read the csv file and count the number of rows when the csv file included
    """

    folder_path = Path(sys.argv[1])


    #list all the csv files in the folder path 
    # csv_files = list(folder_path.glob("*.csv"))
    print(f"Folder path: {folder_path}")

    if not folder_path.is_dir():

        echo $?
        sys.exit(f"Error {sys.argv[1]} does not existed")
        
    total_rows = 0 
    for csv_file_path in Path.glob(folder_path,"*.csv"):
        # print(f"File path: {csv_file_path}")
        row_count = summarize_csv(csv_file_path.as_posix()) # I also not farmilar with as_posix function 
        print(f"File name: {csv_file_path}, Row count: {row_count}")
        total_rows += row_count

    print(f"Total rows: {total_rows}")

if __name__ == "__main__":
    __main__()