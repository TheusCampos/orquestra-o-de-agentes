"""Exercise backup and SQLite-only recovery without accessing project data."""

import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from agentlib.memory import query_memory_sqlite, read_history, record_memory


class SQLiteRestoreTests(unittest.TestCase):
    def test_restore_backup_without_json_or_original_database(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            restored = root / "restored"
            restored_db = restored / "memory" / "memory.sqlite"
            restored_db.parent.mkdir(parents=True)
            expected_events = [
                ("restore-decision", "decision", "Estratégia de recuperação"),
                ("restore-checkpoint", "checkpoint", "Último ponto disponível"),
            ]

            with tempfile.TemporaryDirectory(dir=root) as live_directory:
                source = Path(live_directory)
                for event_id, kind, content in expected_events:
                    record_memory(str(source), action="Record", kind=kind,
                                  event_id=event_id, content=content)

                live_db = source / "memory" / "memory.sqlite"
                backup_db = root / "backup.sqlite"
                with closing(sqlite3.connect(live_db)) as live, closing(sqlite3.connect(backup_db)) as backup:
                    live.backup(backup)

            self.assertFalse(live_db.exists())
            with closing(sqlite3.connect(backup_db)) as backup, closing(sqlite3.connect(restored_db)) as database:
                backup.backup(database)
                self.assertEqual([("ok",)], database.execute("PRAGMA integrity_check").fetchall())

            memory = restored_db.parent
            self.assertFalse((memory / "events.jsonl").exists())
            self.assertFalse((memory / "events.json").exists())
            history = read_history(memory / "events.jsonl", memory / "events.json", restored_db)
            self.assertEqual(expected_events, [(event["id"], event["kind"], event["content"]) for event in history])
            rows = query_memory_sqlite(str(restored), "SELECT id FROM events WHERE kind = ?", ("checkpoint",))
            self.assertEqual([{"id": "restore-checkpoint"}], rows)
