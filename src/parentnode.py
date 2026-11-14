from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag=None,children=None, props=None) -> None:
        self.tag = tag
        self.children = children
        self.props = props

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag")
        if self.children is None:
            raise ValueError("All parent nodes must have a children")
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
    