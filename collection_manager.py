import sqlite3
import sys

DB_NAME = "collection.db"

def connect_db():
    """Connects to the SQLite database and returns the connection object."""
    conn = sqlite3.connect(DB_NAME)
    # Enable foreign keys
    conn.execute("PRAGMA foreign_keys = 1")
    return conn

def init_db():
    """Initializes the database with necessary tables and sample data if empty."""
    conn = connect_db()
    cursor = conn.cursor()

    # Create genres table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS genres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        )
    """)

    # Create items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            type TEXT NOT NULL,
            year INTEGER,
            rating INTEGER,
            genre_id INTEGER,
            status TEXT DEFAULT 'Unread/Unwatched',
            FOREIGN KEY (genre_id) REFERENCES genres (id) ON DELETE SET NULL
        )
    """)

    # Insert sample genres if none exist
    cursor.execute("SELECT COUNT(*) FROM genres")
    if cursor.fetchone()[0] == 0:
        sample_genres = [('Science Fiction',), ('Fantasy',), ('Non-Fiction',), ('Action',), ('Drama',)]
        cursor.executemany("INSERT INTO genres (name) VALUES (?)", sample_genres)
        conn.commit()

    conn.close()

def add_item(title, type_, year, rating, genre_name, status):
    """Adds a new item to the collection."""
    conn = connect_db()
    cursor = conn.cursor()

    # Find or insert genre
    cursor.execute("SELECT id FROM genres WHERE name = ?", (genre_name,))
    genre_row = cursor.fetchone()
    if genre_row:
        genre_id = genre_row[0]
    else:
        cursor.execute("INSERT INTO genres (name) VALUES (?)", (genre_name,))
        genre_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO items (title, type, year, rating, genre_id, status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (title, type_, year, rating, genre_id, status))
    
    conn.commit()
    conn.close()
    print(f"Added '{title}' successfully.")

def view_items():
    """Displays all items in the collection using a JOIN with genres."""
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT items.id, items.title, items.type, items.year, items.rating, genres.name, items.status
        FROM items
        LEFT JOIN genres ON items.genre_id = genres.id
        ORDER BY items.id ASC
    """)
    rows = cursor.fetchall()

    if not rows:
        print("Your collection is empty.")
    else:
        print(f"{'ID':<4} | {'Title':<25} | {'Type':<10} | {'Year':<6} | {'Rating':<6} | {'Genre':<15} | {'Status':<15}")
        print("-" * 95)
        for row in rows:
            print(f"{row[0]:<4} | {row[1]:<25} | {row[2]:<10} | {row[3]:<6} | {row[4]:<6} | {str(row[5]):<15} | {row[6]:<15}")

    conn.close()

def update_item_status(item_id, new_status):
    """Updates the status of a specific item."""
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE items SET status = ? WHERE id = ?", (new_status, item_id))
    if cursor.rowcount > 0:
        print(f"Item {item_id} status updated to '{new_status}'.")
    else:
        print(f"No item found with ID {item_id}.")
        
    conn.commit()
    conn.close()

def delete_item(item_id):
    """Deletes an item from the collection."""
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
    if cursor.rowcount > 0:
        print(f"Item {item_id} deleted.")
    else:
        print(f"No item found with ID {item_id}.")
        
    conn.commit()
    conn.close()

def search_items(keyword):
    """Searches for items by title or genre using LIKE."""
    conn = connect_db()
    cursor = conn.cursor()

    search_term = f"%{keyword}%"
    cursor.execute("""
        SELECT items.id, items.title, items.type, items.year, items.rating, genres.name, items.status
        FROM items
        LEFT JOIN genres ON items.genre_id = genres.id
        WHERE items.title LIKE ? OR genres.name LIKE ?
    """, (search_term, search_term))
    
    rows = cursor.fetchall()
    if not rows:
        print(f"No results found for '{keyword}'.")
    else:
        print(f"{'ID':<4} | {'Title':<25} | {'Type':<10} | {'Year':<6} | {'Rating':<6} | {'Genre':<15} | {'Status':<15}")
        print("-" * 95)
        for row in rows:
            print(f"{row[0]:<4} | {row[1]:<25} | {row[2]:<10} | {row[3]:<6} | {row[4]:<6} | {str(row[5]):<15} | {row[6]:<15}")
            
    conn.close()

def main():
    init_db()
    while True:
        print("\n--- Book/Movie Collection Manager ---")
        print("1. View all items")
        print("2. Add new item")
        print("3. Update item status")
        print("4. Delete item")
        print("5. Search items")
        print("6. Exit")
        
        choice = input("Select an option (1-6): ")
        print("")
        
        if choice == '1':
            view_items()
        elif choice == '2':
            title = input("Enter title: ")
            type_ = input("Enter type (Book/Movie): ")
            try:
                year = int(input("Enter release year: "))
                rating = int(input("Enter rating (1-10): "))
            except ValueError:
                print("Year and rating must be numbers.")
                continue
            genre = input("Enter genre: ")
            status = input("Enter status (e.g., Read, Watched, Unread): ")
            add_item(title, type_, year, rating, genre, status)
        elif choice == '3':
            try:
                item_id = int(input("Enter item ID to update: "))
            except ValueError:
                print("ID must be a number.")
                continue
            new_status = input("Enter new status: ")
            update_item_status(item_id, new_status)
        elif choice == '4':
            try:
                item_id = int(input("Enter item ID to delete: "))
            except ValueError:
                print("ID must be a number.")
                continue
            delete_item(item_id)
        elif choice == '5':
            keyword = input("Enter search keyword (title or genre): ")
            search_items(keyword)
        elif choice == '6':
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
