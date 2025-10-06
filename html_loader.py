import os
import xml.etree.ElementTree as ET
from typing import List, Dict, Any
from langchain.schema import Document


class WMXMLLoader:
    """
    Custom loader for WaveMaker XML/HTML page files.
    Extracts <wm-*> tags, their attributes, and nested children.
    """

    def __init__(self, file_path: str, project_id, page_name):
        self.file_path = file_path
        self.project_id = project_id
        self.page_name = page_name

    def _element_to_text(self, elem: ET.Element, level: int = 0) -> str:
        """
        Convert an XML element (and its children) to a readable string.
        Keeps nesting for inner widgets.
        """
        indent = "  " * level
        attrs = " ".join([f'{k}="{v}"' for k, v in elem.attrib.items()])
        start_tag = f"<{elem.tag} {attrs}>".strip()
        end_tag = f"</{elem.tag}>"

        children_text = ""
        for child in elem:
            children_text += "\n" + self._element_to_text(child, level + 1)

        # Element text content
        text_content = (elem.text or "").strip()

        if children_text:
            return f"{indent}{start_tag}\n{text_content}{children_text}\n{indent}{end_tag}"
        elif text_content:
            return f"{indent}{start_tag}{text_content}{end_tag}"
        else:
            return f"{indent}{start_tag}{end_tag}"

    def _extract_documents(self, root: ET.Element) -> List[Document]:
        """
        Recursively walk through all wm-* elements and create documents.
        """
        documents = []

        def recurse(elem: ET.Element, parent_tag: str = None):
            content_str = self._element_to_text(elem)

            metadata = {
                "project_id": self.project_id,
                "page_name": self.page_name,
                "file_type": "html",
                "chunk_type": "widget"
            }

            documents.append(Document(page_content=content_str, metadata=metadata))

            # Recurse into children
            for child in elem:
                recurse(child, parent_tag=elem.tag)

        recurse(root)
        return documents

    def load(self) -> List[Document]:
        """
        Load XML file and return LangChain Documents.
        """
        tree = ET.parse(self.file_path)
        root = tree.getroot()
        return self._extract_documents(root)