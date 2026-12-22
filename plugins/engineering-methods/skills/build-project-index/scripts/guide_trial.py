"""Small controlled comparison, not a speed or relevance benchmark."""

import sqlite3


def trial():
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE guides(path TEXT, body TEXT);
    INSERT INTO guides VALUES ('archive','calibrate calibrate'),('owner','calibrate'),('old','retired');
    CREATE VIRTUAL TABLE idx USING fts5(body,content='guides');
    INSERT INTO idx(idx) VALUES('rebuild');
    """)

    def hits(word):
        direct = [
            p
            for p, b in db.execute("select path,body from guides")
            if word in b.split()
        ]
        indexed = [
            p
            for (p,) in db.execute(
                "select path from idx join guides g on g.rowid=idx.rowid where idx match ? order by rank",
                (word,),
            )
        ]
        return direct, indexed

    output = {"rank": hits("calibrate")}
    db.executescript(
        "update guides set body='align',path='current' where path='owner';delete from guides where path='old';"
    )
    for phase in ("stale", "rebuilt"):
        for word in ("calibrate", "align", "retired"):
            output[phase + " " + word] = hits(word)
        db.execute("insert into idx(idx) values('rebuild')")
    db.close()
    return output


if __name__ == "__main__":
    for name, (direct, ranked) in trial().items():
        print(name, "scan:", direct, "FTS:", ranked)
