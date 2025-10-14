import os
import shutil
import tempfile
import subprocess
from software_item import SoftwareItem

def generate_installer(software_list, output_path, progress_callback=None):
    """
    Gera um instalador único para múltiplos softwares.
    progress_callback(step, total_steps, software_name=None, status_text=None)
    """
    total_steps = len(software_list) + 2
    step = 0

    temp_dir = tempfile.mkdtemp()
    if progress_callback:
        progress_callback(step, total_steps)

    # Copia instaladores para pasta temporária
    for software in software_list:
        shutil.copy2(software.path, os.path.join(temp_dir, os.path.basename(software.path)))
        step += 1
        if progress_callback:
            progress_callback(step, total_steps, software.name, "Copiado")

    # Cria script Python que executa cada instalador sequencialmente
    script_path = os.path.join(temp_dir, "run_install.py")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write("import os, sys, subprocess\n\n")
        f.write("def resource_path(relative_path):\n")
        f.write("    if hasattr(sys, '_MEIPASS'):\n")
        f.write("        return os.path.join(sys._MEIPASS, relative_path)\n")
        f.write("    return os.path.abspath(relative_path)\n\n")
        f.write("def run_installer(exe_path, params='', software_name=None):\n")
        f.write("    try:\n")
        f.write("        full_cmd = f'\"{exe_path}\" {params}'\n")
        f.write("        completed = subprocess.run(full_cmd, shell=True)\n")
        f.write("        if completed.returncode == 0:\n")
        f.write("            status = 'Sucesso'\n")
        f.write("        else:\n")
        f.write("            status = f'Falhou (código {completed.returncode})'\n")
        f.write("    except Exception as e:\n")
        f.write("        status = f'Erro: {str(e)}'\n")
        f.write("    if software_name:\n")
        f.write("        print(f'{software_name}:{status}')\n")
        f.write("    return status\n\n")
        f.write("def main():\n")
        for software in software_list:
            exe_name = os.path.basename(software.path)
            params = software.params
            f.write(f"    run_installer(resource_path(r'{exe_name}'), '{params}', '{software.name}')\n")
        f.write("\nif __name__ == '__main__':\n    main()\n")

    step += 1
    if progress_callback:
        progress_callback(step, total_steps)

    # Gera executável final com PyInstaller
    dist_path = os.path.join(temp_dir, "dist")
    pyinstaller_cmd = [
        "pyinstaller",
        "--onefile",
        "--noconsole",
        script_path,
        "--distpath", dist_path
    ]

    # Adiciona cada instalador ao bundle
    for software in software_list:
        pyinstaller_cmd += ["--add-data", f"{software.path};."]

    try:
        subprocess.run(pyinstaller_cmd, check=True)
    except subprocess.CalledProcessError as e:
        shutil.rmtree(temp_dir)
        raise RuntimeError(f"Falha ao gerar o instalador final: {e}")

    step += 1
    if progress_callback:
        progress_callback(step, total_steps)

    # Move executável final
    exe_name = "run_install.exe"
    exe_path = os.path.join(dist_path, exe_name)
    if not os.path.exists(exe_path):
        shutil.rmtree(temp_dir)
        raise FileNotFoundError(f"Executável não encontrado: {exe_path}")
    shutil.move(exe_path, output_path)

    shutil.rmtree(temp_dir)
