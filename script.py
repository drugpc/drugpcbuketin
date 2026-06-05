from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Ссылки</title>

        <style>
            body {
                margin: 0;
                padding: 30px 15px;
                background: #f5f5f5;
                font-family: Arial, sans-serif;
                text-align: center;
            }

            h1 {
                margin-bottom: 30px;
            }

            .btn {
                display: flex;
                align-items: center;
                justify-content: space-between;
                width: 320px;
                max-width: 90%;
                margin: 12px auto;
                padding: 14px 20px;
                background: #5865F2;
                color: white;
                text-decoration: none;
                border-radius: 12px;
                font-size: 18px;
                font-weight: bold;
                transition: 0.2s;
                box-sizing: border-box;
            }

            .btn:hover {
                transform: scale(1.03);
            }

            .icon {
                width: 30px;
                font-size: 22px;
                text-align: center;
            }

            .text {
                flex: 1;
                text-align: center;
            }
        </style>
    </head>
    <body>

        <h1>ДРУГ-ПК - БуКеТкИн</h1>

        <a class="btn" href="https://max.ru/join/Wrjo3eqzI0GobHx1UipXo1snZtmjmbOaLi0oUXse5d4" target="_blank">
            <span class="icon">📱</span>
            <span class="text">ДРУГ-ПК</span>
            <span class="icon">📱</span>
        </a>

        <a class="btn" href="https://max.ru/join/IsMpiFRvtHQ0ulAF5eiKNX-QaJic3y1Rcj71F4bIZjw" target="_blank">
            <span class="icon">🌸</span>
            <span class="text">БуКеТкИн</span>
            <span class="icon">🌸</span>
        </a>

        <a class="btn" href="https://vk.ru/buketkin_a_s" target="_blank">
            <span class="icon">🌸</span>
            <span class="text">БуКеТкИн (ВК)</span>
            <span class="icon">🌸</span>
        </a>

        <a class="btn" href="https://vk.ru/drugpc42" target="_blank">
            <span class="icon">📱</span>
            <span class="text">ДРУГ-ПК (ВК)</span>
            <span class="icon">📱</span>
        </a>

        <a class="btn" href="https://max.ru/u/f9LHodD0cOKkuoETsCj502_C1iMsAZpTwVOertqyVARtZQh2hyJ5b-taq8U" target="_blank">
            <span class="icon">📱</span>
            <span class="text">Личные сообщения</span>
            <span class="icon">🌸</span>
        </a>

    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(debug=True)