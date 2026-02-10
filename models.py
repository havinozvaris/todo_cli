from database import get_connection
from ai import ai_suggest

def add_task(title: str , details: str=""):
    priority ,est , suggested =ai_suggest(title , details)
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO tasks(title , details , priority , est_minutes , suggested_time)
        VALUES(?,?,?,?,?)                  
""" , (title , details , priority , est , suggested))
        conn.commit()
        return cursor.lastrowid , priority , est , suggested
    
def list_tasks(show_done=False):
    with get_connection() as conn:
        cursor = conn.cursor()

        if show_done:
            cursor.execute("""
                SELECT id, title, priority, est_minutes, suggested_time, is_done, created_at
                FROM tasks
                ORDER BY is_done ASC, id DESC
            """)
        else:
            cursor.execute("""
                SELECT id, title, priority, est_minutes, suggested_time, is_done, created_at
                FROM tasks
                WHERE is_done = 0
                ORDER BY id DESC
            """)

        rows = cursor.fetchall()
        return rows
        
def mark_done(tasks_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET is_done=1 WHERE id = ?" , (tasks_id,))
        conn.commit()
        return cursor.rowcount
    
def delete_tasks(tasks_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (tasks_id,))
        conn.commit()
        return cursor.rowcount
    
def today_plan(total_minutes: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT id , title , priority ,est_minutes
        FROM tasks
        WHERE is_done = 0
        ORDER BY
                CASE priority
                WHEN 'Yüksek' THEN 1
                WHEN 'Orta' THEN 2
                ELSE 3
            END,
            id ASC
""")
        tasks = cursor.fetchall()
    plan = []
    used_time = 0

    for tasks_id , title , pr , est in tasks:
        if used_time + est <= total_minutes:
            plan.append((tasks_id , title , pr , est))
            used_time += est

    return plan , used_time