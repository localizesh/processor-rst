import sys
import os
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.dirname(SCRIPT_DIR))

import difflib
import unittest
from src.processor import RstProcessor
from parameterized import parameterized

def diff_texts(text1, text2, output_file="diff_result.txt"):
    differ = difflib.Differ()
    diff = differ.compare(text1.splitlines(), text2.splitlines())
    diff_result = '\n'.join(diff)
    
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(diff_result)
        
    return diff_result

class TestProcessor(unittest.TestCase):
    def setUp(self):
        self.rstProcessor = RstProcessor()

    @parameterized.expand([
        ("edge.rst",),
        ("header.rst",),
        ("sample.rst",),
        ("list-table.rst",),
        ("table.rst",),
        ("images.rst",),
        ("reference.rst",),
        ("styles.rst",),
        ("code-block.rst",),
        ("comments.rst",),
        ("math_block.rst",),
        ("footnote.rst",),
        ("field.rst",),
    ])
    def test_compare(self, filename):
        with open(f"./tests/source_files/{filename}", "r", encoding="utf-8") as file:
            input_rst = file.read()

        with open(f"./tests/expected_files/{filename}", "r", encoding="utf-8") as file:
            expected_rst = file.read()    

        document = self.rstProcessor.parse(input_rst, filename)
        output_rst = self.rstProcessor.stringify(document, filename)

        print(output_rst)

        self.assertEqual(expected_rst, output_rst, f"Failed for file: {filename}")

if __name__ == '__main__':
    unittest.main()