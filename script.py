from flask import Flask, render_template, request

app = Flask(__name__)

def get_gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

@app.route('/', methods=['GET', 'POST'])
def index():
    # Значения по умолчанию для первой загрузки страницы
    context = {
        'n1': '', 'd1': '1', 'n2': '', 'd2': '1',
        'resNum': '0', 'resDen': '0', 'sym': '?', 'error': None
    }

    if request.method == 'POST':
        # Получаем данные из полей формы
        raw_n1 = request.form.get('n1')
        raw_d1 = request.form.get('d1')
        raw_n2 = request.form.get('n2')
        raw_d2 = request.form.get('d2')
        op = request.form.get('op')

        # Сохраняем введенные пользователем данные, чтобы они не стирались
        context.update({'n1': raw_n1, 'd1': raw_d1, 'n2': raw_n2, 'd2': raw_d2})

        # Проверка на заполненность
        if not all([raw_n1, raw_d1, raw_n2, raw_d2]):
            context['error'] = "Заполни все клетки!"
            return render_template('index.html', **context)

        try:
            n1, d1 = int(raw_n1), int(raw_d1)
            n2, d2 = int(raw_n2), int(raw_d2)
        except ValueError:
            context['error'] = "Вводите только целые числа!"
            return render_template('index.html', **context)

        # Проверка на ноль в знаменателе
        if d1 == 0 or d2 == 0:
            context['error'] = "В знаменателе не может быть 0!"
            return render_template('index.html', **context)
        if op == 'div' and n2 == 0:
            context['error'] = "На ноль делить нельзя!"
            return render_template('index.html', **context)

        symbols = {'add': '+', 'sub': '-', 'mul': '×', 'div': '÷'}
        context['sym'] = symbols.get(op, '?')

        if op == 'add':
            res_n, res_d = n1 * d2 + n2 * d1, d1 * d2
        elif op == 'sub':
            res_n, res_d = n1 * d2 - n2 * d1, d1 * d2
        elif op == 'mul':
            res_n, res_d = n1 * n2, d1 * d2
        elif op == 'div':
            res_n, res_d = n1 * d2, d1 * n2

        common = get_gcd(res_n, res_d)
        final_n = int(res_n / common)
        final_d = int(res_d / common)
        
        if final_d < 0:
            final_n, final_d = -final_n, -final_d

        context['resNum'] = final_n
        context['resDen'] = final_d

    return render_template('index.html', **context)

if __name__ == '__main__':
    app.run(debug=True)
