import time
from analysis.summarization import *
from analysis.comparison import *
from analysis.cleaning import *
from analysis.io_utils import *

def _print_with_dots(message, repeat=3, delay=0.5):
    """
    Prints a message with animated dots for loading effect.

    Args:
        message (str): The base message to print.
        repeat (int): Number of dots to cycle through.
        delay (float): Time in seconds between updates.
    """
    for i in range(repeat):
        dots = '.' * (i % 4)  # cycles between '', '.', '..', '...'
        print(f"{message}{dots}   ", end='\r', flush=True)
        time.sleep(delay)
    time.sleep(0.5)

def main():
    """
    Main function to run the data analysis tool.
    """
    while True:
        try:
            df = read_csv(input_csv_path())
            break
        except Exception as e:
            print(f"Error reading CSV: {e}")
            print("Please try again.")
    _print_with_dots("Loading dataset", repeat=6, delay=0.5)
    _print_with_dots("Cleaning dataset", repeat=6, delay=0.5)
    df = clean_dataset(df)
    print("Dataset is ready for analysis.")
    time.sleep(0.5) 
    while True:
        time.sleep(0.5)
        print("\nSelect analysis type:")
        time.sleep(0.2)
        print("0. Preview dataset")
        time.sleep(0.2)
        print("1. Summarization")
        time.sleep(0.2)
        print("2. Comparison")
        time.sleep(0.2)
        print("3. Exit")
        time.sleep(0.2)
        choice = input("Enter choice (0/1/2/3): ").strip()
        if choice == '0':
            print(df.head())
        elif choice == '1':
            try:
                summarization_interface(df)
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '2':
            try:
                comparison_interface(df)
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

main()