import unittest
from split_delimiter import split_nodes_delimiter,extract_markdown_images,extract_markdown_links,split_nodes_image,split_nodes_link
from textnode import TextNode,TextType
def test_split_code():
    node = TextNode("Hello `world`!", TextType.TEXT)

    result = split_nodes_delimiter(
        [node], "`", TextType.CODE
    )

    assert result == [
        TextNode("Hello ", TextType.TEXT),
        TextNode("world", TextType.CODE),
        TextNode("!", TextType.TEXT),
    ]


def test_split_bold():
    node = TextNode("This is **bold** text", TextType.TEXT)

    result = split_nodes_delimiter(
        [node], "**", TextType.BOLD
    )

    assert result == [
        TextNode("This is ", TextType.TEXT),
        TextNode("bold", TextType.BOLD),
        TextNode(" text", TextType.TEXT),
    ]


def test_split_italic():
    node = TextNode("This is _italic_ text", TextType.TEXT)

    result = split_nodes_delimiter(
        [node], "_", TextType.ITALIC
    )

    assert result == [
        TextNode("This is ", TextType.TEXT),
        TextNode("italic", TextType.ITALIC),
        TextNode(" text", TextType.TEXT),
    ]


def test_unmatched_delimiter():
    node = TextNode("This is **bold text", TextType.TEXT)

    try:
        split_nodes_delimiter([node], "**", TextType.BOLD)
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_non_text_node():
    node = TextNode("already bold", TextType.BOLD)

    result = split_nodes_delimiter(
        [node], "**", TextType.BOLD
    )

    assert result == [node]


def test_multiple_delimiters():
    node = TextNode(
        "Normal `code` and more `code`",
        TextType.TEXT
    )

    result = split_nodes_delimiter(
        [node], "`", TextType.CODE
    )

    assert result == [
        TextNode("Normal ", TextType.TEXT),
        TextNode("code", TextType.CODE),
        TextNode(" and more ", TextType.TEXT),
        TextNode("code", TextType.CODE),
    ]
class TestMarkdownExtractor(unittest.TestCase):

    def test_extract_markdown_images(self):
        text = "This is an ![image](https://example.com/image.png)"
        matches = extract_markdown_images(text)

        self.assertListEqual(
            [("image", "https://example.com/image.png")],
            matches
        )

    def test_multiple_images(self):
        text = (
            "![first](https://example.com/1.png) "
            "![second](https://example.com/2.png)"
        )

        matches = extract_markdown_images(text)

        self.assertListEqual(
            [
                ("first", "https://example.com/1.png"),
                ("second", "https://example.com/2.png"),
            ],
            matches
        )

    def test_no_images(self):
        text = "This text contains no images."

        self.assertListEqual([], extract_markdown_images(text))

    def test_extract_markdown_links(self):
        text = "Visit [Google](https://google.com)"

        matches = extract_markdown_links(text)

        self.assertListEqual(
            [("Google", "https://google.com")],
            matches
        )

    def test_multiple_links(self):
        text = (
            "[Google](https://google.com) "
            "[YouTube](https://youtube.com)"
        )

        matches = extract_markdown_links(text)

        self.assertListEqual(
            [
                ("Google", "https://google.com"),
                ("YouTube", "https://youtube.com"),
            ],
            matches
        )

    def test_no_links(self):
        text = "This text contains no links."

        self.assertListEqual([], extract_markdown_links(text))

    def test_images_not_extracted_as_links(self):
        text = "![image](https://example.com/image.png)"

        self.assertListEqual([], extract_markdown_links(text))
def test_split_links_no_links(self):
    node = TextNode("Just some text", TextType.TEXT)

    self.assertEqual(
        [node],
        split_nodes_link([node])
    )


def test_split_links_at_beginning(self):
    node = TextNode(
        "[Boot.dev](https://www.boot.dev) trailing text",
        TextType.TEXT
    )

    self.assertEqual(
        [
            TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" trailing text", TextType.TEXT),
        ],
        split_nodes_link([node])
    )


def test_split_links_at_end(self):
    node = TextNode(
        "Visit [Boot.dev](https://www.boot.dev)",
        TextType.TEXT
    )

    self.assertEqual(
        [
            TextNode("Visit ", TextType.TEXT),
            TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
        ],
        split_nodes_link([node])
    )


def test_split_links_only(self):
    node = TextNode(
        "[Boot.dev](https://www.boot.dev)",
        TextType.TEXT
    )

    self.assertEqual(
        [
            TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
        ],
        split_nodes_link([node])
    )


def test_split_links_preserves_existing_nodes(self):
    node = TextNode(
        "Already a link",
        TextType.LINK,
        "https://www.boot.dev"
    )

    self.assertEqual(
        [node],
        split_nodes_link([node])
    )


def test_split_links_multiple_input_nodes(self):
    nodes = [
        TextNode("[First](https://first.com)", TextType.TEXT),
        TextNode("ordinary text", TextType.TEXT),
        TextNode("[Second](https://second.com)", TextType.TEXT),
    ]

    self.assertEqual(
        [
            TextNode("First", TextType.LINK, "https://first.com"),
            TextNode("ordinary text", TextType.TEXT),
            TextNode("Second", TextType.LINK, "https://second.com"),
        ],
        split_nodes_link(nodes)
    )