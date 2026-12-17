def import_batch(db, rows):
    imported = 0
    try:
        for row in rows:
            db.insert(row)
            imported += 1
    finally:
        db.commit()
        db.close()
    return imported
