from htmlnode import HTMLNode
from textnode import TextNode, TextType, text_node_to_html_node
from leafnode import LeafNode
from parentnode import ParentNode
from block_types import BlockType, block_to_block_type
from split_delimiter import markdown_to_blocks, text_to_textnodes


def text_nodes_to_html_nodes(text_nodes):
    return [text_node_to_html_node(text_node) for text_node in text_nodes]


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown=markdown)
    html_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            children = text_to_textnodes(block.replace("\n", " "))
            html_nodes.append(ParentNode('p', text_nodes_to_html_nodes(children)))

        elif block_type == BlockType.HEADING:
            level = len(block.split(" ")[0])
            text = block[level + 1:]
            children = text_to_textnodes(text)
            html_nodes.append(ParentNode(f"h{level}", text_nodes_to_html_nodes(children)))

        elif block_type == BlockType.CODE:
            code = block[3:-3].strip("\n")
            text_node = TextNode(code + "\n", TextType.TEXT)
            code_html = LeafNode("code", text_node.text)
            html_nodes.append(ParentNode('pre', [code_html]))

        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            text = "\n".join(
                line.lstrip("> ").strip() for line in lines
            )
            children = text_to_textnodes(text)
            html_nodes.append(ParentNode('blockquote', text_nodes_to_html_nodes(children)))

        elif block_type == BlockType.UNORDERED_LIST:
            items = block.split("\n")
            li_nodes = []

            for item in items:
                text = item[2:]
                li_nodes.append(
                    ParentNode("li", text_nodes_to_html_nodes(text_to_textnodes(text)))
                )

            html_nodes.append(ParentNode('ul', li_nodes))

        elif block_type == BlockType.ORDERED_LIST:
            items = block.split("\n")
            li_nodes = []

            for item in items:
                text = item.split(". ", 1)[1]
                li_nodes.append(
                    ParentNode("li", text_nodes_to_html_nodes(text_to_textnodes(text)))
                )

            html_nodes.append(ParentNode('ol', li_nodes))

    return ParentNode('div', html_nodes)