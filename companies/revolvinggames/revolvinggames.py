import logging
from pathlib import Path
from typing import Any

from companies._shared import company

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("revolvinggames")

sourceUrl = 'https://revolvinggames.com/join-us'
source = {
	"type": "html",
	"url": "https://revolvinggames.com/join-us",
	"linkPattern": "revolvinggames\\.com/join-us/\\d+$",
	"render": True,
	"allowErrorStatus": True,
	"titleSelector": "div.font-medium",
	"locationSelector": "div.font-extralight"
}
snapshotPath = Path(__file__).with_name("revolvinggames.json")


async def fetchState(url: str = sourceUrl) -> dict[str, Any]:
	return await company.fetchState(source, logger)


def loadExistingSnapshot() -> dict[str, Any]:
	return company.loadSnapshot(snapshotPath, sourceUrl)


def buildSnapshot(state: dict, existingSnapshot: dict) -> dict:
	return company.buildSnapshot(state, existingSnapshot, sourceUrl, logger)


def writeSnapshot(snapshot: dict) -> None:
	company.writeSnapshot(snapshotPath, snapshot)


if __name__ == "__main__":
	import asyncio

	fetched = asyncio.run(fetchState())
	print(len(fetched["jobs"]), "jobs", [job["title"] for job in fetched["jobs"][:5]])
