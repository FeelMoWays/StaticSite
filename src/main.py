import sys
import os
import shutil
from generate_page import generate_page


def copy_files(source,destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.makedirs(destination)

    def recursive_copy(src,dest):
        for item in os.listdir(src):
            src_path = os.path.join(src,item)
            dest_path = os.path.join(dest,item)

            if os.path.isfile(src_path):
                shutil.copy(src_path,dest_path)
                print(f"Copied: {src_path} -> {dest_path}")

            elif os.path.isdir(src_path):
                os.makedirs(dest_path,exist_ok=True)
                recursive_copy(src_path,dest_path)
    recursive_copy(source,destination)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for entry in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content,entry)
        dest_path = os.path.join(dest_dir_path,entry)

        if os.path.isfile(content_path):
            if entry.endswith(".md"):
                dest_path = dest_path.replace(".md",".html")

                generate_page(content_path,template_path,dest_path,basepath)
        else:
            os.makedirs(dest_path,exist_ok=True)

            generate_pages_recursive(content_path,template_path,dest_path,basepath)

def main():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    static_path = os.path.join(project_root, "static")
    content_path = os.path.join(project_root, "content")
    template_path = os.path.join(project_root, "template.html")
    docs_path = os.path.join(project_root, "docs")
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_files(static_path, docs_path)
    generate_pages_recursive(content_path, template_path, docs_path, basepath)

if __name__ == "__main__":
    main()