

def main():
    input_file = input("Enter the name of the file to read: ")
    output_file = "output.txt" 
    try:
        with open(input_file, "r") as f:
            content = f.read()
        lines = content.splitlines()
        modified_lines = [f"{i+1}: {line.upper()}" for i, line in enumerate(lines)]
        modified_content = "\n".join(modified_lines)
        with open(output_file, "w") as f:
            f.write(modified_content)
    except FileNotFoundError:
        print(" Error: The file you entered does not exist.")
    except PermissionError:
        print(" Error: Permission denied when trying to read the file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")
if __name__ == "__main__":
    main()
