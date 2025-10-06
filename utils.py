from langchain_community.document_loaders import JSONLoader
import json
import tempfile


def dict_to_list_of_dicts(d: dict) -> list:
    """
    Convert a dictionary to a list of single-key dictionaries
    in reverse key order (so page_name comes last).
    """
    return [{k: d[k]} for k in sorted(d.keys(), key=lambda x: x != "page_name")]



def process_variables_JSON(page_name, project_id, data):
    try:
        with tempfile.NamedTemporaryFile(mode="w+", delete=False, suffix=".json") as tmpfile:
            json.dump(data, tmpfile)
            tmpfile.flush()
            loader = JSONLoader(
                file_path=tmpfile.name,
                jq_schema=".[]",
                text_content=False,
            )
        documents = loader.load()
        
        # Add information to metadata
        for doc in documents:
            doc.metadata['page_name'] = page_name
            doc.metadata['project_id'] = project_id
            doc.metadata['file_type'] = "json"
            doc.metadata['chunk_type'] = "variable"
            doc.metadata.pop('source')
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
    
    return documents


def describe_variable(var_obj: dict) -> str:
    name = var_obj.get("name", "Unknown")
    category = var_obj.get("category", "Unknown")
    dataset = var_obj.get("dataSet", [])
    params = var_obj.get("parameters", [])

    # Extract parameter names if present
    param_names = [p.get("name") for p in params] if params else []

    if param_names:
        desc = (f'Variable of name {name} of category {category} '
                f'with parameters {", ".join(param_names)} '
                f'and of dataset {dataset}')
    else:
        desc = (f'Variable of name {name} of category {category} '
                f'of dataset {dataset}')

    return desc


def describe_widget(var_obj: dict) -> str:
    name = var_obj.get("name", "Unknown")
    category = var_obj.get("category", "Unknown")
    type = var_obj.get("type", None)
    caption = var_obj.get("caption", None)

    
    desc = (f'Widget of name {name} of category {category}')
    if(type): desc += f' of type {type}'
    if(caption): desc += f' with caption {caption}'

    return desc




def process_page_markup(page_name, project_id, data):
    try:
        with tempfile.NamedTemporaryFile(mode="w+", delete=False, suffix=".json") as tmpfile:
            json.dump(data, tmpfile)
            tmpfile.flush()
            loader = JSONLoader(
                file_path=tmpfile.name,
                jq_schema=".[]",
                text_content=False,
            )
        
        # markup_loader = WMXMLLoader(path,project_id,page_name)
        documents = loader.load()

        for doc in documents:
            doc.metadata['page_name'] = page_name
            doc.metadata['project_id'] = project_id
            doc.metadata['file_type'] = "html"
            doc.metadata['chunk_type'] = "widget"
            doc.metadata.pop('source')

    except Exception as e:
        print(f"  ✗ Error: {e}")
    
    return documents