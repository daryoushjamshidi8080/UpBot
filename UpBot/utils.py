import sys
import logging
from pathlib import Path
import importlib
from UpBot import logger







def load_plugins(plugin_name, full_path):
    path = Path(full_path)
    print(path)
    module_name = full_path.replace("/", ".").replace("\\", ".").replace(".py", "") 
    spec = importlib.util.spec_from_file_location(module_name, path)
    load = importlib.util.module_from_spec(spec)
    load.logger = logging.getLogger(plugin_name)
    spec.loader.exec_module(load)
    sys.modules[module_name] = load
    logger.info(f"UpBot has Imported {plugin_name} from {full_path}")