import os
from extract_title import extract_title
from mardown_to_html import markdown_to_html_node

def generate_page(from_path,template_path,dest_path,basepath):
    print(
        f"Generating page from {from_path}"
        f"to {dest_path} using {template_path}"
    )

    with open(from_path,"r",encoding="utf-8") as file:
        markdown = file.read()

    with open(template_path,"r",encoding="utf-8") as file:
        template = file.read()

    html_node = markdown_to_html_node(markdown=markdown)
    html_content = html_node.to_html()

    title = extract_title(markdown)

    full_html = template.replace("{{ Title }}",title)
    full_html = full_html.replace('{{ Content }}',html_content)
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path) or ".",exist_ok=True)

    with open(dest_path,'w',encoding='utf-8') as file:
        file.write(full_html)
        