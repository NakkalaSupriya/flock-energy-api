import pytest
from app.client import UrjaPortalClient

def test_login():
    client = UrjaPortalClient("https://urja-ops.flockenergy.tech")
    assert isinstance(client.login("operator@urja.local", "urja-ops-2026"), bool)
