import sqlite3

from config import path_db
from db import queries

def init_db():
    conn = sqlite3.connect(path_db) #connection to db
    cursor = conn.cursor()    #db ga sql zaprostordu jetkiruuchu
    cursor.execute(queries.tasks_table)
    #cursor.execute("SELECT * FROM tasks")#str katary kabyl algany uchun myntip jazuu sunushtalbait
    conn.commit() #ozgoruunu saktait
    conn.close()

def add_task(task):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()   
    cursor.execute(queries.insert_task, (task, ))
    conn.commit() 
    task_id = cursor.lastrowid
    conn.close()
    return task_id

def update_task(task_id, new_task):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()   
    cursor.execute(queries.update_task, (new_task, task_id))
    conn.commit() 
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()   
    cursor.execute(queries.delete_task, (task_id, ))
    conn.commit() 
    conn.close()
