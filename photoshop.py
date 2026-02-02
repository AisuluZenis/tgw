import os
from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QFileDialog,
    QLabel,
    QPushButton,
    QListWidget,
    QHBoxLayout,
    QVBoxLayout,
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

from PIL import Image, ImageFilter
from PIL.ImageQt import ImageQt
from PIL.ImageFilter import SHARPEN

app = QApplication([])
win = QWidget()
win.resize(700, 500)
win.setWindowTitle("Photo Editor")
lb_image = QLabel("Image")
btn_dir = QPushButton("Select Folder")
lw_files = QListWidget()

btn_left = QPushButton("Rotate Left")
btn_right = QPushButton("Rotate Right")
btn_flip = QPushButton("Flip")
btn_sharpen = QPushButton("Sharpen")
btn_bw = QPushButton("Black & White")

row = QHBoxLayout()
col1 = QVBoxLayout()
col2 = QVBoxLayout()
col1.addWidget(btn_dir)
col1.addWidget(lw_files)
col2.addWidget(lw_files, 5)
row_buttons = QHBoxLayout()
row_buttons.addWidget(btn_flip)
row_buttons.addWidget(btn_left)
row_buttons.addWidget(btn_right)
row_buttons.addWidget(btn_sharpen)
row_buttons.addWidget(btn_bw)
col2.addLayout(row_buttons)

row.addLayout(col1, 20)
row.addLayout(col2, 80)
win.setLayout(row)

win.show()

workdir = ""

def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result

def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def showFilenamesList():
    extensions = [".jpg", ".jpeg", ".png", ".bmp", ".gif"]
    chooseWorkdir()
    filenames = filter(os.listdir(workdir), extensions)
    
    lw_files.clear()
    for filename in filenames:
        lw_files.addItem(filename)  

btn_dir.clicked.connect(showFilenamesList)

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.filename = None 
        self.dir = None
        self.save_dir = "Modified/"

    def loadImage(self, filename):
        self.dir = dir 
        self.filename = filename
        path = os.path.join(self.dir, filename)
        self.image = Image.open(path)

    def showImage(self, path):
        lb_image.hide()
        pixmapimage = QPixmap(path)
        w, h = lb_image.width(), lb_image.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        lb_image.setPixmap(pixmapimage)
        lb_image.show()

    def saveImage(self, path):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)

    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)

        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_right(self):
        self.image = self.image.rotate(-90, expand=True)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_left(self):
        self.image = self.image.rotate(90, expand=True)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_sharpen(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)
    
    def do_bw(self):
        self.image = self.image.convert("L")
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def showChosenImage(self):
        if lw_files.currentRow() >= 0:
            filename = lw_files.currentItem().text()
            self.loadImage(filename)
            image_path = os.path.join(workdir, filename)
            self.showImage(image_path)                       
            self.showChosenImage()

lw_files.itemClicked.connect(lambda: ImageProcessor().showChosenImage())