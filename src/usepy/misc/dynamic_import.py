import importlib
import os
import sys


def dynamic_import(module_string: str):
    """
    import function from string
    >>> module, function = dynamic_import("json.dumps")
    >>> function.__name__
    'dumps'
    >>> module.__name__
    'json'
    """
    try:
        module_name, function_name = module_string.rsplit(".", 1)
    except ValueError:
        module_name, function_name = module_string, ""
    except Exception as e:
        raise ImportError(f"无法导入 {module_string}: {e}") from e

    try:
        module = importlib.import_module(module_name)
    except ImportError as e:
        parts = module_string.rsplit(".", 2)
        if len(parts) != 3 or not os.path.isdir(parts[0]):
            raise ImportError(f"无法导入 {module_string}: {e}") from e

        module_path, module_name, function_name = parts
        added_path = os.path.abspath(module_path)
        path_was_present = added_path in sys.path
        if not path_was_present:
            sys.path.append(added_path)
        import_succeeded = False
        try:
            module = importlib.import_module(module_name)
            import_succeeded = True
        except Exception as e2:
            raise ImportError(f"无法导入 {module_string}: {e2}") from e2
        finally:
            if not path_was_present and not import_succeeded:
                sys.path.remove(added_path)
    except Exception as e:
        raise ImportError(f"无法导入 {module_string}: {e}") from e

    function = getattr(module, function_name, None) if function_name else None
    return module, function
