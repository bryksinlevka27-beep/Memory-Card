from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QGroupBox, QRadioButton, QHBoxLayout, QButtonGroup
from random import randint, shuffle

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


def click_OK():
    if btn.text() == 'Ответить':
        check_answer()
    else:
        next_question()
    
    
def next_question():
    mw.total += 1
    cur_question = randint(0, len(question_list) - 1)
    ask(question_list[cur_question])
    print('Статистика\n-Всего вопросов:', mw.total) 
    print('Статистика\n-Всего правильных ответов:', mw.score)

def show_result():
    group.hide()
    group_res.show()
    btn.setText('Следующий вопрос')

def show_question():
    group_res.hide()
    group.show()
    btn.setText('Ответить')
    RadioGroup.setExclusive(False)    
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)

def ask(q: Question):
    shuffle(rbtn_list)
    rbtn_list[0].setText(q.right_answer)
    rbtn_list[1].setText(q.wrong1)
    rbtn_list[2].setText(q.wrong2)
    rbtn_list[3].setText(q.wrong3)
    question.setText(q.question)
    lb_res_bottom.setText(q.right_answer)
    show_question()


def check_answer():
    if rbtn_list[0].isChecked():
        show_correct('Правильно!')
        mw.score += 1
        print('Статистика\n-Всего вопросов:', mw.total) 
        print('Статистика\n-Всего правильных ответов:', mw.score)
        print('Рейтинг:', mw.score/mw.total*100)
    else:
        if rbtn_list[1].isChecked() or rbtn_list[2].isChecked() or rbtn_list[3].isChecked():
            show_correct('Неверно')
        

def show_correct(res):
    lb_res_top.setText(res)
    show_result()    


app = QApplication([])
mw = QWidget()
mw.setWindowTitle('V64: Trojan.exe')
mw.resize(300,200)
group = QGroupBox("Варианты ответов")
group_res = QGroupBox("Результат теста")
question = QLabel('Какой национальности не существует?')
rbtn_1 = QRadioButton('Энцы')
rbtn_2 = QRadioButton('Смурфы')
rbtn_3 = QRadioButton('Чулымцы')
rbtn_4 = QRadioButton('Алеуты')
btn = QPushButton('Ответить')
lb_res_top = QLabel('Прав ты или нет?')
lb_res_bottom = QLabel('Ответ будет тут!')


lv_main = QVBoxLayout()
lh_center = QHBoxLayout()
lv_left_ans = QVBoxLayout()
lv_right_ans = QVBoxLayout()
lv_wrapper_res = QVBoxLayout()

lv_left_ans.addWidget(rbtn_1)
lv_left_ans.addWidget(rbtn_2)
lv_right_ans.addWidget(rbtn_3)
lv_right_ans.addWidget(rbtn_4)
lh_center.addLayout(lv_left_ans)
lh_center.addLayout(lv_right_ans)
group.setLayout(lh_center)
lv_main.addWidget(question, alignment=Qt.AlignCenter)
lv_main.addWidget(group)
lv_wrapper_res.addWidget(lb_res_top)
lv_wrapper_res.addWidget(lb_res_bottom, alignment=Qt.AlignCenter)
group_res.setLayout(lv_wrapper_res)
group_res.hide()
lv_main.addWidget(group_res)
lv_main.addWidget(btn, alignment=Qt.AlignCenter,stretch=2)

mw.setLayout(lv_main)

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)


mw.score = 0
mw.total = 1
rbtn_list = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]
question_list = []
question_list.append(Question('Государственный язык Бразилии', 'Португальский', 'Испанский', 'Итальянский', 'Бразильский'))
question_list.append(Question('Какого цвета нет на флаге России', 'Зеленый', 'Красный', 'Синий', 'Белый'))
question_list.append(Question('В каком клубе Роналду не играл', 'ПСЖ', 'Реал Мадрид', 'Манчестер Юнайтед', 'Ювентус'))
question_list.append(Question('Самая маленькая страна в мире', 'Ватикан', 'Мальта', 'Сан-Марино', 'Мадагаскар'))
question_list.append(Question('Cамая популярная компания кроссовок в мире', 'Nike', 'Adidas', 'Puma', 'New Balance'))
mw.cur_question = 0
ask(question_list[0])
btn.clicked.connect(click_OK)

mw.show()
app.exec_()

