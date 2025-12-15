ALLOWED_EXTENSIONS = {"pdf"}
MAX_FILE_SIZE_MB = 5


def validate_file(file):
    if not file or file.filename == "":
        return False

    if "." not in file.filename:
        return False

    ext = file.filename.rsplit(".", 1)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return False

    file.seek(0, 2)
    size = file.tell()
    file.seek(0)

    if size > MAX_FILE_SIZE_MB * 1024 * 1024:
        return False

    return True