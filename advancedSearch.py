"""
---WELCOME---
Hello, this is a python file that will give some functions for a slightly more advanced search procedure intended for use within a password manager I am making.

It should allow for the basic searching of items using certain words adjacent to the term itself. For example taking the password manager : you want your login credentials for
ChatGPT , but instead type 'AI' and it will return all items with an AI tag. So this could be ChatGPT, and Calude logins.

If possible I may advance this further such that it can look past typos but for a start I think this should provide a fairly user friendly way to search for things. And should be
relativelty quick to implement once an appropriately sized dataset is built
"""

from pathlib import Path

script_dir = Path(__file__).parent
file_path = script_dir / "dataset.txt"

def addNewItem():
    with open("dataset.txt", "w") as f:
        name = input("enter the name of the cite you want to add : ").lower()
        f.write(name.lower())
        f.close()


addNewItem()