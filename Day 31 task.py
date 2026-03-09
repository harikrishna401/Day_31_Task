##import sys
##from PyQt5.QtWidgets import QApplication, QWidget, QLabel
##from PyQt5.QtCore import Qt
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##window.setWindowTitle("Hello Window")
##window.resize(300,200)
##
##label = QLabel("Hello Harikrishna", window)
##label.setAlignment(Qt.AlignCenter)
##
##window.show()
##sys.exit(app.exec_())
##
##import sys
##from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
##
##def show_message():
##    label.setText("Button Clicked")
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##button = QPushButton("Click Me")
##label = QLabel("")
##
##layout = QVBoxLayout()
##layout.addWidget(button)
##layout.addWidget(label)
##
##window.setLayout(layout)
##
##button.clicked.connect(show_message)
##
##window.show()
##sys.exit(app.exec_())

##import sys
##from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout
##
##def add():
##    num1 = int(box1.text())
##    num2 = int(box2.text())
##    result.setText("Sum = " + str(num1 + num2))
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##box1 = QLineEdit()
##box1.setPlaceholderText("Enter number")
##
##box2 = QLineEdit()
##box2.setPlaceholderText("Enter number")
##
##button = QPushButton("Add")
##result = QLabel("")
##
##layout = QVBoxLayout()
##layout.addWidget(box1)
##layout.addWidget(box2)
##layout.addWidget(button)
##layout.addWidget(result)
##
##window.setLayout(layout)
##
##button.clicked.connect(add)
##
##window.show()
##sys.exit(app.exec_())

##import sys
##from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout
##
##def change_color():
##    window.setStyleSheet("background-color: lightblue")
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##button = QPushButton("Change Color")
##
##layout = QVBoxLayout()
##layout.addWidget(button)
##
##window.setLayout(layout)
##
##button.clicked.connect(change_color)
##
##window.show()
##sys.exit(app.exec_())
##
##import sys
##from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
##
##count = 0
##
##def increase():
##    global count
##    count += 1
##    label.setText(str(count))
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##label = QLabel("0")
##button = QPushButton("Increase")
##
##layout = QVBoxLayout()
##layout.addWidget(label)
##layout.addWidget(button)
##
##window.setLayout(layout)
##
##button.clicked.connect(increase)
##
##window.show()
##sys.exit(app.exec_())

##import sys
##from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QVBoxLayout
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##combo = QComboBox()
##combo.addItems(["Python","Java","C++","JavaScript","Go"])
##
##layout = QVBoxLayout()
##layout.addWidget(combo)
##
##window.setLayout(layout)
##
##window.show()
##sys.exit(app.exec_())

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Student Registration")

name = QLineEdit()
name.setPlaceholderText("Enter Name")

email = QLineEdit()
email.setPlaceholderText("Enter Email")

course = QLineEdit()
course.setPlaceholderText("Enter Course")

button = QPushButton("Register")

layout = QVBoxLayout()
layout.addWidget(QLabel("Student Registration Form"))
layout.addWidget(name)
layout.addWidget(email)
layout.addWidget(course)
layout.addWidget(button)

window.setLayout(layout)

window.show()
sys.exit(app.exec_())
