from flask import Flask, render_template, redirect, url_for, session, request
from db import *
from random import shuffle
import os

def start_test(id):
    session['id'] = id
    session['last_question'] = db.execute_data(GET_FIRST, (id))[0][0]-1
    session['correct'] = 0
    session['results'] = {}
    

def results():
    answers = []
    for question in session['results']:
        s = f"{question}: {session['results'][question]} / 1 "
        answers.append(s)
    session.clear()
    return render_template('result.html', answers = answers)


def index():
    if request.method == 'GET':
        all_viktorina = db.execute(SELECT+'test')
        print(all_viktorina)
        tests = []
        for viktorina in all_viktorina:
            id,name,image = viktorina
            image = url_for('static', filename = image)
            tests.append((id,name,image))
        """ функция обрабатывает шаблон и возвращает получившийся документ"""
        return render_template('index.html', viktorina = tests)
    if request.method == 'POST':
        test_id = request.form.get('viktorina')
        print(test_id)
        start_test(test_id)
        return redirect(url_for('test'))

def set_question(vopros):
    id,text,correct,incorrect = vopros 
    answers = incorrect.split('|')
    answers.append(correct)
    print(answers)
    shuffle(answers)
    return render_template('test.html', q_id = id, text = text, answers = answers)

def answer_checker():
    answer = request.form.get('answer')
    q_id = request.form.get('q_id')
    text = request.form.get('text')
    correct_answer = db.execute_data(CHECK_RIGHTS, (q_id, answer))
    session['results'][text] = 0
    if correct_answer:
        if len(correct_answer) > 0:
            session['correct'] += 1
            session['results'][text] = 1
    session['last_question']= int(q_id) + 1


def tests():
    if request.method == 'POST':
        answer_checker()
    next_vopros = db.execute_data(NEXT_QUESTION_ID, (session['last_question'], session['id']))
    if next_vopros:
        if len(next_vopros) > 0:
            return set_question(next_vopros[0])
        else:
            return redirect(url_for('result'))
 
db = DB()
folder = os.getcwd() # запомнили текущую рабочую папку
# Создаём объект веб-приложения:
app = Flask(__name__, template_folder=folder, static_folder=folder) # первый параметр - имя модуля
                            # параметр с именем static_folder определяет имя папки, содержащей статичные файлы
                            # параметр с именем template_folder определяет имя папки, содержащей шаблоны

app.config['SECRET_KEY'] = 'h45g21s'

# создаём правило для URL '/': 
app.add_url_rule('/', 'index', index, methods=['GET', 'POST'])
app.add_url_rule('/test', 'test', tests, methods=['GET', 'POST'])
app.add_url_rule('/result', 'result', results)
if __name__ == "__main__":
    # Запускаем веб-сервер:
    app.run()
