import sqlite3
import faker 
from random import randint, choice

NUMBER_USERS = 30
NUMBER_TASKS = 50

def generate_fake_data():
    fake_data = faker.Faker()

    
    users = [(fake_data.name(), fake_data.unique.email()) for _ in range(NUMBER_USERS)]

    
    statuses = [('new',), ('in progress',), ('completed',)]

    
    tasks = []
    for _ in range(NUMBER_TASKS):
        title = fake_data.sentence(nb_words=5)
        description = fake.text()
        status_id = randint(1, 3)   # бо у нас 3 статуси
        user_id = randint(1, NUMBER_USERS)
        tasks.append((title, description, status_id, user_id))

    return users, statuses, tasks


def prepare_data(fullnames, emails, titles, descriptions, number_users, number_tasks):
    
    users = [(fullnames[i], emails[i]) for i in range(number_users)]

    
    statuses = [('new',), ('in progress',), ('completed',)]

    
    tasks = []
    for i in range(number_tasks):
        title = titles[i]
        description = descriptions[i]
        status_id = randint(1, 3)          
        user_id = randint(1, number_users) 
        tasks.append((title, description, status_id, user_id))

    return users, statuses, tasks

def insert_data_to_db(users, statuses, tasks):
    with sqlite3.connect('tasks.db') as con:
        cur = con.cursor()

       
        sql_users = """INSERT INTO users(fullname, email) VALUES (?, ?)"""
        cur.executemany(sql_users, users)

        
        sql_status = """INSERT INTO status(name) VALUES (?)"""
        cur.executemany(sql_status, statuses)

        
        sql_tasks = """INSERT INTO tasks(title, description, status_id, user_id) VALUES (?, ?, ?, ?)"""
        cur.executemany(sql_tasks, tasks)

        con.commit()

if __name__ == '__main__':
    fake_data = faker.Faker()
    fullnames = [fake_data.name() for _ in range(NUMBER_USERS)]
    emails = [fake_data.unique.email() for _ in range(NUMBER_USERS)]
    titles = [fake_data.sentence(nb_words=5) for _ in range(NUMBER_TASKS)]
    descriptions = [fake_data.text() for _ in range(NUMBER_TASKS)]
    users, statuses, tasks = prepare_data(fullnames, emails, titles, descriptions, NUMBER_USERS, NUMBER_TASKS)
    insert_data_to_db(users, statuses, tasks)
