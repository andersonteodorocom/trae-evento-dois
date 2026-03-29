import os
import random
from flask import Flask, jsonify, render_template
from dotenv import load_dotenv
import pymysql.cursors

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Mock data fallback
MOCK_INSTRUMENTS = [
    {
        "id": 1,
        "nome": "Fender Stratocaster",
        "categoria": "guitarra",
        "preco_dia": 45.00,
        "cidade": "São Paulo",
        "imagem_url": "https://images.unsplash.com/photo-1564186763535-ebb21ef5277f?w=500&q=80"
    },
    {
        "id": 2,
        "nome": "Yamaha C40M",
        "categoria": "violão",
        "preco_dia": 25.00,
        "cidade": "Rio de Janeiro",
        "imagem_url": "https://images.unsplash.com/photo-1519508234439-4f23643125c1?w=500&q=80"
    },
    {
        "id": 3,
        "nome": "Fender Jazz Bass",
        "categoria": "baixo",
        "preco_dia": 50.00,
        "cidade": "Belo Horizonte",
        "imagem_url": "https://images.unsplash.com/photo-1514649923863-ceaf75b770ab?w=500&q=80"
    },
    {
        "id": 4,
        "nome": "Giannini Start",
        "categoria": "cavaquinho",
        "preco_dia": 20.00,
        "cidade": "Curitiba",
        "imagem_url": "https://images.unsplash.com/photo-1582201943021-e8e5b669e71f?w=500&q=80"
    }
]

def get_db_connection():
    try:
        connection = pymysql.connect(
            host=os.getenv("db_host"),
            user=os.getenv("db_user"),
            password=os.getenv("db_password"),
            database=os.getenv("db_name"),
            port=int(os.getenv("db_port", 3306)),
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/instrumento-disponivel")
def instrumento_disponivel():
    connection = get_db_connection()
    if connection:
        try:
            with connection.cursor() as cursor:
                # Assuming table is called 'instrumentos'
                sql = "SELECT * FROM instrumentos ORDER BY RAND() LIMIT 1"
                cursor.execute(sql)
                result = cursor.fetchone()
                if result:
                    return jsonify(result)
        except Exception as e:
            print(f"Error executing query: {e}")
        finally:
            connection.close()
    
    # Fallback to mock if db fails or table doesn't exist
    return jsonify(random.choice(MOCK_INSTRUMENTS))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
