"""
configuração global de logs
"""

import logging

logging.basicConfig(
    level=logging.INFO,
    filename="infra/settings/logs/app.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)