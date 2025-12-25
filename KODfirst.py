import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QComboBox, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
import matplotlib.pyplot as plt

# Нормативы потребления (кг на 1 голову в день)
FEED_NORMS = {
    "Концентраты": 5,
    "Сено": 15,
    "Силос": 20
}

PAST_YEAR = 51000
PAST_2_YEAR = 29500


class FeedCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Расчет потребности в кормах")
        self.setGeometry(300, 200, 400, 250)
        self.init_ui()

    def init_ui(self):
        # Поля ввода
        self.cows_input = QLineEdit()
        self.days_input = QLineEdit()

        self.feed_type = QComboBox()
        self.feed_type.addItems(FEED_NORMS.keys())

        # Кнопки
        self.calc_btn = QPushButton("Рассчитать")
        self.graph_btn = QPushButton("График")

        self.result_label = QLabel("Потребность: ---")

        # Сигналы
        self.calc_btn.clicked.connect(self.calculate)
        self.graph_btn.clicked.connect(self.show_graph)

        # Layout
        layout = QVBoxLayout()

        layout.addLayout(self.row("Поголовье коров:", self.cows_input))
        layout.addLayout(self.row("Дней содержания:", self.days_input))
        layout.addLayout(self.row("Вид корма:", self.feed_type))

        layout.addWidget(self.calc_btn)
        layout.addWidget(self.graph_btn)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def row(self, label_text, widget):
        row = QHBoxLayout()
        row.addWidget(QLabel(label_text))
        row.addWidget(widget)
        return row

    def calculate(self):
        try:
            cows = int(self.cows_input.text())
            days = int(self.days_input.text())
            feed = self.feed_type.currentText()

            norm = FEED_NORMS[feed]
            self.current_value = cows * days * norm

            self.result_label.setText(
                f"Потребность: {self.current_value} кг"
            )

        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введи нормальные числа")

    def show_graph(self):
        if not hasattr(self, "current_value"):
            QMessageBox.warning(self, "Ошибка", "Сначала рассчитай")
            return

        years = ["Позапрошлый год", "Прошлый год", "Текущий расчет"]
        values = [PAST_2_YEAR, PAST_YEAR, self.current_value]

        plt.figure()
        plt.bar(years, values)
        plt.ylabel("Потребность, кг")
        plt.title("Сравнение потребности в кормах")
        plt.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FeedCalculator()
    window.show()
    sys.exit(app.exec_())
