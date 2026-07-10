import sqlite3

def init_db():
    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    # Create Tables
    c.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            image TEXT,
            category TEXT,
            isbn TEXT,
            quantity INTEGER DEFAULT 1,
            publisher TEXT,
            available INTEGER DEFAULT 1
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            phone TEXT,
            address TEXT,
            joined_date TEXT,
            status TEXT DEFAULT 'Active'
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_title TEXT,
            author TEXT,
            member_name TEXT,
            issue_date TEXT,
            due_date TEXT,
            return_date TEXT,
            status TEXT,
            fine INTEGER DEFAULT 0
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS librarians (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL,
            status TEXT DEFAULT 'Active',
            joined_date TEXT
        )
    ''')
    
    # Check if data exists, if not, seed it
    c.execute('SELECT count(*) FROM books')
    if c.fetchone()[0] == 0:
        print("Seeding Books...")
        books = [
            ("ONE INDIAN GIRL", "CHETAN BHAGAT", "https://www.chetanbhagat.com/wp-content/uploads/Front.jpg", "Fiction", "9781234567890", 5, "Rupa", 5),
            ("ONE ARRANGE MARRIAGE MURDER", "CHETAN BHAGAT", "https://www.apnibook.in/wp-content/uploads/2023/09/1-arranged-marriage.jpg", "Fiction", "9781234567891", 3, "Westland", 3),
            ("TWISTED LOVE", "ANA HUANG", "https://cdn01.sapnaonline.com/product_media/9780349434278/md_9780349434278_080820241012087.jpg", "Romance", "9781234567892", 4, "Publisher X", 4),
            ("TWISTED HATE", "ANA HUANG", "https://m.media-amazon.com/images/I/619o9Ii2MIL._AC_UF1000,1000_QL80_.jpg", "Romance", "9781234567893", 2, "Publisher Y", 2),
            ("TWISTED LIES", "ANA HUANG", "https://m.media-amazon.com/images/I/61HzwJ4OmCL._AC_UF1000,1000_QL80_.jpg", "Romance", "9781234567894", 6, "Publisher Z", 6),
            ("FEW THINGS LEFT UNSAID", "sudeep nagarkar", "https://m.media-amazon.com/images/I/715N+w+bO3L._AC_UF1000,1000_QL80_.jpg", "Romance", "9781234567895", 3, "Srishti", 3),
            ("SHE SWIPPED RIGHT INTO MY HEART", "sudeep nagarkar", "https://m.media-amazon.com/images/I/61Pe8u6u2wS._AC_UF1000,1000_QL80_.jpg", "Romance", "9781234567896", 4, "Penguin", 4)
        ]
        c.executemany('INSERT INTO books (title, author, image, category, isbn, quantity, publisher, available) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', books)

    c.execute('SELECT count(*) FROM members')
    if c.fetchone()[0] == 0:
        print("Seeding Members...")
        members = [
            ("Poonam Code", "codinglifestyle@gmail.com", "9998887776", "Mumbai, India", "2025-07-12", "Active")
        ]
        c.executemany('INSERT INTO members (name, email, phone, address, joined_date, status) VALUES (?, ?, ?, ?, ?, ?)', members)

    conn.commit()
    conn.close()
    print("Database Initialized Successfully.")

if __name__ == "__main__":
    init_db()
