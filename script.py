import pandas as pd
import os
import glob
import argparse
from datetime import datetime

def change_csv_delimiter(
  input_dir="data/input", 
  output_dir="data/output", 
  input_delimiter=",", 
  output_delimiter=";", 
  chunk_size=1000, 
  clean_dirs=True,
  split_rows=None
):
  """
  Changes CSV file delimiter by processing in chunks
  
  Args:
    input_dir: Directory with input CSV files
    output_dir: Directory to save processed files
    input_delimiter: Current file delimiter (default: ',')
    output_delimiter: New desired delimiter (default: ';')
    chunk_size: Chunk size for processing (default: 1000)
    clean_dirs: Whether to clean directories before/after (default: True)
    split_rows: Split output into multiple files with N rows each (optional)
  """
  os.makedirs(input_dir, exist_ok=True)
  os.makedirs(output_dir, exist_ok=True)
  
  input_files = sorted(glob.glob(os.path.join(input_dir, '*.csv')))
  if len(input_files) == 0:
    print(f"No CSV files found in {input_dir}")
    return
  
  if clean_dirs:
    print(f"Cleaning output directory: {output_dir}")
    for file in glob.glob(os.path.join(output_dir, '*')):
      os.remove(file)
  
  print(f"Processing {len(input_files)} file(s)...")
  print(f"Input delimiter: '{input_delimiter}'")
  print(f"Output delimiter: '{output_delimiter}'")
  print(f"Chunk size: {chunk_size}")
  
  for input_file in input_files:
    print(f"\nProcessing file: {input_file}...")
    base_name = os.path.basename(input_file)
    output_file = os.path.join(output_dir, base_name)
    total_rows = 0
    
    try:
      file_counter = 1
      rows_in_current_file = 0
      current_output_file = output_file
      first_chunk = True
      
      if split_rows:
        base_name_no_ext = os.path.splitext(base_name)[0]
        current_output_file = os.path.join(output_dir, f"{base_name_no_ext}_part_{file_counter}.csv")
      
      for chunk_num, chunk in enumerate(pd.read_csv(
        input_file, 
        sep=input_delimiter, 
        chunksize=chunk_size,
        on_bad_lines='warn'
      ), 1):
        
        if split_rows and rows_in_current_file + len(chunk) > split_rows and rows_in_current_file > 0:
          print(f"  ✓ Part {file_counter} saved: {rows_in_current_file} rows")
          file_counter += 1
          rows_in_current_file = 0
          first_chunk = True
          current_output_file = os.path.join(output_dir, f"{base_name_no_ext}_part_{file_counter}.csv")
        
        if first_chunk:
          chunk.to_csv(current_output_file, sep=output_delimiter, index=False, mode='w')
          first_chunk = False
        else:
          chunk.to_csv(current_output_file, sep=output_delimiter, index=False, mode='a', header=False)
        
        total_rows += len(chunk)
        rows_in_current_file += len(chunk)
        print(f"  Chunk {chunk_num}: {len(chunk)} rows processed")
      
      if split_rows:
        print(f"  ✓ Part {file_counter} saved: {rows_in_current_file} rows")
        print(f"  ✓ File split into {file_counter} part(s), {total_rows} total rows")
      else:
        print(f"  ✓ File processed: {total_rows} total rows")
        
    except Exception as e:
      print(f"  ✗ Error processing {input_file}: {str(e)}")
      continue
  
  if clean_dirs:
    print(f"\nCleaning input directory: {input_dir}")
    for file in input_files:
      os.remove(file)
  
  print(f"\nProcessing completed! Files saved in {output_dir}/")

def main():
  parser = argparse.ArgumentParser(description='CSV Utility: Change delimiters and/or split CSV files')
  
  parser.add_argument(
    '--input-dir', 
    default='data/input', 
    help='Directory with input CSV files (default: data/input)'
  )
  parser.add_argument(
    '--output-dir', 
    default='data/output', 
    help='Directory for processed files (default: data/output)'
  )
  parser.add_argument(
    '--input-delimiter', 
    default=',',
    help='Current file delimiter (default: ",")'
  )
  parser.add_argument(
    '--output-delimiter', 
    default=None, 
    help='New desired delimiter (if you want to change it)'
  )
  parser.add_argument(
    '--chunk-size', 
    type=int, 
    default=1000, 
    help='Chunk size for processing (default: 1000)'
  )
  parser.add_argument(
    '--no-clean', 
    action='store_true', 
    help='Do not clean directories before/after processing'
  )
  parser.add_argument(
    '--split-rows', 
    type=int, 
    default=None, 
    help='Split output into multiple files with N rows each (optional)'
  )
  
  args = parser.parse_args()
  
  delimiter_change_requested = args.output_delimiter is not None and args.output_delimiter != args.input_delimiter
  split_requested = args.split_rows is not None
  
  if not delimiter_change_requested and not split_requested:
    parser.error(
      "\n❌ No operation specified! You must provide at least one of:\n"
      "  • --output-delimiter <delim>  (to change delimiter)\n"
      "  • --split-rows <N>            (to split files)\n\n"
      "Examples:\n"
      "  python3 script.py --output-delimiter '|'                      # Change delimiter\n"
      "  python3 script.py --split-rows 1000000                        # Split only\n"
      "  python3 script.py --output-delimiter '|' --split-rows 500000  # Both\n"
    )
  
  if args.output_delimiter is None:
    args.output_delimiter = args.input_delimiter
    print("🔀 Mode: SPLIT ONLY (keeping delimiter)")
  elif delimiter_change_requested and split_requested:
    print("🔀 Mode: DELIMITER CHANGE + SPLIT")
  elif delimiter_change_requested:
    print("🔀 Mode: DELIMITER CHANGE")
  
  print()
  
  change_csv_delimiter(
    input_dir=args.input_dir,
    output_dir=args.output_dir,
    input_delimiter=args.input_delimiter,
    output_delimiter=args.output_delimiter,
    chunk_size=args.chunk_size,
    clean_dirs=not args.no_clean,
    split_rows=args.split_rows
  )

if __name__ == '__main__':
  main()
