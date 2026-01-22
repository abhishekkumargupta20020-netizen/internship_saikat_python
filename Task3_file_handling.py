try:
    with open("sample.txt", "r") as file:
        content = file.read()

    updated_content = content.replace("Python", "Python Programming")

    with open("sample.txt", "w") as file:
        file.write(updated_content)

    print("File updated successfully.")

except FileNotFoundError:
    print("File not found.")
except Exception as e:
    print("Error:", e)
