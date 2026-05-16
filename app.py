'''
-- CREATE TABLE
CREATE TABLE users (
    id     SERIAL PRIMARY KEY,
    name   VARCHAR(100) NOT NULL,
    email  VARCHAR(100) UNIQUE NOT NULL,
    age    INTEGER
);

-- INSERT
INSERT INTO users (name, email, age) VALUES
    ('Alice', 'alice@example.com', 28),
    ('Bob',   'bob@example.com',   34),
    ('Carol', 'carol@example.com', 25);
    
'''

'''
import psycopg2
 
# Neon connection string
# neon.tech → Project → Connection Details → Connection String
CONNECTION_STRING = "postgresql://user:password@host/dbname?sslmode=require"
 
try:
    conn = psycopg2.connect(CONNECTION_STRING)
    print("✅ Connected to Neon successfully!")
    conn.close()
 
except Exception as e:
    print(f"❌ Connection failed: {e}")

'''


'''
import psycopg2
from psycopg2.extras import RealDictCursor
 
CONNECTION_STRING = "postgresql://user:password@host/dbname?sslmode=require"
 
conn = psycopg2.connect(CONNECTION_STRING)
cur = conn.cursor(cursor_factory=RealDictCursor)
 
cur.execute("SELECT * FROM users;")
users = cur.fetchall()
 
print("📋 Users:")
for user in users:
    print(f"  {user['id']} | {user['name']} | {user['email']} | Age: {user['age']}")
 
cur.close()
conn.close()
'''


