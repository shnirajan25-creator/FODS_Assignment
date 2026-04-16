# Accept file names from the user
input_file = input("Enter the name of the input file: ")
output_file = input("Enter the name of the output file: ")

try:
    # Try to open the input file in read mode
    with open(input_file, 'r') as infile:
        content = infile.read()  # Read the content of the input file

    # Check if the output file already exists
    try:
        with open(output_file, 'x') as outfile:  # 'x' mode creates a file and fails if it exists
            outfile.write(content)  # Write content to the output file
        print(f"Content has been successfully copied to '{output_file}'.")

    except FileExistsError:
        print(f"Error: The output file '{output_file}' already exists.")

except FileNotFoundError:
    print(f"Error: The input file '{input_file}' does not exist.")

except Exception as e:
    print(f"An unexpected error occurred: {e}")