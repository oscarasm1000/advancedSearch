"""
---WELCOME---
Hello, this is a python file that will give some functions for a slightly more advanced search procedure intended for use within a password manager I am making.

It should allow for the basic searching of items using certain words adjacent to the term itself. For example taking the password manager : you want your login credentials for
ChatGPT , but instead type 'AI' and it will return all items with an AI tag. So this could be ChatGPT, and Calude logins.

If possible I may advance this further such that it can look past typos but for a start I think this should provide a fairly user friendly way to search for things. And should be
relativelty quick to implement once an appropriately sized dataset is built
"""

from pathlib import Path
import json

script_dir = Path(__file__).parent
file_path = script_dir / "dataset.txt"

def addNewItem():
    site_name = input("Enter site name: ").lower()

    tags_input = input(
        "Enter tags separated by commas: "
    ).lower()

    tags = [tag.strip() for tag in tags_input.split(",")]

    new_entry = {
        "site": site_name,
        "tags": tags
    }

    file_path = Path("dataset.json")

    # Load existing data if present
    if file_path.exists():
        with open(file_path, "r") as f:
            data = json.load(f)
    else:
        data = []

    # Add new entry
    data.append(new_entry)

    # Save updated data
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    print("Item added successfully.")

while True:
    addNewItem()