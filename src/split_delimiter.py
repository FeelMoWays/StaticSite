from textnode import TextNode,TextType
import re
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        section = old_node.text.split(delimiter)
        if len(section) == 1:
            new_nodes.append(old_node)
            continue
        if len(section)%2 == 0:
            raise ValueError(f"Invalid Markdown syntax: unclosed delimiter {delimiter}")
        for i,section in enumerate(section):
            if section == "":
                continue
            if i%2 == 0:
                new_nodes.append(TextNode(section,TextType.TEXT))
            else:
                new_nodes.append(TextNode(section,text_type))
    return new_nodes

def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern,text)

def extract_markdown_links(text):
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern,text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)

        if not images:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for alt_text,url in images:
            image_markdown = f"![{alt_text}]({url})"
            sections = remaining_text.split(image_markdown,1)

            if len(sections) != 2:
                continue

            before,after = sections

            if before:
                new_nodes.append(TextNode(before,TextType.TEXT))
            new_nodes.append(TextNode(alt_text,TextType.IMAGE,url))

            remaining_text = after

        if remaining_text:
            new_nodes.append(TextNode(remaining_text,TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for anchor_text,url in links:
            link_markdown = f"[{anchor_text}]({url})"
            sections = remaining_text.split(link_markdown,1)
            if len(sections) != 2:
                continue
            before,after = sections
            if before:
                new_nodes.append(TextNode(before,TextType.TEXT))
            new_nodes.append(TextNode(anchor_text,TextType.LINK,url))

            remaining_text = after
        if remaining_text:
            new_nodes.append(TextNode(remaining_text,TextType.TEXT))
    return new_nodes


def text_to_textnodes(text):
    nodes = [TextNode(text,TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes,'**',TextType.BOLD)
    nodes = split_nodes_delimiter(nodes,"_",TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes,"`",TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes

def markdown_to_blocks(markdown):
    return[
        block.strip()
        for block in markdown.split("\n\n")
        if block.strip()
    ]
