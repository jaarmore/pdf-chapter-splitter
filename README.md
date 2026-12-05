# PDF Chapter Splitter 📚✂️

Herramienta de línea de comandos (CLI) escrita en Python para dividir automáticamente libros técnicos en formato PDF en archivos individuales por capítulo, leyendo su tabla de contenidos interna (*bookmarks/outline*).

## ¿Por qué crear esta herramienta?

Aunque existen decenas de servicios en la web para dividir archivos PDF, usarlos implica subir libros personales o documentación privada a servidores de terceros, exponiendo información sin saber qué ocurre con esos archivos después.

Decidí construir mi propia herramienta para garantizar **privacidad absoluta, control total y ejecución 100% local**. De esta forma, puedo fragmentar mis libros técnicos de forma segura en mi propio equipo para estudiarlos capítulo a capítulo en plataformas de aprendizaje asistido por IA como **NotebookLM**.

## Características

* **100% local y privado:** Ningún archivo sale de tu computadora.
* **No destructivo:** Lee el PDF original sin modificarlo ni alterarlo.
* **Detección automática de capítulos:** Lee la estructura principal de marcadores del PDF ignorando subsecciones innecesarias.
* **Nombres limpios y ordenados:** Numera cada archivo secuencialmente (`00_Preface.pdf`, `01_Introduction.pdf`, etc.) y limpia caracteres inválidos para evitar errores en Windows, macOS o Linux.

## Requisitos previos

* **Python 3.12 o superior** (probado en Python 3.14).
* Un archivo PDF que contenga índice interno (*bookmarks*).

## Instalación paso a paso

1. **Clona este repositorio:**
   ```bash
   git clone https://github.com
   cd pdf-chapter-splitter
   ```

2. **Crea y activa un entorno virtual:**
   * **En Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   * **En macOS / Linux / Git Bash:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Coloca tu libro en formato PDF dentro de la carpeta `input/` (por ejemplo: `input/mi_libro.pdf`).
2. Ejecuta el script desde la terminal:
   ```bash
   python splitter.py input/mi_libro.pdf
   ```
3. Los capítulos divididos aparecerán automáticamente dentro de la carpeta `output/` mientras tu archivo original permanece intacto en `input/`.

### Opciones adicionales

Si deseas guardar los capítulos en una carpeta personalizada, usa la bandera `-o` o `--output`:

```bash
python splitter.py input/mi_libro.pdf -o mis_capitulos
```

## Estructura del proyecto

```text
pdf-chapter-splitter/
├── input/              # Carpeta para colocar los PDF originales (ignorada por Git)
├── output/             # Carpeta donde se generan los capítulos (ignorada por Git)
├── splitter.py         # Script principal de división
├── requirements.txt    # Dependencias del proyecto
├── .gitignore          # Exclusión de entornos virtuales y archivos PDF
├── LICENSE             # Licencia MIT
└── README.md           # Documentación del proyecto
```

## Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.
