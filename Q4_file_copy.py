'''
Program: File Copy Utility
Description: This program reads the contents of a source file and copies them
into a destination file. Both filenames are entered by the user. It uses
try/except to handle errors: it displays an error if the source file does not
exist, and another error if the destination file already exists to prevent
accidental overwriting.
'''

# Get source and destination file names from the user
input_file = input("Enter source filename: ")
output_file = input("Enter destination filename: ")

# Check if the output file already exists before doing anything
try:
    with open(output_file, 'x') as out_f:
        pass  # File created temporarily just to check existence
except FileExistsError:
    print(f"Error: Output file '{output_file}' already exists!")
    exit()

# Read from the source file and write to the destination file
try:
    with open(input_file, 'r') as in_f:
        content = in_f.read()  # Read all content from the source

    with open(output_file, 'w') as out_f:
        out_f.write(content)  # Write the content to the destination

    print(f"File copied successfully to '{output_file}'")

except FileNotFoundError:
    # Handle case where the source file does not exist
    print(f"Error: Input file '{input_file}' does not exist!")

except Exception as e:
    # Catch any other unexpected errors
    print(f"Error: {e}")
