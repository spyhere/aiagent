import os
import unittest
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


working_dir = "calculator"
class TestGetFilesInfo(unittest.TestCase):
    def test_succ_run_file(self):
        result = run_python_file(working_dir, "main.py")
        print(result)

    def test_succ_run_file_with_args(self):
        result = run_python_file(working_dir, "main.py", ["3 + 5"])
        print(result)

    def test_succ_run_tests(self):
        result = run_python_file(working_dir, "tests.py")
        print(result)

    def test_fail_run_outside_of_wd(self):
        result = run_python_file(working_dir, "../main.py")
        print(result)
        self.assertIn("Error:", result)
        self.assertIn("as it is outside the permitted working directory", result)

    def test_fail_run_no_file(self):
        result = run_python_file(working_dir, "nonexistent.py")
        print(result)
        self.assertIn("Error: File", result)
        self.assertIn("not found", result)

    def test_fail_run_not_python_file(self):
        result = run_python_file(working_dir, "lorem.txt")
        print(result)
        self.assertIn("Error:", result)
        self.assertIn("is not a Python file.", result)
    
    def test_successful_w_file(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(result)
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(result)

    def test_out_of_wd_w_file(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(result)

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
    def test_main(self):
        result = get_file_content(working_dir, "main.py")
        print(result)

    def test_calculator(self):
        result = get_file_content(working_dir, "pkg/calculator.py")
        print(result)

    def test_file_outside_of_wd(self):
        file_name = "/bin/cat"
        result = get_file_content(working_dir, file_name)
        file_path = os.path.abspath(os.path.join(
            os.path.abspath('.'), working_dir, file_name
        ))
        print(result)
        erro_msg = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        self.assertIn(erro_msg, result)

    def test_non_existent_file(self):
        file_name = "pkg/does_not_exist.py"
        result = get_file_content(working_dir, file_name)
        file_path = os.path.abspath(os.path.join(
            os.path.abspath('.'), working_dir, file_name
        ))
        print(result)
        erro_msg = f'Error: File not found or is not a regular file: "{file_path}"'
        self.assertIn(erro_msg, result)

if __name__ == "__main__":
    unittest.main()

