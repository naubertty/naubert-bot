# Build do executavel do Professor Online (PyInstaller).
# Gerar:  pyinstaller --noconfirm ProfessorOnline.spec
# Saida:  dist/ProfessorOnline.exe (Windows) ou dist/ProfessorOnline (Linux).
# Os caminhos sao relativos a esta pasta (raiz do projeto).

block_cipher = None

a = Analysis(
    ["lancador.py"],
    pathex=["."],
    binaries=[],
    datas=[("assets", "assets")],
    hiddenimports=["app", "db", "paginas", "portal", "tema", "config", "calendario", "cadastro_paginas", "leitor_alunos", "pypdf"],
    hookspath=[],
    runtime_hooks=[],
    excludes=["tkinter", "unittest", "pydoc"],
    cipher=block_cipher,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="ProfessorOnline",
    debug=False,
    strip=False,
    upx=False,
    console=True,
)
