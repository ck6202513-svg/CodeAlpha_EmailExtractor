
import re
import os

# Input and output file names
input_file = "emails.txt"
output_file = "extracted_emails.txt"


def extract_emails():
    # Check if input file exists
    if not os.path.exists(input_file):
        print("Input file not found!")
        return

    # Read text from the input file
    with open(input_file, "r", encoding="utf-8") as file:
        text = file.read()

    # Regular expression to find email addresses
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # Extract email addresses
    emails = re.findall(pattern, text)

    # Remove duplicate emails
    unique_emails = list(dict.fromkeys(emails))

    # Save emails into the output file
    with open(output_file, "w", encoding="utf-8") as file:
        for email in unique_emails:
            file.write(email + "\n")

    # Display results
    print("\n--- Email Extractor ---")
    print("Emails found:", len(unique_emails))

    for email in unique_emails:
        print(email)

    print("\nEmails saved successfully to", output_file)


# Run the program
if __name__ == "__main__":
    extract_emails()
