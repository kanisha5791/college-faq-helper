
from pathlib import Path


def read_faq(path):
    """Turn the FAQ file into a list of sections."""

    file_path = Path(path)

    # Check whether the file exists
    if not file_path.exists():
        print("Error: FAQ file not found!")
        return []

    sections = []

    # Read the FAQ file
    for line in file_path.read_text(encoding="utf-8").splitlines():

        if line.startswith("## "):
            sections.append({
                "title": line[3:].strip(),
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line.strip()).strip()

    return sections


# Read FAQ file
sections = read_faq("data/faq.md")

# Display FAQ sections
if sections:

    for number, section in enumerate(sections, start=1):
        print(number, section["title"])

    print()

    # Display first answer
    if sections[0]["text"]:
        print("First answer:", sections[0]["text"])
    else:
        print("First section has no answer.")

else:
    print("No FAQ sections found!")
    print("Please check data/faq.md")
