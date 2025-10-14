import os
import shutil
import tempfile
import subprocess
from software_item import SoftwareItem

def generate_installer(software_list, output_path, progress_callback=None):
    total_steps = len(software_list) + 2
    step = 0

    temp_dir = tempfile.mkdtemp()
    if progress_callback:
        progress_callback(step, total_steps)

    # Copia instaladores
    for software in software_list:
        shutil.copy2(software.path, os.path.join(temp_dir, os.path.basename(software.path)))
        step += 1
        if progress_callback:
            progress_callback(step, total_steps, software.name, "Copiado")

    # Cria script Python que executa cada instalador com GUI
    script_path = os.path.join(temp_dir, "run_install.py")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write("import sys, os, subprocess\n")
        f.write("from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QProgressBar, QListWidget, QListWidgetItem\n")
        f.write("from PyQt6.QtCore import Qt, QThread, pyqtSignal\n\n")

        f.write("class InstallThread(QThread):\n")
        f.write("    update = pyqtSignal(str, str)\n")
        f.write("    progress = pyqtSignal(int)\n\n")
        f.write("    def __init__(self, software_list):\n")
        f.write("        super().__init__()\n")
        f.write("        self.software_list = software_list\n\n")
        f.write("    def run(self):\n")
        f.write("        total = len(self.software_list)\n")
        f.write("        for idx, s in enumerate(self.software_list):\n")
        f.write("            try:\n")
        f.write("                cmd = f'\"{s[1]}\" {s[2]}'\n")
        f.write("                result = subprocess.run(cmd, shell=True)\n")
        f.write("                if result.returncode == 0:\n")
        f.write("                    status = 'Sucesso'\n")
        f.write("                else:\n")
        f.write("                    status = f'Falhou (código {result.returncode})'\n")
        f.write("            except Exception as e:\n")
        f.write("                status = f'Erro: {str(e)}'\n")
        f.write("            self.update.emit(s[0], status)\n")
        f.write("            self.progress.emit(int((idx+1)/total*100))\n\n")

        f.write("class InstallerGUI(QWidget):\n")
        f.write("    def __init__(self, software_list):\n")
        f.write("        super().__init__()\n")
        f.write("        self.setWindowTitle('Instalador')\n")
        f.write("        self.resize(500, 400)\n")
        f.write("        self.software_list = software_list\n")
        f.write("        layout = QVBoxLayout()\n")
        f.write("        self.setLayout(layout)\n\n")
        f.write("        self.progress_bar = QProgressBar()\n")
        f.write("        self.progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)\n")
        f.write("        layout.addWidget(self.progress_bar)\n\n")
        f.write("        self.history_list = QListWidget()\n")
        f.write("        layout.addWidget(self.history_list)\n")
        f.write("        for s in software_list:\n")
        f.write("            item = QListWidgetItem(f'{s[0]} - Pendente')\n")
        f.write("            self.history_list.addItem(item)\n\n")
        f.write("        self.thread = InstallThread(software_list)\n")
        f.write("        self.thread.update.connect(self.update_status)\n")
        f.write("        self.thread.progress.connect(self.progress_bar.setValue)\n")
        f.write("        self.thread.start()\n\n")
        f.write("    def update_status(self, name, status):\n")
        f.write("        for i in range(self.history_list.count()):\n")
        f.write("            item = self.history_list.item(i)\n")
        f.write("            if item.text().startswith(name):\n")
        f.write("                item.setText(f'{name} - {status}')\n")
        f.write("                break\n\n")
        f.write("def main():\n")
        f.write("    software_list = [\n")
        for s in software_list:
            f.write(f"        ('{s.name}', r'{os.path.basename(s.path)}', r'{s.params}'),\n")
        f.write("    ]\n")
        f.write("    app = QApplication(sys.argv)\n")
        f.write("    gui = InstallerGUI(software_list)\n")
        f.write("    gui.show()\n")
        f.write("    sys.exit(app.exec())\n\n")
        f.write("if __name__ == '__main__':\n")
        f.write("    main()\n")

    # Gera executável final com PyInstaller
    dist_path = os.path.join(temp_dir, "dist")
    pyinstaller_cmd = [
        "pyinstaller",
        "--onefile",
        "--noconsole",
        script_path,
        "--distpath", dist_path
    ]
    for software in software_list:
        pyinstaller_cmd += ["--add-data", f"{software.path};."]

    subprocess.run(pyinstaller_cmd, check=True)

    exe_path = os.path.join(dist_path, "run_install.exe")
    shutil.move(exe_path, output_path)
    shutil.rmtree(temp_dir)
