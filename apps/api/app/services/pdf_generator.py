"""Minimal zero-dependency PDF 1.4 generator for illustrative synthetic demo reports."""

from pathlib import Path


def _escape_pdf_text(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def build_illustrative_report_pdf(
    *,
    title: str,
    product_name: str,
    batch_code: str,
    report_reference: str,
    report_date: str,
    summary_lines: list[str],
) -> bytes:
    """Generate a valid single-page PDF 1.4 document with explicit illustrative demo notice."""
    lines: list[tuple[int, int, str]] = [
        (16, 750, "TRACE2TABLE — ILLUSTRATIVE DEMO REPORT"),
        (10, 730, "NOTICE: SYNTHETIC PROTOTYPE RECORD ONLY — NOT AN OFFICIAL LAB CERTIFICATE"),
        (12, 700, f"Document Title: {title}"),
        (11, 680, f"Product: {product_name}"),
        (11, 662, f"Batch Reference: {batch_code}"),
        (11, 644, f"Report Reference: {report_reference}"),
        (11, 626, f"Issued Date (Synthetic): {report_date}"),
        (11, 596, "Batch & Document Metadata Summary:"),
    ]
    y = 576
    for line in summary_lines:
        lines.append((10, y, f"- {line}"))
        y -= 18

    lines.extend(
        [
            (10, y - 16, "Scope Disclaimer:"),
            (
                9,
                y - 34,
                "This file is a synthetic placeholder created to demonstrate Trace2Table's QR",
            ),
            (
                9,
                y - 48,
                "report experience. No laboratory accreditation, pass/fail finding, or health",
            ),
            (
                9,
                y - 62,
                "claim is asserted. Production pilots link to brand-authorized lab PDFs.",
            ),
        ]
    )

    stream_commands = ["BT"]
    for font_size, y_pos, content in lines:
        escaped = _escape_pdf_text(content)
        stream_commands.append(f"/F1 {font_size} Tf 1 0 0 1 54 {y_pos} Tm ({escaped}) Tj")
    stream_commands.append("ET")
    stream_bytes = "\n".join(stream_commands).encode("latin-1", errors="replace")

    objects = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        (
            b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n"
        ),
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n",
        (
            f"5 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
            + stream_bytes
            + b"\nendstream\nendobj\n"
        ),
    ]

    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets: list[int] = [0]
    for obj in objects:
        offsets.append(len(output))
        output.extend(obj)

    xref_pos = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        (
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(output)


def write_report_pdf(path: Path, **kwargs: object) -> int:
    """Write generated illustrative PDF bytes to disk and return byte size."""
    path.parent.mkdir(parents=True, exist_ok=True)
    pdf_bytes = build_illustrative_report_pdf(**kwargs)  # type: ignore[arg-type]
    path.write_bytes(pdf_bytes)
    return len(pdf_bytes)
