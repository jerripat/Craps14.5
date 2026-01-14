import sqlite3

class PlayGame:
    def __init__(self, conn):
        self.conn = conn

    def roll_data_history(self, die1, die2, score, point):
        c = self.conn.cursor()
        c.execute(
            "INSERT INTO data_history (die1, die2, score, point) VALUES (?, ?, ?, ?)",
            (die1, die2, score, point)
        )
        self.conn.commit()

    def update_point(self, point):
        c = self.conn.cursor()
        c.execute("UPDATE point SET point =?", (point,))
        self.conn.commit()