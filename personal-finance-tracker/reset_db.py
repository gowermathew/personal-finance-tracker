import sqlite3

def main():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()
    
    confirm = input("This will delete ALL transactions and categories.\n"
                    "Type DELETE to confirm: ")
    
    if confirm != "DELETE":
        print("Cancelled.")
        return
    
    cursor.execute("DELETE FROM transactions;")
    cursor.execute("DELETE FROM categories;")
    
    conn.commit()
    conn.close()
    
    print("All data deleted. Tables preserved.")
    
if __name__ == "__main__":
    main()
 