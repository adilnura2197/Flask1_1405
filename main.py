from flask import Flask, render_template

app = Flask(__name__)

club = "Barcelona"
player = "Messi"
coach = "Xavi"
country = "Spain"


@app.route('/')
def bosh():
    return render_template('index.html', club=club)

@app.route('/team')
def team():
    return render_template('books.html', player=player)

@app.route('/coach')
def coach():
    return render_template('author.html')

if __name__ == '__main__':
    app.run(debug=True)
