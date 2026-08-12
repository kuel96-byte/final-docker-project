import os
import redis
from flask import Flask

app = Flask(__name__)

# Адрес Redis берем из переменной окружения, по умолчанию 'redis'
redis_host = os.getenv('REDIS_HOST', 'redis')
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route('/')
def hello():
    # Увеличиваем счетчик 'hits' в Redis на 1
    count = r.incr('hits')
    return f'Привет! Эта страница была просмотрена {count} раз.\n'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
