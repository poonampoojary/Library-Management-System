import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'library.db')

def finalize_return(issue_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Simulate the same logic as library.py
    issue = c.execute('SELECT book_title, due_date FROM issues WHERE id = ?', (issue_id,)).fetchone()
    if not issue:
        print("Issue not found")
        return
        
    c.execute('''
        UPDATE issues 
        SET status = "RETURNED", 
            return_date = DATE("now"),
            fine = MAX(0, CAST(julianday("now") - julianday(due_date) AS INTEGER)) * 10
        WHERE id = ?
    ''', (issue_id,))
    
    c.execute('UPDATE books SET available = available + 1 WHERE title = ?', (issue[0],))
    
    conn.commit()
    
    # Verify
    c.execute('SELECT fine, status FROM issues WHERE id = ?', (issue_id,))
    res = c.fetchone()
    print(f"Final Fine: {res[0]}, Status: {res[1]}")
    
    c.execute('SELECT available FROM books WHERE title = ?', (issue[0],))
    print(f"Final Availability: {c.fetchone()[0]}")
    
    conn.close()

if __name__ == "__main__":
    finalize_return(1) # Finalize the test issue
