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
        progress_callback(int(step / total_steps * 100))

    # Copia instaladores
    for software in software_list:
        shutil.copy2(software.path, os.path.join(temp_dir, os.path.basename(software.path)))
        step += 1
        if progress_callback:
            progress_callback(int(step / total_steps * 100))

    # Cria script Python que executa cada instalador sequencialmente
    script_path = os.path.join(temp_dir, "run_install.py")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write("import os, sys, subprocess\n\n")
        f.write("def resource_path(relative_path):\n")
        f.write("    if hasattr(sys, '_MEIPASS'):\n")
        f.write("        return os.path.join(sys._MEIPASS, relative_path)\n")
        f.write("    return os.path.abspath(relative_path)\n\n")
        f.write("def run_installer(exe_path, params=''):\n")
        f.write("    full_cmd = f'\"{exe_path}\" {params}'\n")
        f.write("    completed = subprocess.run(full_cmd, shell=True)\n")
        f.write("    if completed.returncode != 0:\n")
        f.write("        raise OSError(f'Falha ao executar {exe_path} (código {completed.returncode})')\n\n")
        f.write("def main():\n")
        for software in software_list:
            exe_name = os.path.basename(software.path)
            params = software.params
            f.write(f"    run_installer(resource_path(r'{exe_name}'), '{params}')\n")
        f.write("\nif __name__ == '__main__':\n    main()\n")

    step += 1
    if progress_callback:
        progress_callback(int(step / total_steps * 100))

    # Gera executável final com PyInstaller
    dist_path = os.path.join(temp_dir, "dist")
    pyinstaller_cmd = [
        "pyinstaller",
        "--onefile",
        "--noconsole",
        script_path,
        "--distpath", dist_path
    ]

    # Inclui os instaladores no build
    for software in software_list:
        pyinstaller_cmd += ["--add-data", f"{software.path};."]

    subprocess.run(pyinstaller_cmd, check=True)

    step += 1
    if progress_callback:
        progress_callback(int(step / total_steps * 100))

    # Move executável final
    exe_name = "run_install.exe"
    exe_path = os.path.join(dist_path, exe_name)
    shutil.move(exe_path, output_path)

    shutil.rmtree(temp_dir)
