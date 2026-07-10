import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'library.db')

def test_fine():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # 1. Insert an overdue issue (Due 5 days ago)
    c.execute('''
        INSERT INTO issues (book_title, author, member_name, issue_date, due_date, status)
        VALUES ("TWISTED LOVE", "ANA HUANG", "Test Member", DATE("now", "-10 days"), DATE("now", "-5 days"), "ISSUED")
    ''')
    issue_id = c.lastrowid
    
    # 2. Check initial availability of the book
    c.execute('SELECT available FROM books WHERE title = "TWISTED LOVE"')
    avail_before = c.fetchone()[0]
    print(f"Initial Availability: {avail_before}")

    conn.commit()
    conn.close()
    
    print(f"Created overdue issue ID: {issue_id}")
    return issue_id

if __name__ == "__main__":
    test_fine()
