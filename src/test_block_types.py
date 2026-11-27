import unittest

from block_types import BlockType,block_to_block_type


class TestBlockToBlockType(unittest.TestCase):

    def test_paragraph(self):
        block = "This is a normal paragraph."
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_multiline_paragraph(self):
        block = "This is a paragraph.\nIt has multiple lines."
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_heading_h1(self):
        self.assertEqual(
            block_to_block_type("# Heading"),
            BlockType.HEADING
        )

    def test_heading_h6(self):
        self.assertEqual(
            block_to_block_type("###### Heading"),
            BlockType.HEADING
        )

    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type("####### Heading"),
            BlockType.PARAGRAPH
        )

    def test_heading_without_space(self):
        self.assertEqual(
            block_to_block_type("##Heading"),
            BlockType.PARAGRAPH
        )

    def test_code_block(self):
        block = "```\nprint('Hello World')\n```"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )

    def test_code_block_multiple_lines(self):
        block = "```\ndef hello():\n    print('Hello')\n```"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )

    def test_invalid_code_block(self):
        block = "```\nprint('Hello World')"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_quote(self):
        block = "> This is a quote"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_multiline_quote(self):
        block = "> First line\n> Second line\n> Third line"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_quote_without_space(self):
        block = ">First line\n>Second line"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_invalid_quote(self):
        block = "> First line\nSecond line"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_unordered_list(self):
        block = "- First\n- Second\n- Third"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.UNORDERED_LIST
        )

    def test_invalid_unordered_list(self):
        block = "- First\nSecond\n- Third"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        block = "1. First\n2. Second\n3. Third"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.ORDERED_LIST
        )

    def test_ordered_list_starting_at_two(self):
        block = "2. First\n3. Second"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_wrong_sequence(self):
        block = "1. First\n3. Second\n4. Third"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_repeated_number(self):
        block = "1. First\n2. Second\n2. Third"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )


if __name__ == "__main__":
    unittest.main()