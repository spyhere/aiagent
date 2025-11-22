import os


def get_validated_path(path_root: str, path_b: str) -> tuple[str, bool]:
    full_path = os.path.abspath(os.path.join(
        path_root, path_b
    ))
    expected_prefix = os.path.abspath(path_root)
    is_outside_root = not full_path.startswith(expected_prefix)
    return full_path, is_outside_root

