import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget,  QLabel, QLineEdit, QVBoxLayout, QWidget, QPushButton

class MyProject(QWidget): #создание класса приложения на основе класса QWidget из PyQt5.QtWidgets
    def __init__(self): #создание конструктора класса
        super().__init__() #наследование всех свойств и методов родительского класса QWidget
        self.initUI() #создание метода, раскрывающего детали приложения
    def initUI(self):
        self.setWindowTitle("Расчет себестоимости")#заголовок окна приложения
        self.setGeometry(0, 0, 600, 600)#параметры начальной точки (x,y) и размеров окна приложения
        self.l1 = QVBoxLayout(self)#создания экземпляра класса вертикального макета
        self.setLayout(self.l1)#добавление макета в окно

        self.label0 = QLabel("Расчет прибыли на 1 га") #создания экземпляра класса надписи
        self.l1.addWidget(self.label0)#добавление надписи в макет

        self.label1 = QLabel('Цена')
        self.l1.addWidget(self.label1)

        self.lineedit1 = QLineEdit(self) #создания экземпляра класса поля ввода
        self.l1.addWidget(self.lineedit1)#добавление поле ввода в макет

        self.label2 = QLabel('Себестоимость')
        self.l1.addWidget(self.label2)

        self.lineedit2 = QLineEdit(self)
        self.l1.addWidet(self.lineedit2)

        self.label3 = QLabel('Урожайность')
        self.l1.addWidget(self.label3)

        self.lineedit3 = QLineEdit(self)
        self.l1.addWidget(self.lineedit3)

        self.b1 = QPushButton(self)#создания экземпляра класса кнопки
        self.b1.setText("Рассчитать") #добавление надписи кнопки
        self.b1.clicked.connect(self.raschet)#привязка к собитю нажатия кнопки функции
        self.l1.addWidget(self.b1) #добавление кнопки в макет

        self.lineedit4 = QLineEdit(self)
        self.l1.addWidget(self.lineedit4)

    def raschet(self):# создание функции, которая вызывается при нажатии кнопки b1
            p = int(self.lineedit1.text())#введена переменная, извклекающее введенное значение пользователем в lineedit1
            c = int(self.lineedit2.text())#введена переменная, извклекающее введенное значение пользователем в lineedit2
            u = int(self.lineedit3.text())#введена переменная, извклекающее введенное значение пользователем в lineedit3
            pr = (p - c) * u #на основании предыдущих переменных рассчитывается значение прибыли
            self.lineedit4.setText(str(pr))#добавляется рассчитанная прибыль в поле ввода  lineedit4

app = QApplication(sys.argv)#создания экземпляра приложения QApplication
wind = MyProject()#создание окна приложения
wind.show()#демонстрация окна приложения
sys.exit(app.exec_())#запуска основного цикла приложения