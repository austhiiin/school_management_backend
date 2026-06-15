import csv
import io

from .models import VerifiedStudentID


def bulk_import_student_ids(csv_file):
    """
    Parses an uploaded CSV file containing student IDs and bulk-creates
    VerifiedStudentID records.

    Expects a CSV with a header row containing a column named 'student_id'.
    Example:
        student_id
        2024-0001
        2024-0002

    Args:
        csv_file: a file-like object (e.g. request.FILES['file'] from Django/DRF)

    Returns:
        dict with counts: {'created': int, 'skipped': int, 'total_rows': int}
    """
    # Uploaded files are often binary; decode to text for csv.reader
    decoded_file = io.TextIOWrapper(csv_file.file, encoding='utf-8') \
        if hasattr(csv_file, 'file') else io.TextIOWrapper(csv_file, encoding='utf-8')

    reader = csv.DictReader(decoded_file)

    if 'student_id' not in (reader.fieldnames or []):
        raise ValueError("CSV must contain a 'student_id' column.")

    # Collect existing IDs to avoid duplicate-key errors on bulk_create
    incoming_ids = set()
    rows_to_create = []
    total_rows = 0

    for row in reader:
        total_rows += 1
        student_id = (row.get('student_id') or '').strip()
        if not student_id:
            continue
        incoming_ids.add(student_id)

    existing_ids = set(
        VerifiedStudentID.objects.filter(student_id__in=incoming_ids)
        .values_list('student_id', flat=True)
    )

    new_ids = incoming_ids - existing_ids

    for student_id in new_ids:
        rows_to_create.append(VerifiedStudentID(student_id=student_id))

    VerifiedStudentID.objects.bulk_create(rows_to_create)

    return {
        'created': len(rows_to_create),
        'skipped': len(existing_ids),
        'total_rows': total_rows,
    }