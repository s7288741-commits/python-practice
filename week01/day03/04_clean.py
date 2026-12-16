
text = input("Enter text with extra spaces: ")

cleaned_text = text.strip()
result = cleaned_text.replace(" ", "-")

print("Cleaned text:", result)
