import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget,
    QFileDialog, QHBoxLayout, QMessageBox, QInputDialog, QProgressBar, QListWidgetItem
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from software_item import SoftwareItem
from installer_builder import generate_installer

class BuildThread(QThread):
    progress = pyqtSignal(int)
    status = pyqtSignal(str, str)
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, software_list, output_path):
        super().__init__()
        self.software_list = software_list
        self.output_path = output_path

    def run(self):
        def callback(step, total_steps, software_name=None, status_text=None):
            if software_name and status_text:
                self.status.emit(software_name, status_text)
            self.progress.emit(int(step / total_steps * 100))

        try:
            generate_installer(self.software_list, self.output_path, progress_callback=callback)
            self.finished.emit(self.output_path)
        except Exception as e:
            self.error.emit(str(e))

class QuackInstallerMixer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QuackInstallerMixer")
        self.software_list = []

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Lista de softwares
        self.list_widget = QListWidget()
        self.list_widget.setDragDropMode(QListWidget.DragDropMode.InternalMove)
        self.layout.addWidget(QLabel("Softwares selecionados (arraste para mudar a ordem):"))
        self.layout.addWidget(self.list_widget)

        # Botões
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Adicionar Software")
        self.add_btn.clicked.connect(self.add_software)
        self.remove_btn = QPushButton("Remover Selecionado")
        self.remove_btn.clicked.connect(self.remove_software)
        self.up_btn = QPushButton("Subir")
        self.up_btn.clicked.connect(self.move_up)
        self.down_btn = QPushButton("Descer")
        self.down_btn.clicked.connect(self.move_down)
        for btn in [self.add_btn, self.remove_btn, self.up_btn, self.down_btn]:
            btn_layout.addWidget(btn)
        self.layout.addLayout(btn_layout)

        # Botão gerar
        self.build_btn = QPushButton("Gerar Instalador")
        self.build_btn.clicked.connect(self.build_installer)
        self.layout.addWidget(self.build_btn)

        # Barra de progresso
        self.progress_bar = QProgressBar()
        self.progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.progress_bar.setVisible(False)
        self.layout.addWidget(self.progress_bar)

        # Histórico
        self.history_list = QListWidget()
        self.layout.addWidget(QLabel("Histórico de instalação:"))
        self.layout.addWidget(self.history_list)

    def add_software(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Selecione o instalador", "", "Executáveis (*.exe *.msi)")
        if file_path:
            name, ok = QInputDialog.getText(self, "Nome do software", "Digite o nome do software:")
            if not ok or not name.strip():
                name = file_path.split("/")[-1]
            params, ok = QInputDialog.getText(self, "Parâmetros de instalação", "Digite os parâmetros silenciosos:", text="/quiet")
            if not ok:
                params = "/quiet"

            software = SoftwareItem(name, file_path, params)
            self.software_list.append(software)
            self.list_widget.addItem(f"{name} - {file_path} - {params}")

    def remove_software(self):
        row = self.list_widget.currentRow()
        if row >= 0:
            self.software_list.pop(row)
            self.list_widget.takeItem(row)

    def move_up(self):
        row = self.list_widget.currentRow()
        if row > 0:
            self.software_list[row], self.software_list[row - 1] = self.software_list[row - 1], self.software_list[row]
            item = self.list_widget.takeItem(row)
            self.list_widget.insertItem(row - 1, item)
            self.list_widget.setCurrentRow(row - 1)

    def move_down(self):
        row = self.list_widget.currentRow()
        if row < self.list_widget.count() - 1:
            self.software_list[row], self.software_list[row + 1] = self.software_list[row + 1], self.software_list[row]
            item = self.list_widget.takeItem(row)
            self.list_widget.insertItem(row + 1, item)
            self.list_widget.setCurrentRow(row + 1)

    def build_installer(self):
        if not self.software_list:
            QMessageBox.warning(self, "Aviso", "Nenhum software selecionado!")
            return

        output_file, _ = QFileDialog.getSaveFileName(self, "Salvar instalador como", "QuackInstallerMixer.exe", "Executável (*.exe)")
        if not output_file:
            return

        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.history_list.clear()
        for software in self.software_list:
            item = QListWidgetItem(f"{software.name} - Pendente")
            self.history_list.addItem(item)

        self.thread = BuildThread(self.software_list, output_file)
        self.thread.progress.connect(self.progress_bar.setValue)
        self.thread.status.connect(self.update_status)
        self.thread.finished.connect(lambda path: QMessageBox.information(self, "Sucesso", f"Instalador gerado:\n{path}"))
        self.thread.error.connect(lambda msg: QMessageBox.critical(self, "Erro", f"Falha ao gerar instalador:\n{msg}"))
        self.thread.start()

    def update_status(self, software_name, status_text):
        for i in range(self.history_list.count()):
            item = self.history_list.item(i)
            if item.text().startswith(software_name):
                item.setText(f"{software_name} - {status_text}")
                break

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QuackInstallerMixer()
    window.resize(700, 500)
    window.show()
    sys.exit(app.exec())
