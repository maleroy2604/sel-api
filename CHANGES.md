# Summary of Improvements

This change introduces unit tests for the `libs/image_helper.py` module, which previously had no test coverage. The following functions are now tested:

- `is_filename_safe`: This function is now tested to ensure that it correctly identifies safe filenames and rejects potentially malicious ones, such as those attempting path traversal.
- `get_basename`: This function is tested to ensure it correctly extracts the basename from a file path.
- `get_extension`: This function is tested to ensure it correctly extracts the file extension.
- `get_filename`: This function is tested to ensure it correctly extracts the filename without the extension.

In addition to adding tests, the following changes were made to the project's dependencies to support the testing environment:

- Replaced `psycopg2` with `psycopg2-binary` to resolve a build issue.
- Replaced the unmaintained `Flask-uploads` library with `Flask-Reuploaded` to ensure compatibility with the latest version of `Werkzeug`.

These changes improve the overall quality and maintainability of the codebase by adding test coverage and updating outdated dependencies.