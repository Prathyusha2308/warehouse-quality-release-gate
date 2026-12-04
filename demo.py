import sqlite3

def publish(db, rows):
    with db:
        db.execute("delete from staging")
        db.executemany("insert into staging values (?,?)", rows)
        bad = db.execute("""
          select id from staging group by id
          having count(*) != 1 or min(units) < 0 or count(units) != count(*)
        """).fetchall()
        if not rows or bad:
            raise ValueError(f"Quality gate rejected IDs: {bad}")
        db.execute("delete from published")
        db.execute("insert into published select * from staging")

with sqlite3.connect(":memory:") as db:
    db.executescript("create table staging(id text not null, units integer); "
                     "create table published(id text primary key, units integer not null);")
    publish(db, [('A',2)])
    try:
        publish(db, [('B',4),('B',5),('C',-1)])
    except ValueError as error:
        assert set(error.args[0].split("'")[1::2]) == {'B','C'}
    else:
        raise AssertionError("Expected bad batch to fail")
    assert db.execute("select * from published").fetchall() == [('A',2)]
    publish(db, [('B',4)])
    assert db.execute("select * from published").fetchall() == [('B',4)]
    print("Rejected duplicate B and negative C. Preserved prior snapshot and published corrected batch.")
