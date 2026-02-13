import os
import datetime

def create_daily_journal():
    """
    Creates a new daily journal file based on the current date.
    """
    today = datetime.date.today()
    year = today.strftime("%Y")
    month = today.strftime("%m")
    day_str = today.strftime("%Y-%m-%d")
    
    # Path construction - assuming script is run from project root or skills/
    # We find the root based on the location of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    
    journal_dir = os.path.join(root_dir, "10-Journal", year, month)
    journal_file = os.path.join(journal_dir, f"{day_str}.md")
    
    # Ensure directory exists
    os.makedirs(journal_dir, exist_ok=True)
    
    # Check if file exists
    if os.path.exists(journal_file):
        print(f"Journal for {day_str} already exists.")
        return

    # Template content
    content = f"""# {day_str} Daily Log

## 📝 Log
- New day initialized.

## ✅ Completed
- [ ]
"""
    
    try:
        with open(journal_file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Successfully created journal: {journal_file}")
    except Exception as e:
        print(f"Error creating journal: {e}")

if __name__ == "__main__":
    create_daily_journal()
