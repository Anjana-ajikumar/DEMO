from flask import Flask ,render_template ,request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

@app.route('/about')
def about():
    return "This is the About Page"

@app.route('/index')
def index():
    return render_template('index_1.html')


@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello, {name}!"
    return render_template('form_1.html')



if __name__ == '__main__':
    app.run(debug=True)
