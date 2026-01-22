from database import get_db

def checkout_logic():
    db = get_db()
    db.row_factory = None  

    events = db.execute("SELECT fee FROM events").fetchall()

    # Uncomment this line ONLY when you need the crash screenshot (SS2)
    # 1 / 0

    total = 0
    for e in events:
        total += e[0]   # Direct addition instead of while loop

    return total

