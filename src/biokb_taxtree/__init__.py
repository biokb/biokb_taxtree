from importlib.metadata import PackageNotFoundError, version
import logging



from biokb_taxtree.db import models
from biokb_taxtree.db.manager import DbManager, get_session, import_data
from biokb_taxtree.rdf.neo4j_importer import Neo4jImporter, import_neo4j
from biokb_taxtree.rdf.turtle import TurtleCreator, create_turtles

logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())

try:
    __version__ = version("biokb_taxtree")
except PackageNotFoundError:
    # Package is not installed (e.g., during local development)
    __version__ = "unknown"

__all__ = [
    "DbManager",
    "import_data",
    "get_session",
    "Neo4jImporter",
    "import_neo4j",
    "TurtleCreator",
    "create_turtles",
    "models",
]
