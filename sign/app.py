from flask import Flask, render_template, request, redirect, url_for, flash
import psycopg2

app = Flask(__name__)
app.secret_key = 'your_super_secret_key'

# Database connection helper
def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="signup",       # Your database name in pgAdmin
        user="postgres",       # Your pgAdmin username
        password="Pai@1234" # Your pgAdmin password
    )
    return conn

@app.route('/')
def home():
    return redirect(url_for('signup'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        cur = conn.cursor()
        
        try:
            # Insert the new user into the database
            cur.execute(
                'INSERT INTO users (username, email, password) VALUES (%s, %s, %s)',
                (username, email, password)
            )
            conn.commit()
            flash('Account created successfully!', 'success')
            return redirect(url_for('signup'))
        except psycopg2.errors.UniqueViolation:
            conn.rollback()
            flash('Username or Email already exists.', 'error')
        except Exception as e:
            conn.rollback()
            flash('An error occurred. Please try again.', 'error')
        finally:
            cur.close()
            conn.close()
            
    return render_template('signup.html')

if __name__ == '__main__':
    app.run(debug=True)