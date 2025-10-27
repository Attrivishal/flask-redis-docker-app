from flask import Flask, render_template, request
import redis

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(host='redis', port=6379, decode_responses=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = None
    stored_name = r.get('username')

    if request.method == 'POST':
        # Check which button was clicked
        if request.form.get('action') == 'save':
            name = request.form['name']
            r.set('username', name)
            message = f"✅ Name '{name}' stored successfully!"
        elif request.form.get('action') == 'delete':
            r.delete('username')
            stored_name = None
            message = "🗑️ Name deleted successfully!"

    stored_name = r.get('username')
    return render_template('index.html', name=stored_name, message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
