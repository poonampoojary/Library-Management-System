import os
import sqlite3
from flask import Flask, render_template, request # type: ignore

app = Flask(__name__)

# Absolute path for database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'library.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    # Automatically update overdue books to make things easy
    try:
        conn.execute("UPDATE issues SET status = 'OVERDUE' WHERE status = 'ISSUED' AND DATE('now', 'localtime') > due_date")
        conn.commit()
    except Exception as e:
        pass
    return conn

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/index')
def index():
    try:
        conn = get_db_connection()
        books = conn.execute('SELECT * FROM books').fetchall()
        conn.close()
        return render_template('index.html', books=books)
    except Exception as e:
        print(f"Error in index: {e}")
        return render_template('index.html', books=[])

@app.route('/admin')
def admin():
    try:
        conn = get_db_connection()
        stats = {
            'books': conn.execute('SELECT COUNT(*) FROM books').fetchone()[0],
            'members': conn.execute('SELECT COUNT(*) FROM members').fetchone()[0],
            'issued': conn.execute('SELECT COUNT(*) FROM issues WHERE status = "ISSUED"').fetchone()[0],
            'overdue': conn.execute('SELECT COUNT(*) FROM issues WHERE status = "OVERDUE"').fetchone()[0]
        }
        recent_activities = conn.execute('SELECT * FROM issues ORDER BY id DESC LIMIT 5').fetchall()
        
        # Fetch overdue books with days late
        overdue_list = conn.execute('''
            SELECT book_title, member_name, due_date, 
                   CAST(julianday('now', 'localtime') - julianday(due_date) AS INTEGER) as days_late 
            FROM issues 
            WHERE status = "OVERDUE" 
            ORDER BY due_date ASC
        ''').fetchall()
        
        conn.close()
        return render_template('adminpage.html', stats=stats, activities=recent_activities, overdue_list=overdue_list)
    except Exception as e:
        print(f"Error in admin: {e}")
        return render_template('adminpage.html', 
                             stats={'books':0, 'members':0, 'issued':0, 'overdue':0}, 
                             activities=[], overdue_list=[])

@app.route('/books')
def books():
    try:
        conn = get_db_connection()
        book_list = conn.execute('SELECT * FROM books').fetchall()
        conn.close()
        return render_template('book.html', books=book_list)
    except Exception as e:
        print(f"Error in books: {e}")
        return render_template('book.html', books=[])

@app.route('/add_book', methods=['POST'])
def add_book():
    try:
        data = request.json
        conn = get_db_connection()
        title = str(data.get('title', '')).upper()
        author = str(data.get('author', '')).upper()
        category = str(data.get('category', '')).upper()
        conn.execute('INSERT INTO books (title, author, category, isbn, quantity, publisher, available) VALUES (?, ?, ?, ?, ?, ?, ?)',
                     (title, author, category, data['isbn'], data['quantity'], 'N/A', data['quantity']))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/update_book', methods=['POST'])
def update_book():
    try:
        data = request.json
        conn = get_db_connection()
        title = str(data.get('title', '')).upper()
        author = str(data.get('author', '')).upper()
        category = str(data.get('category', '')).upper()
        conn.execute('UPDATE books SET title = ?, author = ?, category = ?, isbn = ?, quantity = ? WHERE id = ?',
                     (title, author, category, data['isbn'], data['quantity'], data['id']))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/delete_book', methods=['POST'])
def delete_book():
    try:
        data = request.json
        conn = get_db_connection()
        conn.execute('DELETE FROM books WHERE id = ?', (data['id'],))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/members')
def members():
    try:
        conn = get_db_connection()
        member_list = conn.execute('SELECT * FROM members').fetchall()
        conn.close()
        return render_template('member.html', members=member_list)
    except Exception as e:
        return render_template('member.html', members=[])

@app.route('/add_member', methods=['POST'])
def add_member():
    try:
        data = request.json
        conn = get_db_connection()
        conn.execute('INSERT INTO members (name, email, phone, address, joined_date) VALUES (?, ?, ?, ?, DATE("now", "localtime"))',
                     (str(data.get('name', '')).lower(), data.get('email', ''), data.get('phone', ''), data.get('address', '')))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/update_member', methods=['POST'])
def update_member():
    try:
        data = request.json
        conn = get_db_connection()
        conn.execute('UPDATE members SET name = ?, email = ?, phone = ?, address = ? WHERE id = ?',
                     (str(data.get('name', '')).lower(), data.get('email', ''), data.get('phone', ''), data.get('address', ''), data['id']))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/delete_member', methods=['POST'])
def delete_member():
    try:
        data = request.json
        conn = get_db_connection()
        conn.execute('DELETE FROM members WHERE id = ?', (data['id'],))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/issues')
def issues():
    try:
        conn = get_db_connection()
        issue_list = conn.execute('''
            SELECT id, book_title, author, member_name, issue_date, due_date, return_date, status,
                   CASE 
                       WHEN status = 'OVERDUE' THEN MAX(0, CAST(julianday('now', 'localtime') - julianday(due_date) AS INTEGER)) * 2 
                       ELSE fine 
                   END as fine
            FROM issues
        ''').fetchall()
        book_list = conn.execute('SELECT * FROM books').fetchall()
        conn.close()
        return render_template('issues.html', issues=issue_list, books=book_list)
    except Exception as e:
        return render_template('issues.html', issues=[], books=[])

@app.route('/issue_book', methods=['POST'])
def issue_book():
    try:
        data = request.json
        conn = get_db_connection()
        # Check availability
        book = conn.execute('SELECT available FROM books WHERE title = ?', (data['title'],)).fetchone()
        if not book or book['available'] <= 0:
            return {'status': 'error', 'message': 'Book out of stock'}
            
        # Enforce rule: member cannot borrow another book until the first is returned
        member_name_lower = str(data.get('member', '')).lower()
        active_issues = conn.execute('SELECT COUNT(*) FROM issues WHERE member_name = ? AND status IN ("ISSUED", "OVERDUE")', (member_name_lower,)).fetchone()[0]
        if active_issues > 0:
            return {'status': 'error', 'message': 'Member must return currently issued books before borrowing another.'}

        conn.execute('INSERT INTO issues (book_title, author, member_name, issue_date, due_date, status) VALUES (?, ?, ?, DATE("now", "localtime"), DATE("now", "localtime", "+" || ? || " days"), "ISSUED")',
                     (str(data.get('title', '')).upper(), str(data.get('author', '')).upper(), member_name_lower, data['days']))
        conn.execute('UPDATE books SET available = available - 1 WHERE title = ?', (data['title'],))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/return_book', methods=['POST'])
def return_book():
    try:
        data = request.json
        conn = get_db_connection()
        # Get issue and book info
        issue = conn.execute('SELECT book_title, due_date FROM issues WHERE id = ?', (data['id'],)).fetchone()
        if not issue:
            return {'status': 'error', 'message': 'Issue record not found'}
            
        # SQL for fine calculation: ₹10 per day late
        conn.execute('''
            UPDATE issues 
            SET status = "RETURNED", 
                return_date = DATE("now", "localtime"),
                fine = MAX(0, CAST(julianday("now", "localtime") - julianday(due_date) AS INTEGER)) * 2
            WHERE id = ?
        ''', (data['id'],))
        
        conn.execute('UPDATE books SET available = available + 1 WHERE title = ?', (issue['book_title'],))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/librarians')
def librarians():
    try:
        conn = get_db_connection()
        librarian_list = conn.execute('SELECT * FROM librarians').fetchall()
        conn.close()
        return render_template('librarians.html', librarians=librarian_list)
    except Exception as e:
        return render_template('librarians.html', librarians=[])

@app.route('/add_librarian', methods=['POST'])
def add_librarian():
    try:
        data = request.json
        conn = get_db_connection()
        conn.execute('INSERT INTO librarians (username, email, password, joined_date, last_login) VALUES (?, ?, ?, DATE("now", "localtime"), DATE("now", "localtime"))',
                     (data['username'], data['email'], data['password']))
        conn.commit()
        conn.close()
        return {'status': 'success'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/deactivate_librarian', methods=['POST'])
def deactivate_librarian():
    try:
        data = request.json
        conn = get_db_connection()
        librarian = conn.execute('SELECT * FROM librarians WHERE id = ?', (data['id'],)).fetchone()
        if librarian:
            conn.execute('DELETE FROM librarians WHERE id = ?', (data['id'],))
            conn.commit()
            conn.close()
            return {'status': 'success'}
        conn.close()
        return {'status': 'error', 'message': 'Librarian not found'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/report')
def report():
    try:
        conn = get_db_connection()
        counts = {
            'total_books': conn.execute('SELECT COUNT(*) FROM books').fetchone()[0],
            'total_members': conn.execute('SELECT COUNT(*) FROM members').fetchone()[0],
            'issued_books': conn.execute('SELECT COUNT(*) FROM issues WHERE status = "ISSUED"').fetchone()[0],
            'overdue_books': conn.execute('SELECT COUNT(*) FROM issues WHERE status = "OVERDUE"').fetchone()[0],
            'issues_month': conn.execute('SELECT COUNT(*) FROM issues WHERE strftime("%m", issue_date) = strftime("%m", "now", "localtime")').fetchone()[0],
            'returns_month': conn.execute('SELECT COUNT(*) FROM issues WHERE status = "RETURNED" AND strftime("%m", return_date) = strftime("%m", "now", "localtime")').fetchone()[0]
        }
        conn.close()
        return render_template('report.html', **counts)
    except Exception as e:
        return render_template('report.html', total_books=0, total_members=0, issued_books=0, overdue_books=0, issues_month=0, returns_month=0)

@app.route('/view_report/<report_type>')
def view_report(report_type):
    try:
        conn = get_db_connection()
        title = ''
        headers = []
        rows = []

        if report_type == 'books':
            title = 'All Books Report'
            headers = ['ID', 'Cover', 'Title', 'Author', 'Category', 'ISBN', 'Total', 'Available']
            data = conn.execute('SELECT * FROM books').fetchall()
            rows = [[b['id'], b['image'] if 'image' in b.keys() and b['image'] else '', b['title'], b['author'], b['category'], b['isbn'], b['quantity'], b['available']] for b in data]
        elif report_type == 'members':
            title = 'Members Report'
            headers = ['ID', 'Name', 'Email', 'Phone', 'Join Date']
            data = conn.execute('SELECT * FROM members').fetchall()
            rows = [[m['id'], m['name'], m['email'], m['phone'], m['joined_date']] for m in data]
        elif report_type == 'issued':
            title = 'Issued Books Report'
            headers = ['ID', 'Book', 'Member', 'Issue Date', 'Due Date', 'Status']
            data = conn.execute('SELECT * FROM issues').fetchall()
            rows = [[i['id'], i['book_title'], i['member_name'], i['issue_date'], i['due_date'], i['status']] for i in data]
        elif report_type == 'overdue':
            title = 'Overdue Books Report'
            headers = ['ID', 'Book', 'Member', 'Due Date', 'Fine']
            data = conn.execute('''
                SELECT *, MAX(0, CAST(julianday('now', 'localtime') - julianday(due_date) AS INTEGER)) * 2 as current_fine
                FROM issues WHERE status = "OVERDUE"
            ''').fetchall()
            rows = [[o['id'], o['book_title'], o['member_name'], o['due_date'], '₹' + str(o['current_fine'])] for o in data]

        conn.close()
        return render_template('view_report.html', title=title, headers=headers, rows=rows, report_type=report_type)
    except Exception as e:
        return render_template('view_report.html', title='Error', headers=[], rows=[], report_type=report_type)


@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/user')
def user():
    return render_template('user.html')

@app.route('/user_reg')
def user_reg():
    return render_template('user_reg.html')

@app.route('/admin_login')
def admin_login():
    return render_template('admin_login.html')

@app.route('/forgot_password')
def forgot_password():
    return render_template('forgot_password.html')

if __name__ == '__main__':
    # Force use_reloader=False if running in a certain environment, 
    # but debug=True is usually fine for development.
    app.run(debug=True, port=5000)
