"""Minimal bridge contract for Cerebrum -> MindsDB -> HippoRAG projection."""

DEFAULT_RETHINKDB_DIRECTORY = "~/Hippocampus"
DEFAULT_RETHINKDB_DB = "test"
DEFAULT_RETHINKDB_TABLE = "crossmodal_mappings"
DEFAULT_RETHINKDB_TABLES = [
    "hearing_memory",
    "hearing_timestamps",
    "language_memory",
    "language_timestamps",
    "vision_memory",
    "vision_timestamps",
    "crossmodal_mappings",
]
DEFAULT_MEMORY_VIEWS = [
    "hearing_memory",
    "language_memory",
    "vision_memory",
    "crossmodal_mappings",
]
DEFAULT_MINDSDB_ENGINE = "statsforecast"
DEFAULT_MINDSDB_MODEL = "AutoARIMA"


def bridge_contract():
    """Return the stable bridge contract without mutating the legacy runtime."""
    return {
        "source_repo": {
            "name": "Cerebrum",
            "bootstrap_entrypoint": "cerebrum/__init__.py",
            "bootstrap_directory": DEFAULT_RETHINKDB_DIRECTORY,
        },
        "rethinkdb": {
            "database": DEFAULT_RETHINKDB_DB,
            "table": DEFAULT_RETHINKDB_TABLE,
            "bootstrap_tables": list(DEFAULT_RETHINKDB_TABLES),
            "memory_views": list(DEFAULT_MEMORY_VIEWS),
        },
        "mindsdb": {
            "engine": DEFAULT_MINDSDB_ENGINE,
            "model": DEFAULT_MINDSDB_MODEL,
            "create_ml_engine_sql": "CREATE ML_ENGINE statsforecast FROM statsforecast;",
            "create_model_sql": (
                "CREATE MODEL <model_name> FROM <source_table> "
                "(SELECT * FROM <series_table>) PREDICT <target_column> "
                "GROUP BY <group_column> ORDER BY <time_column> HORIZON <n> "
                "USING ENGINE = 'statsforecast';"
            ),
        },
        "projection_targets": [
            "NeuUuR-o",
            "HippoRAG",
        ],
    }
