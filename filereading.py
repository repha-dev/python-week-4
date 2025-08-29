try:
    # Set the filename directly
    filename = "notes.txt"

    # Open the file in read mode
    with open(filename, "r") as file:
        content = file.read()

    # Modify the content (convert to uppercase)
    modified_content = content.upper()

    # Save the modified content into a new file
    with open("modified_notes.txt", "w") as new_file:
        new_file.write(modified_content)

    print("✅ File modified successfully!")
    print("🔹 Original file: notes.txt")
    print("🔹 New file created: modified_notes.txt")

except FileNotFoundError:
    print("❌ Error: 'notes.txt' was not found. Please make sure the file exists.")
except PermissionError:
    print("⚠️ Error: You don't have permission to read or write this file.")
except Exception as e:
    print(f"⚡ Unexpected Error: {e}")
