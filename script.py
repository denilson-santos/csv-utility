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
  clean_dirs=True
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
    first_chunk = True
    total_rows = 0
    
    try:
      for chunk_num, chunk in enumerate(pd.read_csv(
        input_file, 
        sep=input_delimiter, 
        chunksize=chunk_size
      ), 1):  
        if first_chunk:
          chunk.to_csv(output_file, sep=output_delimiter, index=False, mode='w')
          first_chunk = False
        else:
          chunk.to_csv(output_file, sep=output_delimiter, index=False, mode='a', header=False)
        
        total_rows += len(chunk)
        print(f"  Chunk {chunk_num}: {len(chunk)} rows processed")
      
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
  parser = argparse.ArgumentParser(description='Changes CSV file delimiter in chunks')
  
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
    default=';', 
    help='New desired delimiter (default: ";")'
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
  
  args = parser.parse_args()
  
  change_csv_delimiter(
    input_dir=args.input_dir,
    output_dir=args.output_dir,
    input_delimiter=args.input_delimiter,
    output_delimiter=args.output_delimiter,
    chunk_size=args.chunk_size,
    clean_dirs=not args.no_clean
  )

if __name__ == '__main__':
  main()
