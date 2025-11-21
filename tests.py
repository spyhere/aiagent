import unittest
from functions.get_files_info import get_files_info


working_dir = "calculator"
class TestGetFilesInfo(unittest.TestCase):
    def test_no_directory_arg(self):
        result = get_files_info(working_dir)
        print(result)
        self.assertIn("file_size", result)
        self.assertIn("is_dir", result)

    def test_pkg_directory_arg(self):
        result = get_files_info(working_dir, "pkg")
        print(result)
        self.assertIn("file_size", result)
        self.assertIn("is_dir", result)

    def test_try_bin(self):
        result = get_files_info(working_dir, "/bin")
        print(result)
        err_msg = 'Error: Cannot list "/bin" as it is outside the permitted working directory'
        self.assertEqual(err_msg, result)

    def test_out_of_wd(self):
        result = get_files_info(working_dir, "../")
        print(result)
        err_msg = 'Error: Cannot list "../" as it is outside the permitted working directory'
        self.assertEqual(err_msg, result)

if __name__ == "__main__":
    unittest.main()

