import argparse
import csv
import sys
import re

def parse_doxygen_log(log_file_path):
    """
    Parses a Doxygen warning log file and outputs CSV data.

    Args:
        log_file_path (str): The path to the Doxygen warning log file.
    """
    
    # It handles file paths that may contain colons (e.g., C:\...)
    log_pattern = re.compile(r'^(.*):(\d+):\s*(.*)$')
    
    # Use standard output for the CSV file
    csv_writer = csv.writer(sys.stdout)
    csv_writer.writerow(['Line', 'File', 'Message'])

    try:
        with open(log_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                match = log_pattern.match(line.strip())
                if match:
                    file_path, line_num, message = match.groups()
                    csv_writer.writerow([line_num, file_path, message])
    except FileNotFoundError:
        print(f"Error: The file '{log_file_path}' was not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Doxygen Log Parser to CSV")
    parser.add_argument("logfile", help="Path to the Doxygen warnings log file.")
    args = parser.parse_args()
    
    parse_doxygen_log(args.logfile)