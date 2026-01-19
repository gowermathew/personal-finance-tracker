import sqlite3

def main():
    conn = sqlite3.connect("finance.db") # Opens connection to db.
    cursor = conn.cursor() # This executes the SQL commands
    
    
    print("---Add Transactions---")
    
    amount = float(input("Amount: ")) 
    tx_type = input("Type (income/expense): ").strip().lower()
    date = input("Date (YYYY-MM-DD): ").strip()
    description = input("Description: ").strip()
    category = input("Category: ").strip()
    
    category_id = None
    if category:
        cursor.execute("SELECT id FROM categories WHERE name = ?", (category,))
        row = cursor.fetchone()
        
        if row:
            category_id = row[0]
        else:
            cursor.execute("INSERT INTO categories (name) VALUES (?)", (category,))
            category_id = cursor.lastrowid
            
    cursor.execute("""
                   INSERT INTO transactions
                   (amount, type, category_id, date, description)
                   VALUES (?, ?, ?, ?, ?) 
                   """, 
                   (amount, tx_type, category_id, date, description))
            
    conn.commit()
    conn.close()
    
    print("Transaction Saved.")
    
if __name__ == "__main__":
    main()