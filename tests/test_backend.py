"""Unit tests for the Video Content Factory backend persistence and schemas."""

from __future__ import annotations

import datetime
import sqlite3
import unittest

# Compatibility shim for Python < 3.11 where datetime.UTC is not defined.
if not hasattr(datetime, "UTC"):
    datetime.UTC = datetime.timezone.utc  # type: ignore[attr-defined]

from backend import database, repositories


class BackendRepositoryTestCase(unittest.TestCase):
    """Verify catalog, project, and draft persistence against an in-memory SQLite DB."""

    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript(database.SCHEMA)
        now = database.utc_now()
        for name in database.APPLICATION_SEEDS:
            self.conn.execute(
                "INSERT INTO applications (name, created_at, updated_at) VALUES (?, ?, ?)",
                (name, now, now),
            )
        for name in database.COMPANY_SEEDS:
            self.conn.execute(
                "INSERT INTO companies (name, created_at, updated_at) VALUES (?, ?, ?)",
                (name, now, now),
            )
        self.conn.commit()

    def tearDown(self) -> None:
        self.conn.close()

    def test_seeded_catalogs_exist(self) -> None:
        apps = repositories.list_catalog(self.conn, "applications")
        self.assertEqual({a["name"] for a in apps}, {"YouTube", "TikTok", "Instagram"})

        companies = repositories.list_catalog(self.conn, "companies")
        self.assertEqual({c["name"] for c in companies}, {"Acme Studio", "Northstar Media", "Pine & Peak"})

    def test_create_project_and_upsert_draft(self) -> None:
        apps = repositories.list_catalog(self.conn, "applications")
        app_id = apps[0]["id"]

        project = repositories.create_project(
            self.conn,
            title="Launch Teaser",
            description="Short product teaser",
            application_id=app_id,
            company_id=None,
        )
        self.assertEqual(project["title"], "Launch Teaser")

        draft = repositories.upsert_draft(
            self.conn,
            project_id=project["id"],
            draft_type="script",
            body="Scene 1: Intro shot.",
        )
        self.assertEqual(draft["body"], "Scene 1: Intro shot.")

        repositories.delete_project(self.conn, project["id"])
        self.assertEqual(repositories.list_projects(self.conn), [])

    def test_duplicate_application_raises_conflict(self) -> None:
        with self.assertRaises(repositories.ConflictError):
            repositories.create_catalog(self.conn, "applications", "YouTube")


if __name__ == "__main__":
    unittest.main()
