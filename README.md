# QuackInstallerMixer

A Windows tool that bundles several `.exe` installers into **one custom installer**. Inspired by Ninite, but fully offline and built for IT teams that set up workstations with their own software list.

I built it to speed up workstation setup at work: instead of running each installer by hand, a technician runs a single file and gets every program installed in the right order, with a log of what succeeded or failed.

## Features

- **Pick any installers:** add any `.exe` and set silent-install parameters for each one.
- **Install order:** drag items in the list to set the sequence.
- **Single output file:** generates one `.exe` that contains every selected installer.
- **Sequential execution:** each installer runs only after the previous one finishes.
- **Execution history:** shows whether each install succeeded, failed or was cancelled, even if an installer is closed manually.
- **Progress bar** for the build and for the installation run.
- **Custom name** for the final installer, handy for internal distribution.

## Example

1. Open QuackInstallerMixer.
2. Add installers such as Office, Chrome, AnyDesk, Adobe Reader and FortiClient VPN.
3. Drag them into the order you want.
4. Click **Generate Installer** and choose a file name.
5. Run the generated file on any Windows 10 or 11 machine to install everything automatically.

## Why it helps

- Works fully offline.
- Clear visual log for each program.
- Keeps going if one installer fails or is cancelled.
- No extra scripting needed by the IT team.

## Tech

Python 3.10+, PyQt6 (GUI), PyInstaller (single executable), `subprocess` (sequential execution).

## Project structure

```
QuackInstallerMixer/
├── main.py               # Main application (GUI)
├── software_item.py      # Class representing each installer
├── installer_builder.py  # Builds the final installer
├── README.md
└── requirements.txt
```

## Run from source

```bash
git clone https://github.com/PedroPato96/QuackInstallerMixer.git
cd QuackInstallerMixer
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python main.py
```

## License

MIT. See [LICENSE](LICENSE).
