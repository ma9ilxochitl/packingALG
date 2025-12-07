#!/usr/bin/env python3
"""Fix path separator issues in process_benchmarks.py"""

import re

# Read the file
with open('scripts/process_benchmarks.py', 'r') as f:
    content = f.read()

# Pattern 1: os.path.join(benchmark_directory, output_directory, row["Path"] + "_output.json")
content = re.sub(
    r'os\.path\.join\(\s*benchmark_directory,\s*output_directory,\s*row\["Path"\]\s*\+\s*"_output\.json"\)',
    'normalize_path(benchmark_directory, output_directory, row["Path"].replace("/", os.sep) + "_output.json")',
    content
)

# Pattern 2: os.path.join(data_dir, row["Path"])
content = re.sub(
    r'os\.path\.join\(\s*data_dir,\s*row\["Path"\]\)',
    'normalize_path(data_dir, row["Path"].replace("/", os.sep))',
    content
)

# Pattern 3: os.path.join(data_dir, row["Path"] + "_output.json")
content = re.sub(
    r'os\.path\.join\(\s*data_dir,\s*row\["Path"\]\s*\+\s*"_output\.json"\)',
    'normalize_path(data_dir, row["Path"].replace("/", os.sep) + "_output.json")',
    content
)

# Write back
with open('scripts/process_benchmarks.py', 'w') as f:
    f.write(content)

print("✅ Path normalization applied")
