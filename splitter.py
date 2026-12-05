import argparse
import re
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def sanitize_filename(title: str) -> str:
    """Elimina caracteres no válidos para nombres de archivo en cualquier sistema operativo."""
    cleaned = re.sub(r'[\\/*?:"<>|]', "", title)
    return re.sub(r"\s+", " ", cleaned).strip()


def extract_top_level_chapters(reader: PdfReader) -> list[tuple[str, int]]:
    """Extrae los marcadores principales (capítulos) y sus índices de página base 0."""
    chapters: list[tuple[str, int]] = []

    for item in reader.outline:
        # Según la documentación oficial de pypdf, las subsecciones aparecen como listas anidadas
        if isinstance(item, list):
            continue

        page_index = reader.get_destination_page_number(item)
        # Validación oficial: get_destination_page_number puede retornar None
        if page_index is not None and item.title:
            chapters.append((str(item.title), page_index))

    return chapters


def split_pdf_by_chapters(input_path: Path, output_dir: Path) -> None:
    """Lee el índice interno (outline) de un PDF y lo divide en archivos por capítulo."""
    if not input_path.is_file():
        print(f"Error: No se encontró el archivo '{input_path}'.")
        return

    reader = PdfReader(input_path)
    total_pages = len(reader.pages)

    if not reader.outline:
        print("Aviso: Este PDF no contiene marcadores (bookmarks) internos.")
        return

    chapters = extract_top_level_chapters(reader)
    if not chapters:
        print("Aviso: No se encontraron capítulos con páginas válidas en el índice.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Analizando '{input_path.name}' ({total_pages} páginas)...")
    print(f"Se detectaron {len(chapters)} secciones principales.\n")

    created_count = 0
    for index, (title, start_page) in enumerate(chapters):
        end_page = chapters[index + 1][1] if index + 1 < len(chapters) else total_pages

        if start_page >= end_page:
            continue

        safe_title = sanitize_filename(title)
        output_filename = f"{created_count:02d}_{safe_title}.pdf"
        output_path = output_dir / output_filename

        # Uso de PdfWriter como gestor de contexto (estándar actual en pypdf)
        with PdfWriter() as writer:
            for page_num in range(start_page, end_page):
                writer.add_page(reader.pages[page_num])

            with output_path.open("wb") as output_file:
                writer.write(output_file)

        print(f"[OK] {output_filename} (Págs. {start_page + 1} - {end_page})")
        created_count += 1

    print(f"\n¡Proceso finalizado! Se generaron {created_count} archivos en '{output_dir}/'.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Divide un libro en PDF en archivos por capítulo usando sus marcadores internos."
    )
    parser.add_argument(
        "pdf_file",
        type=Path,
        help="Ruta del archivo PDF de entrada (ej. input/The_SQL_Workshop.pdf)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("output"),
        help="Carpeta de salida para los capítulos (por defecto: 'output')",
    )

    args = parser.parse_args()
    split_pdf_by_chapters(args.pdf_file, args.output)


if __name__ == "__main__":
    main()
