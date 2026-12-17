"""A local SQLite example. Two buyers read the same version before either writes."""
import sqlite3


def claim(db, buyer, version):
    with db:
        changed = db.execute(
            "UPDATE seats SET holder=?, version=version+1 "
            "WHERE seat='A1' AND holder IS NULL AND version=?",
            (buyer, version),
        ).rowcount
    return changed == 1


def demo():
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE seats (seat TEXT PRIMARY KEY, holder TEXT, version INTEGER)")
        db.execute("INSERT INTO seats VALUES ('A1', NULL, 7)")
        db.commit()
        v1 = db.execute("SELECT version FROM seats WHERE seat='A1'").fetchone()[0]
        v2 = db.execute("SELECT version FROM seats WHERE seat='A1'").fetchone()[0]
        a = claim(db, "A", v1)
        b = claim(db, "B", v2)
        row = db.execute("SELECT holder, version FROM seats WHERE seat='A1'").fetchone()
        return a, b, row
    finally:
        db.close()


if __name__ == "__main__":
    print("Buyer A, buyer B, final seat record", demo())
