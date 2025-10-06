import os
import re
from typing import List, Dict
from langchain.schema import Document


class WMJSLoader:
    """
    Custom loader for WaveMaker JavaScript files.
    Extracts functions, classes, and top-level code blocks.
    """

    def __init__(self, file_path: str, project_id: str, page_name: str):
        self.file_path = file_path
        self.project_id = project_id
        self.page_name = page_name

    def _extract_chunks(self, code: str) -> List[str]:
        """
        Split JS code into chunks:
        - Functions (named and anonymous)
        - Classes
        - Event handler assignments
        - Remaining top-level statements
        """

        # Regex patterns for major JS constructs
        patterns = [
            r"(function\s+\w+\s*\([^)]*\)\s*\{[^}]*\})",  # function declarations
            r"(\w+\s*=\s*function\s*\([^)]*\)\s*\{[^}]*\})",  # assigned functions
            r"(class\s+\w+\s*\{[^}]*\})",  # class definitions
            r"(\w+\s*=\s*\([^)]*\)\s*=>\s*\{[^}]*\})",  # arrow functions
            r"(\w+\.on\w+\s*=\s*function\s*\([^)]*\)\s*\{[^}]*\})"  # event handlers
        ]

        chunks = []
        matched_spans = []

        for pattern in patterns:
            for match in re.finditer(pattern, code, re.DOTALL):
                chunks.append(match.group(0).strip())
                matched_spans.append((match.start(), match.end()))

        # Capture remaining unmatched top-level code
        covered = [range(s, e) for s, e in matched_spans]
        remaining = []
        last_end = 0
        for s, e in matched_spans:
            if last_end < s:
                remaining.append(code[last_end:s].strip())
            last_end = e
        if last_end < len(code):
            remaining.append(code[last_end:].strip())

        # Add remaining top-level snippets if non-empty
        chunks.extend([r for r in remaining if r])

        return chunks

    def load(self) -> List[Document]:
        """
        Load JS file and return LangChain Documents.
        """
        with open(self.file_path, "r", encoding="utf-8") as f:
            code = f.read()

        chunks = self._extract_chunks(code)

        documents = []
        for chunk in chunks:
            metadata = {
                "project_id": self.project_id,
                "page_name": self.page_name,
                "file_type": "js",
                "chunk_type": "function_or_block"
            }
            documents.append(Document(page_content=chunk, metadata=metadata))

        return documents
