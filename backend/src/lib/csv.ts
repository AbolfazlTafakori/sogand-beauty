/**
 * CSV cell encoder with spreadsheet formula-injection protection.
 *
 * Spreadsheet apps (Excel, Google Sheets, LibreOffice) execute a cell whose
 * text begins with '=', '+', '-', '@', or a leading tab/carriage return as a
 * formula. User-controlled export fields (names, addresses, IBANs) must be
 * neutralized by prefixing a single quote, then quote-escaped and wrapped.
 */
export function csvCell(value: unknown): string {
  let s = value === null || value === undefined ? '' : String(value);
  if (/^[=+\-@\t\r]/.test(s)) {
    s = `'${s}`;
  }
  return `"${s.replace(/"/g, '""')}"`;
}

/** Encode an array of cells into one CSV row. */
export function csvRow(cells: unknown[]): string {
  return cells.map(csvCell).join(',');
}
